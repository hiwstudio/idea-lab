#!/usr/bin/env python3
"""
Going Concern voiceover — Fish Audio, per-block with designed silence.

  py tools/generate_vo.py --ep ep03-juicero --dry-run          # timeline only, no API
  py tools/generate_vo.py --ep ep03-juicero --sample           # 3 voice candidates, one passage
  py tools/generate_vo.py --ep ep03-juicero --voice <id>       # full VO
  py tools/generate_vo.py --ep ep03-juicero --voice <id> --skip-existing

Why not the HIW ~5-minute sectioner: this channel's voice IS the silence. The profile
requires a full beat before every figure, and quote cards are held on screen unnarrated.
So blocks are cut at beats/visuals and reassembled with measured gaps, the same
per-line-with-designed-silence approach the SeatPass ads use.

Reuses HIWstudio/longform-pilots/tools/fish_tts.py — do not write a second TTS client.
Secrets: FISH_API_KEY from ~/.env (never printed).
"""
from __future__ import annotations

import argparse, json, re, subprocess, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]           # going-concern/
HIW_TOOLS = Path(r"C:\Users\ALLTRON\HIWstudio\longform-pilots\tools")
sys.path.insert(0, str(HIW_TOOLS))
from fish_tts import load_dotenv, resolve_api_key, tts_to_file, FishTTSError  # noqa: E402

BEAT_SEC = 0.9          # profile: "a full beat of silence before every figure"
CARD_PAD = 1.6          # silence around a held quote card, on top of reading time
READ_WPS = 2.6          # slow read speed for on-screen text the viewer must absorb
DEFAULT_VISUAL = 4.0    # a [visual:] with no stated duration

CANDIDATES = {
    "investigative": "110f8f0d2d9c47418dd2cc0d",   # Investigative Documentary Narrator
    "documentary":   "3df6f0a0b0f349dbb0f9425e",   # Documentary Narrator
    "britcalm":      "e5f3047b09ab468da84ca21e",   # british male calm voice
}


def parse_timeline(md: str) -> list[dict]:
    """SCRIPT.md -> ordered [{kind, ...}]. kinds: say | beat | card | visual."""
    body = md.split("## 1 · COLD OPEN", 1)[1].split("## Pre-record checklist", 1)[0]
    # drop the remainder of the heading line itself ("— 0:00–0:32 — NO NARRATION"),
    # which is not narration and would otherwise be spoken
    body = body.split("\n", 1)[1] if "\n" in body else body
    items: list[dict] = []
    buf: list[str] = []

    def flush():
        if buf:
            text = " ".join(buf).strip()
            if text:
                items.append({"kind": "say", "text": text})
            buf.clear()

    for raw in body.splitlines():
        line = raw.strip()
        if not line:
            flush()          # blank line ends a paragraph: one TTS call per paragraph,
            continue         # which also restores the pause between them
        if line.startswith("---") or line.startswith("#"):
            flush()
            continue
        # Any line that is ENTIRELY a bracketed direction is a gap, never narration.
        # Catches [beat], [visual: ...], [hold, silence, 3 seconds], [end card, ...].
        bare = line.strip("`").strip()
        if re.fullmatch(r"\[.*\]", bare, re.S):
            flush()
            if bare.lower().startswith("[beat"):
                items.append({"kind": "beat", "sec": BEAT_SEC})
                continue
            m = re.search(r"~?(\d+(?:\.\d+)?)\s*second", bare, re.I)
            items.append({
                "kind": "visual",
                "sec": float(m.group(1)) if m else DEFAULT_VISUAL,
                "note": re.sub(r"[`\[\]]", "", bare)[:110],
            })
            continue
        if line.startswith(">"):
            flush()
            q = line.lstrip("> ").strip().strip('"')
            words = len(q.split())
            items.append({"kind": "card", "sec": round(words / READ_WPS + CARD_PAD, 2), "text": q})
            continue
        if line.startswith(("-", "|", "*", "[")):
            flush()
            continue
        # strip any inline bracketed direction left inside a narration line
        cleaned = re.sub(r"`?\[[^\]]*\]`?", " ", line).strip()
        if cleaned:
            buf.append(cleaned)
    flush()
    return items


