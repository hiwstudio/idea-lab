#!/usr/bin/env python3
"""
Turn vo/timing.json into a shot list.

A shot starts at every `visual` or `card` cue and runs until the next one — narration
and beats in between play OVER that shot. That is the whole model; the VO is the clock,
per the Remotion hub rule that timing derives from the voiceover, never from guesses.

  py tools/plan_edit.py --ep ep03-juicero            # print the shot list
  py tools/plan_edit.py --ep ep03-juicero --write    # write vo/shots.json
"""
from __future__ import annotations
import argparse, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def shots_from_timing(t: dict) -> list[dict]:
    items = t["items"]
    total = t["total_sec"]
    marks = [i for i in items if i["kind"] in ("visual", "card")]
    shots = []
    for n, m in enumerate(marks):
        end = marks[n + 1]["start"] if n + 1 < len(marks) else total
        # narration that plays over this shot
        said = [i for i in items
                if i["kind"] == "say" and m["start"] <= i["start"] < end]
        shots.append({
            "n": n,
            "kind": m["kind"],
            "start": round(m["start"], 2),
            "dur": round(end - m["start"], 2),
            "cue": m["text"],
            "vo_words": sum(len(s["text"].split()) for s in said),
            "vo_lines": len(said),
        })
    return shots


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep", required=True)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    t = json.loads((ROOT / a.ep / "vo" / "timing.json").read_text(encoding="utf-8"))
    shots = shots_from_timing(t)
    for s in shots:
        print(f"  {s['n']:02d} {s['kind']:6} {s['start']:7.2f}s +{s['dur']:6.2f}s "
              f"vo:{s['vo_lines']:2d}/{s['vo_words']:3d}w  {s['cue'][:70]}")
    print(f"\nshots: {len(shots)}   total {t['total_sec']/60:.2f} min")
    longest = sorted(shots, key=lambda s: -s["dur"])[:5]
    print("longest shots (these need real footage or a slow move on a still):")
    for s in longest:
        print(f"  {s['n']:02d} {s['dur']:6.2f}s  {s['cue'][:64]}")
    if a.write:
        out = ROOT / a.ep / "vo" / "shots.json"
        out.write_text(json.dumps(shots, indent=1), encoding="utf-8")
        print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
