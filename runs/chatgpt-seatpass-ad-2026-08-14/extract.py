"""Extract ChatGPT public share conversation from react-router stream."""
import json
import re
import urllib.request
from pathlib import Path

URL = "https://chatgpt.com/share/6a7fa84c-6568-83ea-bc52-a547448967da"
OUT = Path(__file__).resolve().parent / "conversation.txt"

req = urllib.request.Request(
    URL,
    headers={
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/128.0.0.0 Safari/537.36"
        )
    },
)
with urllib.request.urlopen(req, timeout=60) as resp:
    html = resp.read().decode("utf-8", errors="replace")

(Path(__file__).resolve().parent / "raw.html").write_text(html, encoding="utf-8")

pattern = re.compile(
    r'window\.__reactRouterContext\.streamController\.enqueue\((".*?")\)',
    re.DOTALL,
)
chunks = []
for raw in pattern.findall(html):
    # raw is a JS string literal including quotes
    try:
        decoded = json.loads(raw)
    except json.JSONDecodeError:
        # walk escapes if json.loads on the quoted literal fails
        decoded = json.loads(raw.encode("utf-8").decode("unicode_escape"))
    chunks.append(decoded)

blob = "".join(chunks)
decoder = json.JSONDecoder()
data, _ = decoder.raw_decode(blob)

long_strs = [v for v in data if isinstance(v, str) and len(v) > 80]
OUT.write_text("\n\n===== MSG =====\n\n".join(long_strs), encoding="utf-8")
print(f"html_bytes={len(html)}")
print(f"enqueue_chunks={len(chunks)}")
print(f"array_items={len(data) if isinstance(data, list) else type(data)}")
print(f"long_strings={len(long_strs)}")
print(f"wrote={OUT}")