PIPER_MODEL = Path(r"C:\Users\ALLTRON\remotion-projects\systemlab-shorts\tools\piper\en_US-lessac-medium.onnx")


def tts_norm(text: str) -> str:
    """Dashes read badly and encode badly. Make them commas, collapse whitespace."""
    t = text.replace("\n", " ").replace("—", ", ").replace("–", ", ")
    t = t.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", re.sub(r",\s*,", ",", t)).strip()


def piper_to_file(text: str, out_path: Path) -> Path:
    """Local, free, offline. SCRATCH quality — for timing and edit assembly, not for publish."""
    wav = out_path.with_suffix(".wav")
    # piper reads a LINE from stdin - without the trailing newline it exits 1.
    # Encode utf-8 explicitly: the Windows default (cp1252) mangles the dashes and
    # piper then receives nothing, failing with "# channels not specified".
    r = subprocess.run(["piper", "-m", str(PIPER_MODEL), "-f", str(wav)],
                       input=tts_norm(text) + "\n", text=True, encoding="utf-8",
                       capture_output=True)
    if r.returncode != 0 or not wav.exists():
        raise RuntimeError(f"piper failed ({r.returncode}): {(r.stderr or '')[-400:]}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav),
                    "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k",
                    str(out_path)], check=True)
    wav.unlink(missing_ok=True)
    return out_path


def fish_with_retry(text: str, out: Path, key: str, model: str, ref, tries: int = 5) -> Path:
    """A 77-call run WILL hit connection resets. Retry transport errors, never a 4xx —
    a 402/400 is a real answer and retrying it just burns time."""
    import time
    for n in range(tries):
        try:
            return tts_to_file(text, out, api_key=key, model=model, reference_id=ref)
        except FishTTSError as e:
            msg = str(e)
            transient = "Network error" in msg or "HTTP 5" in msg or "HTTP 429" in msg
            if not transient or n == tries - 1:
                raise
            time.sleep(2 ** n)
            print(f"      retry {n + 1}/{tries - 1} after transport error", flush=True)
    raise RuntimeError("unreachable")


def silence(path: Path, sec: float) -> Path:
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
         "anullsrc=channel_layout=mono:sample_rate=44100", "-t", f"{sec:.2f}",
         "-c:a", "libmp3lame", "-b:a", "128k", str(path)],
        check=True,
    )
    return path


def ffprobe_sec(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)], text=True).strip()
    return float(out)


