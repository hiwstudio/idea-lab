"""Local bridge: the extension POSTs a URL, this runs yt-dlp on it.

Chrome cannot start programs itself, so the popup's Download button talks to
this instead. yt-dlp opens in its own console window, so its progress bar is
the UI and there is nothing to build.
"""
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PORT = 8756
OUT = Path.home() / "Downloads" / "stream-catcher"


def build_cmd(job):
    name = job.get("name") or "video"
    cmd = ["yt-dlp", "-o", str(OUT / f"{name}.%(ext)s")]
    if job.get("referer"):
        cmd += ["--referer", job["referer"]]
    if job.get("ua"):
        cmd += ["--user-agent", job["ua"]]
    if job.get("cookie"):
        cmd += ["--add-header", f"Cookie: {job['cookie']}"]
    # Fail loudly instead of silently producing a video with holes in it.
    cmd += ["--abort-on-unavailable-fragment", job["url"]]
    return cmd


class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _end(self, code, body=b""):
        self.send_response(code)
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._end(204)

    def do_POST(self):
        # Trust boundary: anything on this machine can reach a localhost port,
        # including any web page you have open. Only our extension may queue a job.
        if not self.headers.get("Origin", "").startswith("chrome-extension://"):
            return self._end(403, b"forbidden")

        length = int(self.headers.get("Content-Length") or 0)
        try:
            job = json.loads(self.rfile.read(length) or "{}")
        except json.JSONDecodeError:
            return self._end(400, b"bad json")

        if not str(job.get("url", "")).startswith(("http://", "https://")):
            return self._end(400, b"bad url")

        OUT.mkdir(parents=True, exist_ok=True)
        subprocess.Popen(build_cmd(job), creationflags=subprocess.CREATE_NEW_CONSOLE)
        self._end(200, b"started")

    def log_message(self, *args):
        pass


def selftest():
    cmd = build_cmd({"url": "https://x/master.m3u8", "referer": "https://site/",
                     "ua": "UA", "cookie": "a=1", "name": "My Clip"})
    assert "--referer" in cmd and cmd[cmd.index("--referer") + 1] == "https://site/"
    assert "Cookie: a=1" in cmd
    assert cmd[-1] == "https://x/master.m3u8"
    assert "My Clip.%(ext)s" in cmd[cmd.index("-o") + 1]

    bare = build_cmd({"url": "https://x/v.mp4"})
    assert "--referer" not in bare and "--user-agent" not in bare
    assert "video.%(ext)s" in bare[bare.index("-o") + 1]
    print("helper ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(f"Stream Catcher helper: 127.0.0.1:{PORT}  ->  {OUT}")
        print("Leave this window open while you download. Ctrl+C to stop.")
        HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
