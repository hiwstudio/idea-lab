#!/usr/bin/env python3
"""
Assemble the picture cut against the voiceover.

  py tools/render_edit.py --ep ep03-juicero --shot 3     # render one shot, to check it
  py tools/render_edit.py --ep ep03-juicero              # full assembly
  py tools/render_edit.py --ep ep03-juicero --skip-existing

Mode 2 per the Remotion hub: footage is cut here with FFmpeg; animated overlays,
lower thirds and word-synced captions are a LATER Remotion pass over this picture cut.
The voiceover is the clock — every shot boundary comes from vo/timing.json.

FFmpeg is PINNED to the Gyan 8.x build: the first ffmpeg on PATH is ImageMagick's 4.2.3,
which has no xfade, resolves concat paths differently, and is a documented trap here.
"""
from __future__ import annotations
import argparse, json, subprocess, sys, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GYAN = Path(r"C:\Users\ALLTRON\AppData\Local\Microsoft\WinGet\Packages"
            r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
            r"\ffmpeg-8.1.2-full_build\bin\ffmpeg.exe")
if not GYAN.exists():
    sys.exit("Gyan ffmpeg 8.x not found — refusing to fall back to PATH ffmpeg 4.2.3 (no xfade).")
FFMPEG = str(GYAN)

W, H, FPS = 1920, 1080, 30
FONT_SERIF = "C\\:/Windows/Fonts/georgia.ttf"
FONT_MONO = "C\\:/Windows/Fonts/consola.ttf"
BG = "0x101317"          # matches the project's dark ground
FG = "0xE4E6E3"
DIM = "0x99A1AB"

STYLES = {                       # size, font, wrap width (chars)
    "quote":   (56, FONT_SERIF, 42),
    "fact":    (58, FONT_SERIF, 40),
    "dates":   (76, FONT_MONO, 30),
    "endcard": (64, FONT_SERIF, 34),
}


def sources(ep: str) -> dict[str, Path]:
    a = ROOT / ep / "artifacts"
    return {
        "making": a / "juicero-own-making-juice-720p.webm",
        "getstarted": a / "juicero-own-getstarted-720p.webm",
        "bloomberg": a / "bloomberg-400-juicer-720p.webm",
        "fox": ROOT / "ep04-moviepass" / "artifacts" / "fox-business-mitch-lowe-720p.mkv",
    }


def run(args: list[str]) -> None:
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{' '.join(args[:9])}...\n{(r.stderr or '')[-900:]}")


FIT = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
       f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={BG},setsar=1,fps={FPS},format=yuv420p")


def seg_footage(src: Path, start: float, dur: float, out: Path) -> None:
    """Cut dur seconds from start. If the source runs out, freeze the last frame."""
    vf = FIT + f",tpad=stop_mode=clone:stop_duration={dur:.2f}"
    run([FFMPEG, "-v", "error", "-y", "-ss", f"{start:.2f}", "-i", str(src),
         "-t", f"{dur:.2f}", "-an", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)])


def seg_still(src: Path, at: float, dur: float, out: Path, tmp: Path) -> None:
    """One frame, held with an imperceptible push-in. Static is the intent; drift stops it dying."""
    png = tmp / f"still_{out.stem}.png"
    run([FFMPEG, "-v", "error", "-y", "-ss", f"{at:.2f}", "-i", str(src),
         "-frames:v", "1", "-vf", f"scale={W*2}:-1", str(png)])
    frames = max(2, int(dur * FPS))
    # Feed the image ONCE and let zoompan generate d frames. With `-loop 1` ffmpeg supplies
    # a stream of identical frames and zoompan restarts its ramp on each one, so `on` never
    # climbs and the result is a dead-frozen frame - which freezedetect duly flags.
    vf = (f"zoompan=z='min(1.0+0.00040*on,1.07)':d={frames}:s={W}x{H}:fps={FPS}"
          f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)',format=yuv420p")
    run([FFMPEG, "-v", "error", "-y", "-i", str(png), "-an", "-vf", vf,
         "-frames:v", str(frames), "-r", str(FPS),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)])


def seg_card(text: str, style: str, attrib: str | None, dur: float, out: Path, tmp: Path) -> None:
    size, font, wrap = STYLES.get(style, STYLES["quote"])
    lines: list[str] = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, wrap) or [""])
    body = tmp / f"card_{out.stem}.txt"
    body.write_text("\n".join(lines), encoding="utf-8")
    # a drive-letter colon is drawtext's option separator - escape it, as the font paths are
    esc = lambda p: p.as_posix().replace(":", "\\:")
    draws = [f"drawtext=fontfile='{font}':textfile='{esc(body)}'"
             f":fontcolor={FG}:fontsize={size}:line_spacing=8"
             f":x=(w-text_w)/2:y=(h-text_h)/2{'-70' if attrib else ''}"]
    if attrib:
        att = tmp / f"att_{out.stem}.txt"
        att.write_text("\n".join(textwrap.wrap(attrib, 70)), encoding="utf-8")
        draws.append(f"drawtext=fontfile='{FONT_MONO}':textfile='{esc(att)}'"
                     f":fontcolor={DIM}:fontsize=26:line_spacing=10"
                     f":x=(w-text_w)/2:y=h-h/5")
    run([FFMPEG, "-v", "error", "-y", "-f", "lavfi",
         "-i", f"color=c={BG}:s={W}x{H}:r={FPS}:d={dur:.2f}",
         "-vf", ",".join(draws) + ",format=yuv420p", "-an",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(out)])


