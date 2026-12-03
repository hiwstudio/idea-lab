"""Competition pass for the shortlisted sources. Separate from score.py because the
rival column there is not trustworthy: its len(v)>=2 filter dropped real clippers and its
name-substring exclusion let contamination through (a motivational-speech channel scored as
the top 'Fighter & Kid clipper'). Same lesson as the story audit - candidates get read.

Emits raw channel lists for hand-classification. No ranking here on purpose.
"""
import json, subprocess, statistics as st, sys, io, time, collections
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = Path(__file__).parent; C = HERE / "cache"

SHORT = {
    "Kill Tony": "Kill Tony", "Bad Friends": "Bad Friends", "Theo Von": "Theo Von",
    "TigerBelly": "TigerBelly", "Joe Budden": "Joe Budden Podcast",
    "Stavvys World": "Stavvy's World", "Basement Yard": "The Basement Yard",
}
QS = ["%s best moments", "%s funniest moments", "%s compilation"]


def ytdlp(args, tries=4):
    for a in range(tries):
        try:
            r = subprocess.run(["yt-dlp", *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=300)
            rows = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
            if rows:
                return rows
        except subprocess.TimeoutExpired:
            pass
        if a < tries - 1:
            time.sleep(4 * (a + 1))
    return []


def main():
    out = {}
    for key, name in SHORT.items():
        f = C / ("riv_" + key.replace(" ", "_") + ".json")
        if f.exists() and json.loads(f.read_text(encoding="utf-8")):
            rows = json.loads(f.read_text(encoding="utf-8"))
        else:
            rows = []
            for q in QS:
                rows += ytdlp(["--flat-playlist", "--dump-json", "ytsearch20:" + q % name])
            if rows:
                f.write_text(json.dumps(rows), encoding="utf-8")
        by = collections.defaultdict(list)
        for r in rows:
            by[r.get("channel") or "?"].append(
                ((r.get("view_count") or 0), (r.get("duration") or 0) / 60))
        print("=== %s  (%d results, %d channels) ===" % (key, len(rows), len(by)))
        for ch, v in sorted(by.items(), key=lambda kv: -st.median([x[0] for x in kv[1]]))[:11]:
            print("   %-34s n=%2d med=%9d dur=%6.1fm" % (
                ch[:34], len(v), st.median([x[0] for x in v]), st.median([x[1] for x in v])))
        print()
        out[key] = {k: [st.median([x[0] for x in v]), len(v)] for k, v in by.items()}
    (HERE / "rivals.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


main()
