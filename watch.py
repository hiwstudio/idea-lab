"""Measure a video so the Idea Lab can analyse it: cuts, shot lengths, sample frames.

    py watch.py <url-or-file> [--out-name NAME] [--threshold 0.3] [--max-seconds 240]
    py watch.py --selftest

Writes runs/<name>/ with frames/ (timestamp in each filename), transcript.txt, stats.json.
The frames are the point — the agent has to look at them. Protocol: README.md
"""
import argparse, json, os, re, shutil, statistics, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UA_FMT = "bv*[height<=480]+ba/b[height<=480]"
COOKIES_FROM = "firefox"  # ponytail: only browser whose cookie DB is readable here; --cookies-from to change
MAX_FRAMES = 24  # ponytail: 24 is what an agent can actually look at; stats still use every cut


def run(cmd, timeout=900):
    """Popen with output to files + process-tree kill on timeout.

    capture_output/communicate() do NOT honour the timeout for yt-dlp: the child ffmpeg
    inherits the pipes and holds them open. See knowledge/notes on yt-dlp section downloads.
    """
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        p = subprocess.Popen(cmd, stdout=out, stderr=err, stdin=subprocess.DEVNULL)
        try:
            p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)],
                               capture_output=True)
            else:
                p.kill()
            p.wait()
            raise RuntimeError(f"timed out after {timeout}s: {cmd[0]}")
        out.seek(0), err.seek(0)
        return p.returncode, out.read().decode("utf-8", "replace"), err.read().decode("utf-8", "replace")


def probe_duration(path):
    code, out, err = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], timeout=60)
    if code != 0:
        raise RuntimeError(f"ffprobe failed: {err.strip()[:400]}")
    return float(out.strip().splitlines()[0])


def download(url, workdir, max_seconds, cookies_from=COOKIES_FROM):
    code, out, _ = run(["yt-dlp", "--no-warnings", "--print", "duration", "--skip-download", url],
                       timeout=180)
    full = float(out.strip().splitlines()[0]) if code == 0 and out.strip().replace(".", "").isdigit() else None

    base = ["yt-dlp", "-f", UA_FMT, "--concurrent-fragments", "5", "--no-continue",
            "--write-auto-sub", "--sub-lang", "en", "--sub-format", "vtt",
            "-o", str(workdir / "source.%(ext)s"), url]
    if full and full > max_seconds:
        # ffmpeg is the downloader for ranges and gives up on a dropped stream without these
        base[1:1] = ["--download-sections", f"*0-{max_seconds}", "--downloader-args",
                     "ffmpeg:-nostdin -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 10"]

    # YouTube 403s video data from VPN egress IPs while still serving metadata; browser cookies
    # get past it. Chrome/Edge/Brave cookie DBs are locked or DPAPI-blocked on this machine —
    # Firefox is the one that works. Falls back to no cookies (no Firefox, or VPN already off).
    attempts = [base[:1] + ["--cookies-from-browser", cookies_from] + base[1:], base] if cookies_from else [base]
    for cmd in attempts:
        code, _, err = run(cmd)
        vids = [p for p in workdir.glob("source.*") if p.suffix.lower() not in (".vtt", ".json")]
        if code == 0 and vids:
            break
    if code != 0 or not vids:
        raise RuntimeError(f"yt-dlp failed: {err.strip()[-600:]}")
    video = max(vids, key=lambda p: p.stat().st_size)
    if video.stat().st_size < 50_000:  # the 262-byte "partial file" stub
        raise RuntimeError("download produced a stub — retry, it is usually transient")
    return video, full


def cuts_and_frames(video, frames_dir, threshold):
    """One ffmpeg pass: select scene changes, dump those frames, read their timestamps."""
    frames_dir.mkdir(parents=True, exist_ok=True)
    code, _, err = run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(video),
                        "-vf", f"select='gt(scene,{threshold})',showinfo",
                        "-vsync", "vfr", "-q:v", "4", str(frames_dir / "%04d.jpg")], timeout=1800)
    times = [float(t) for t in re.findall(r"pts_time:([0-9.]+)", err)]
    files = sorted(frames_dir.glob("*.jpg"))
    if code != 0 and not files:
        raise RuntimeError(f"ffmpeg failed: {err.strip()[-600:]}")

    for f, t in zip(files, times):  # zip stops at the shorter — a mismatch loses frames, not correctness
        os.replace(f, frames_dir / f"t{t:07.2f}.jpg")  # os.rename won't overwrite on Windows
    for f in frames_dir.glob("[0-9]*.jpg"):
        f.unlink()  # unnamed leftovers if ffmpeg emitted more frames than showinfo lines

    # A single-take video has no cuts and would leave nothing to look at, so always sample
    # evenly too. Cuts drive the stats; these only exist so the agent can see the thing.
    interval = max(1, round(probe_duration(video) / 8))
    run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(video), "-vf", f"fps=1/{interval}",
         "-vsync", "vfr", "-q:v", "4", str(frames_dir / "s%04d.jpg")], timeout=1800)
    for f in sorted(frames_dir.glob("s[0-9]*.jpg")):
        os.replace(f, frames_dir / f"t{(int(f.stem[1:]) - 1) * interval:07.2f}.jpg")

    kept = sorted(frames_dir.glob("t*.jpg"))
    if len(kept) > MAX_FRAMES:
        step = len(kept) / MAX_FRAMES
        keep = {kept[int(i * step)] for i in range(MAX_FRAMES)}
        for f in kept:
            if f not in keep:
                f.unlink()
    return times