def seg_black(dur: float, out: Path) -> None:
    run([FFMPEG, "-v", "error", "-y", "-f", "lavfi",
         "-i", f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.2f}",
         "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", str(out)])


def build_shot(shot: dict, spec: dict, srcs: dict, out: Path, tmp: Path) -> None:
    dur = shot["dur"]
    if spec.get("black"):
        return seg_black(dur, out)
    if "card" in spec:
        return seg_card(spec["card"], spec.get("style", "quote"), spec.get("attrib"), dur, out, tmp)

    segs = spec["segs"]
    if len(segs) == 1:
        name, at = segs[0]
        if str(name).startswith("still:"):
            key, _, ts = name[6:].partition("@")
            return seg_still(srcs[key], float(ts), dur, out, tmp)
        return seg_footage(srcs[name], float(at), dur, out)

    # multi-segment: a seg may state its own length as a 3rd element; whatever is left
    # is split evenly among the segs that did not, and the last seg absorbs the remainder.
    fixed = sum(s[2] for s in segs if len(s) > 2)
    free = [s for s in segs if len(s) <= 2]
    each = (dur - fixed) / len(free) if free else 0.0
    parts, used = [], 0.0
    for j, seg in enumerate(segs):
        name, at = seg[0], seg[1]
        if len(seg) > 2:
            d = float(seg[2])
        else:
            d = each
        if j == len(segs) - 1:
            d = max(0.2, dur - used)
        used += d
        p = tmp / f"{out.stem}_p{j}.mp4"
        if str(name).startswith("still:"):
            key, _, ts = name[6:].partition("@")
            seg_still(srcs[key], float(ts), d, p, tmp)
        else:
            seg_footage(srcs[name], float(at), d, p)
        parts.append(p)
    lst = tmp / f"{out.stem}_list.txt"
    lst.write_text("\n".join(f"file '{p.resolve().as_posix()}'" for p in parts), encoding="utf-8")
    run([FFMPEG, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(out)])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep", required=True)
    ap.add_argument("--shot", type=int)
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args()

    epdir = ROOT / a.ep
    shots = json.loads((epdir / "vo" / "shots.json").read_text(encoding="utf-8"))
    smap = json.loads((epdir / "shotmap.json").read_text(encoding="utf-8"))
    srcs = sources(a.ep)
    for k, p in srcs.items():
        if not p.exists():
            sys.exit(f"missing source {k}: {p}")

    edit = epdir / "edit"
    segs_dir, tmp = edit / "shots", edit / "tmp"
    for d in (segs_dir, tmp):
        d.mkdir(parents=True, exist_ok=True)

    todo = [s for s in shots if a.shot is None or s["n"] == a.shot]
    made = []
    for s in todo:
        spec = smap.get(str(s["n"]))
        if spec is None:
            sys.exit(f"shot {s['n']} has no shotmap entry")
        while "same_as" in spec:
            spec = smap[str(spec["same_as"])]
        out = segs_dir / f"{s['n']:02d}.mp4"
        if not (a.skip_existing and out.exists()):
            build_shot(s, spec, srcs, out, tmp)
        got = float(subprocess.check_output(
            [FFMPEG.replace("ffmpeg.exe", "ffprobe.exe"), "-v", "error",
             "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(out)],
            text=True).strip())
        flag = "" if abs(got - s["dur"]) < 0.35 else f"  <-- DRIFT {got - s['dur']:+.2f}s"
        print(f"  {s['n']:02d} want {s['dur']:6.2f}s got {got:6.2f}s{flag}", flush=True)
        made.append(out)

    if a.shot is not None:
        print(f"\nsingle shot: {made[0]}")
        return

    lst = edit / "_shots.txt"
    lst.write_text("\n".join(f"file '{p.resolve().as_posix()}'" for p in made), encoding="utf-8")
    mute = edit / "picture.mp4"
    run([FFMPEG, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
         "-c", "copy", str(mute)])
    # Loudness master BEFORE the AAC encode: per the hub, -14 LUFS / -1 dBTP, and per the
    # KB note a limiter on a WAV intermediate is what actually holds true peak.
    wav = edit / "tmp" / "vo_master.wav"
    src_audio = epdir / "vo" / "voiceover.mp3"
    # TWO-PASS loudnorm. Single-pass lands ~2 LU off (measured -15.9 against a -14 target),
    # so pass 1 measures and pass 2 applies those measurements.
    # Note: alimiter's `level` defaults to ENABLED and auto-levels back to ~0 dBFS, undoing
    # any ceiling — if a limiter is ever added here it must carry level=disabled.
    probe = subprocess.run(
        [FFMPEG, "-hide_banner", "-i", str(src_audio), "-af",
         "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    blob = probe.stderr[probe.stderr.rfind("{"):probe.stderr.rfind("}") + 1]
    m = json.loads(blob)
    second = (f"loudnorm=I=-14:TP=-1.5:LRA=11"
              f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
              f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
              f":offset={m['target_offset']}:linear=true")
    run([FFMPEG, "-v", "error", "-y", "-i", str(src_audio), "-af", second,
         "-ar", "48000", "-c:a", "pcm_s16le", str(wav)])
    final = edit / "assembly.mp4"
    run([FFMPEG, "-v", "error", "-y", "-i", str(mute), "-i", str(wav),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-shortest", str(final)])
    print(f"\nassembly: {final}")


if __name__ == "__main__":
    main()