def build(ep: str, voice: str, skip_existing: bool, engine: str = "fish",
          model: str = "s2.1-pro-free") -> None:
    epdir = ROOT / ep
    out = epdir / "vo"
    parts = out / "parts"
    parts.mkdir(parents=True, exist_ok=True)
    items = parse_timeline((epdir / "SCRIPT.md").read_text(encoding="utf-8"))

    key = None
    if engine == "fish":
        load_dotenv(Path(r"C:\Users\ALLTRON\.env"))
        key = resolve_api_key()

    files, manifest, t = [], [], 0.0
    for i, it in enumerate(items):
        # a pure editor direction can carry 0 seconds; ffmpeg cannot make a 0-length file
        if it["kind"] != "say" and it.get("sec", 0) <= 0.05:
            manifest.append({"i": i, "kind": "note", "start": round(t, 2), "dur": 0.0,
                             "text": it.get("note", "")[:160]})
            continue
        p = parts / f"{i:03d}_{it['kind']}.mp3"
        if it["kind"] == "say":
            if not (skip_existing and p.exists()):
                if engine == "piper":
                    piper_to_file(it["text"], p)
                else:
                    # s2.1-pro-free is free but accepts NO reference_id ("Reference not
                    # found" on every public voice) - it only speaks its default voice.
                    ref = None if model.endswith("-free") else voice
                    fish_with_retry(tts_norm(it["text"]), p, key, model, ref)
        else:
            if not (skip_existing and p.exists()):
                silence(p, it["sec"])
        dur = ffprobe_sec(p)
        manifest.append({"i": i, "kind": it["kind"], "start": round(t, 2),
                         "dur": round(dur, 2),
                         "text": it.get("text", it.get("note", ""))[:160]})
        t += dur
        files.append(p)
        print(f"  {i:03d} {it['kind']:6} {dur:6.2f}s  -> {t/60:5.2f} min", flush=True)

    lst = out / "_concat.txt"
    lst.write_text("\n".join(f"file '{f.resolve().as_posix()}'" for f in files), encoding="utf-8")
    final = out / "voiceover.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(lst), "-c", "copy", str(final)], check=True)
    (out / "timing.json").write_text(json.dumps(
        {"episode": ep, "engine": engine, "model": model, "voice": voice,
         "scratch": engine == "piper" or model.endswith("-free"),
         "total_sec": round(t, 2), "items": manifest},
        indent=1), encoding="utf-8")
    print(f"\nvoiceover: {final}  ({t/60:.2f} min)")
    print(f"timing map: {out/'timing.json'}")


def sample(ep: str) -> None:
    """One passage, every candidate voice. Cheap, and voice choice is the operator's."""
    epdir = ROOT / ep
    items = parse_timeline((epdir / "SCRIPT.md").read_text(encoding="utf-8"))
    says = [i["text"] for i in items if i["kind"] == "say"]
    passage = says[0] + " " + says[1] if len(says) > 1 else says[0]
    passage = " ".join(passage.split()[:60])
    out = epdir / "vo" / "samples"
    out.mkdir(parents=True, exist_ok=True)
    load_dotenv(Path(r"C:\Users\ALLTRON\.env"))
    key = resolve_api_key()
    (out / "_passage.txt").write_text(passage, encoding="utf-8")
    for name, vid in CANDIDATES.items():
        p = out / f"{name}.mp3"
        tts_to_file(passage, p, api_key=key, model="s2.1-pro", reference_id=vid)
        print(f"  {name:14} {ffprobe_sec(p):5.2f}s  {p}")
    print(f"\npassage: {passage[:120]}...")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep", required=True)
    ap.add_argument("--voice")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--model", default="s2.1-pro-free",
                    help="s2.1-pro-free = free, default voice only; s2.1-pro = paid, custom voice")
    ap.add_argument("--engine", choices=("fish", "piper"), default="fish",
                    help="piper = local/free SCRATCH track for timing; fish = publish quality")
    a = ap.parse_args()

    if a.dry_run:
        items = parse_timeline((ROOT / a.ep / "SCRIPT.md").read_text(encoding="utf-8"))
        t = 0.0
        words = 0
        for i, it in enumerate(items):
            if it["kind"] == "say":
                w = len(it["text"].split())
                words += w
                est = w / (145 / 60)
            else:
                est = it["sec"]
            t += est
            print(f"  {i:03d} {it['kind']:6} {est:6.2f}s  {it.get('text', it.get('note',''))[:74]}")
        n = {k: sum(1 for i in items if i['kind'] == k) for k in ('say', 'beat', 'card', 'visual')}
        print(f"\nblocks: {n}")
        print(f"narration words: {words}")
        print(f"ESTIMATED TOTAL: {t/60:.2f} min  (real value comes from ffprobe after TTS)")
        return
    if a.sample:
        sample(a.ep); return
    if a.engine == "fish" and not a.model.endswith("-free") and not a.voice:
        sys.exit("--voice required for a paid fish model (or use --sample first)")
    build(a.ep, a.voice or "default", a.skip_existing, a.engine, a.model)


if __name__ == "__main__":
    main()
