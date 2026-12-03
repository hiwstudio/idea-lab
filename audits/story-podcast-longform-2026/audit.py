"""Breakout test for LONG-FORM podcast clip channels (12-25 min segments/assemblies).

Why not scientist/clipping-network-2026/audit/supply_audit.py: two defects for this job.
  1. It discovers with search type=channel, which the KB note
     "YouTube niche audits must discover channels with search type=video" says floods
     verticals with name-matching 1-sub channels and flips the verdict.
  2. Its classifier is clip-channel := median_dur <= 180s. Every channel in THIS format
     (8-45 min) would classify as "longform-active" and the vertical would read as empty.

So: discover by video (keep the channels that own the results), classify on a long-form
duration band, and apply the KB breakout test - subs < 50k AND median views > 25k.

ponytail: yt-dlp only, no Data API. Discovery via search.list would cost 100 units/query;
yt-dlp does the same query free and follower counts come off any video's metadata.

    py audit.py --selftest
    py audit.py
"""
import json, subprocess, statistics as st, sys, io, time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = Path(__file__).parent
CACHE = HERE / "cache"
CACHE.mkdir(exist_ok=True)

# Clip-format phrasing, never topic phrasing (KB: broad topic queries return rights
# holders and unrelated mega-channels, which made 4 of 7 verticals unreadable).
VERTICALS = {
    "story-podcast": [
        "podcast story clips", "craziest podcast stories", "survival story podcast clip",
        "near death experience podcast clip", "scary podcast stories compilation",
        "military story podcast clips", "prison story podcast clip",
        "paranormal podcast clips", "best podcast stories compilation",
        "true crime podcast clips",
    ],
    "CONTROL-info-podcast": [
        "AI podcast clips", "tech podcast clips", "business podcast clips",
        "science podcast clips", "startup founder podcast clips",
        "productivity podcast clips", "health podcast clips",
        "economics podcast clips", "psychology podcast clips",
        "technology interview clips",
    ],
}

MIN_DUR, MAX_DUR = 8 * 60, 45 * 60   # the long-form clip/assembly band
SUB_CEIL, VIEW_FLOOR = 50_000, 25_000  # KB breakout test


def ytdlp(args, timeout=180, tries=4):
    """Retries on empty. SSL UNEXPECTED_EOF appears under sustained querying and yt-dlp
    exits 0 having printed nothing - so an empty result is a transport failure, not a
    finding, and must never be mistaken for one."""
    for a in range(tries):
        r = subprocess.run(["yt-dlp", *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        rows = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
        if rows:
            return rows
        if a < tries - 1:
            time.sleep(5 * 2 ** a)
    return []


def cached(name, fn):
    p = CACHE / (name.replace("/", "_").replace(":", "_") + ".json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    v = fn()
    if not v:
        return v                          # never cache a zero - it may be a failed fetch
    tmp = p.with_suffix(".tmp")           # temp-then-replace, never open('w') over live data
    tmp.write_text(json.dumps(v), encoding="utf-8")
    tmp.replace(p)
    return v


def classify(med_dur, n):
    """A long-form clip channel posts 8-45 min videos and has a real catalogue."""
    if med_dur is None or n < 5:
        return "too-thin"
    if med_dur < MIN_DUR:
        return "short-form"
    if med_dur > MAX_DUR:
        return "full-episode"     # the podcast itself, not a clipper
    return "longform-clip"


def selftest():
    assert classify(None, 40) == "too-thin"
    assert classify(900, 3) == "too-thin"          # thin catalogue beats duration
    assert classify(60, 40) == "short-form"
    assert classify(7200, 40) == "full-episode"
    assert classify(900, 40) == "longform-clip"
    assert classify(MIN_DUR, 40) == "longform-clip"   # band inclusive both ends
    assert classify(MAX_DUR, 40) == "longform-clip"
    assert classify(MIN_DUR - 1, 40) == "short-form"
    assert classify(MAX_DUR + 1, 40) == "full-episode"
    print("selftest ok")


def discover(vertical):
    chans = {}
    for q in VERTICALS[vertical]:
        rows = cached(f"q_{vertical}_{q}", lambda: ytdlp(
            ["--flat-playlist", "--dump-json", f"ytsearch40:{q}"]))
        for r in rows:
            cid = r.get("channel_id") or r.get("uploader_id")
            if cid:
                chans.setdefault(cid, r.get("channel") or r.get("uploader") or "?")
        print(f"  {vertical} / {q!r}: {len(rows)} results, {len(chans)} channels so far", flush=True)
    return chans


def profile(cid, name):
    rows = cached(f"c_{cid}", lambda: ytdlp(
        ["--flat-playlist", "--playlist-end", "60", "--dump-json",
         f"https://www.youtube.com/channel/{cid}/videos"]))
    if not rows:
        return None
    views = [r.get("view_count") or 0 for r in rows]
    durs = [r.get("duration") or 0 for r in rows]
    return {"channel_id": cid, "name": name, "n": len(rows),
            "med_views": st.median(views), "med_dur": st.median(durs),
            "max_views": max(views)}


def subs_of(cid):
    rows = cached(f"s_{cid}", lambda: ytdlp(
        ["--playlist-end", "1", "--dump-json", "--no-warnings",
         f"https://www.youtube.com/channel/{cid}/videos"]))
    return rows[0].get("channel_follower_count") if rows else None


def main():
    out = {}
    for vertical in VERTICALS:
        print(f"\n=== {vertical} ===", flush=True)
        chans = discover(vertical)
        profiles = []
        for i, (cid, name) in enumerate(chans.items(), 1):
            try:
                p = profile(cid, name)
            except Exception as e:
                print(f"  [{i}/{len(chans)}] {name}: FAILED {e}", flush=True)
                continue
            if not p:
                continue
            p["vertical"] = vertical
            p["class"] = classify(p["med_dur"], p["n"])
            profiles.append(p)
            print(f"  [{i}/{len(chans)}] {p['class']:<14} med={p['med_views']:>9,.0f}v "
                  f"{p['med_dur']/60:>5.1f}m  {name[:40]}", flush=True)
        # subs only for channels that could pass - one extra fetch each, not 150
        for p in profiles:
            if p["class"] == "longform-clip" and p["med_views"] > VIEW_FLOOR:
                p["subs"] = subs_of(p["channel_id"])
        out[vertical] = profiles
        (HERE / "profiles.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("\nwrote profiles.json")


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