def transcript(workdir):
    vtts = list(workdir.glob("*.vtt"))
    if not vtts:
        return ""
    lines, seen = [], set()
    for raw in vtts[0].read_text(encoding="utf-8", errors="replace").splitlines():
        s = re.sub(r"<[^>]+>", "", raw).strip()
        if not s or "-->" in s or s == "WEBVTT" or s.isdigit() or s.startswith(("Kind:", "Language:")):
            continue
        if s not in seen:
            seen.add(s)
            lines.append(s)
    return " ".join(lines)


def analyse(video, duration, times):
    shots = [b - a for a, b in zip(times, times[1:])]
    return {
        "duration_sec": round(duration, 2),
        "cuts": len(times),
        "cuts_per_sec": round(len(times) / duration, 2) if duration else 0,
        "first_cut_sec": round(times[0], 2) if times else None,
        "median_shot_sec": round(statistics.median(shots), 2) if shots else None,
        "mean_shot_sec": round(statistics.mean(shots), 2) if shots else None,
        "longest_shot_sec": round(max(shots), 2) if shots else None,
        "source_file": str(video),
    }


def watch(target, out_name=None, threshold=0.3, max_seconds=240, cookies_from=COOKIES_FROM):
    name = out_name or re.sub(r"[^A-Za-z0-9._-]+", "-", str(target))[-60:].strip("-") or "run"
    workdir = ROOT / "runs" / name
    if workdir.exists():
        shutil.rmtree(workdir)
    workdir.mkdir(parents=True)

    if str(target).startswith("http"):
        video, _ = download(str(target), workdir, max_seconds, cookies_from)
    else:
        video = Path(target).resolve()
        if not video.exists():
            raise SystemExit(f"no such file: {video}")

    duration = probe_duration(video)
    times = cuts_and_frames(video, workdir / "frames", threshold)
    stats = analyse(video, duration, times)
    stats["cut_times"] = [round(t, 2) for t in times]

    text = transcript(workdir)
    if text:
        (workdir / "transcript.txt").write_text(text, encoding="utf-8")
        stats["hook_words"] = " ".join(text.split()[:40])
    (workdir / "stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")

    print(json.dumps(stats, indent=2))
    print(f"\nframes: {workdir / 'frames'}  ({len(list((workdir / 'frames').glob('*.jpg')))} kept)")
    print("LOOK AT THE FRAMES. stats alone are not an analysis — see README.md")
    return stats


def selftest():
    """Three 1s solid colours concatenated -> cuts must land at ~1.0s and ~2.0s."""
    with tempfile.TemporaryDirectory() as td:
        clip = Path(td) / "t.mp4"
        run(["ffmpeg", "-hide_banner", "-nostdin",
             "-f", "lavfi", "-i", "color=c=black:s=320x240:d=1:r=10",
             "-f", "lavfi", "-i", "color=c=white:s=320x240:d=1:r=10",
             "-f", "lavfi", "-i", "color=c=red:s=320x240:d=1:r=10",
             "-filter_complex", "[0][1][2]concat=n=3:v=1", "-y", str(clip)], timeout=120)
        assert clip.exists() and clip.stat().st_size > 1000, "fixture render failed"

        times = cuts_and_frames(clip, Path(td) / "frames", 0.3)
        assert len(times) == 2, f"expected 2 cuts, got {len(times)}: {times}"
        assert abs(times[0] - 1.0) < 0.3, f"first cut at {times[0]}, expected ~1.0"
        assert abs(times[1] - 2.0) < 0.3, f"second cut at {times[1]}, expected ~2.0"
        frames = sorted(f.name for f in (Path(td) / "frames").glob("t*.jpg"))
        assert len(frames) >= 2, f"expected cut frames plus even samples, got {frames}"
        assert "t0001.00.jpg" in frames and "t0002.00.jpg" in frames, f"cut frames missing: {frames}"

        s = analyse(clip, probe_duration(clip), times)
        assert s["cuts"] == 2 and abs(s["median_shot_sec"] - 1.0) < 0.3, s
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", help="video URL or local file")
    ap.add_argument("--out-name")
    ap.add_argument("--threshold", type=float, default=0.3, help="scene-change sensitivity, lower = more cuts")
    ap.add_argument("--max-seconds", type=int, default=240, help="only fetch this much of a long video")
    ap.add_argument("--cookies-from", default=COOKIES_FROM, help="browser for cookies, or '' for none")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    elif a.target:
        watch(a.target, a.out_name, a.threshold, a.max_seconds, a.cookies_from)
    else:
        ap.error("give a URL/file, or --selftest")
