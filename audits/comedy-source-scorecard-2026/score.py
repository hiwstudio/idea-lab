"""Source scorecard for the long-form comedy-podcast clip channel.

Scores a candidate SOURCE the way the KB says to (note: "Score a clip-source channel on
unclipped inventory in its winning subgenre, not subscribers"). Subscriber count is
deliberately not a column.

Three things decide a source and they are measured separately, never fused into one
composite - the drag scorecard's ranking was flipped by looking at frames after the
numbers, so the numbers stay legible instead of collapsed:

  INVENTORY   full-episode hours (>= 20 min uploads). The raw well.
  SELF-CLIP   share of the catalogue the show has already cut itself (1-8 min uploads),
              plus whether a separate official clips channel exists. Harvested inventory
              is not inventory.
  COMPETITION third-party clip channels already working the source, and their medians.

    py score.py --selftest
    py score.py
"""
import json, subprocess, statistics as st, sys, io, time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = Path(__file__).parent
CACHE = HERE / "cache"; CACHE.mkdir(exist_ok=True)

SOURCES = {
    "MSSP":            "MattandShanesSecretPodcast",   # Pody Pod's source
    "Theo Von":        "TheoVon",                      # JokeWRLD's top source
    "Bad Friends":     "BadFriends",                   # JokeWRLD source
    "Kill Tony":       "KillTony",
    "TigerBelly":      "TigerBelly",
    "Basement Yard":   "TheBasementYard",
    "Whatever":        "whatever",
    "Fighter & Kid":   "TheFighterandTheKid",
    "Stavvy's World":  "StavvysWorld",
    "Bertcast":        "bertkreischer",
    "Trash Tuesday":   "TrashTuesday",
    "YMH":             "ymhstudios",
    "85 South":        "The85SouthShow",
    "Joe Budden":      "JoeBuddenTV",
    "Are You Garbage": "AreYouGarbage",
}

EPISODE_MIN = 20 * 60      # a full episode
SELFCLIP_LO, SELFCLIP_HI = 60, 8 * 60   # a clip the show cut itself


def ytdlp(args, timeout=300, tries=4):
    """Empty output from yt-dlp is a transport failure, not a finding (SSL UNEXPECTED_EOF
    under sustained querying exits 0 having printed nothing). Never cache an empty."""
    for a in range(tries):
        try:
            r = subprocess.run(["yt-dlp", *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=timeout)
            rows = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
            if rows:
                return rows
        except subprocess.TimeoutExpired:
            pass
        if a < tries - 1:
            time.sleep(4 * (a + 1))
    return []


def cached(name, fn):
    f = CACHE / f"{name}.json"
    if f.exists():
        rows = json.loads(f.read_text(encoding="utf-8"))
        if rows:
            return rows
    rows = fn()
    if rows:
        f.write_text(json.dumps(rows), encoding="utf-8")
    return rows


def catalogue(handle):
    return cached(f"src_{handle}", lambda: ytdlp(
        ["--flat-playlist", "--dump-json", f"https://www.youtube.com/@{handle}/videos"]))


def rivals(label):
    """Third-party channels already clipping this source."""
    q = f"{label} podcast clips"
    rows = cached("q_" + label.replace(" ", "_").replace("'", ""),
                  lambda: ytdlp(["--flat-playlist", "--dump-json", f"ytsearch30:{q}"]))
    by = {}
    for r in rows:
        ch = r.get("channel") or "?"
        by.setdefault(ch, []).append(r.get("view_count") or 0)
    return by


def profile(label, handle):
    rows = catalogue(handle)
    if not rows:
        return None
    durs = [(r.get("duration") or 0) for r in rows]
    eps = [r for r, d in zip(rows, durs) if d >= EPISODE_MIN]
    clips = [d for d in durs if SELFCLIP_LO <= d < SELFCLIP_HI]
    ep_views = [r.get("view_count") or 0 for r in eps]
    ts = sorted(r.get("timestamp") or 0 for r in rows if r.get("timestamp"))
    weeks = (ts[-1] - ts[0]) / 604800 if len(ts) > 1 else 0
    riv = rivals(label)
    third = {k: v for k, v in riv.items()
             if label.lower().split()[0] not in k.lower() and len(v) >= 2}
    return dict(
        label=label, handle=handle, n=len(rows),
        ep_n=len(eps), ep_hours=sum(d for d in durs if d >= EPISODE_MIN) / 3600,
        ep_med_views=st.median(ep_views) if ep_views else 0,
        ep_med_min=st.median([d for d in durs if d >= EPISODE_MIN]) / 60 if eps else 0,
        selfclip_n=len(clips), selfclip_pct=100 * len(clips) / len(rows),
        per_week=len(ts) / weeks if weeks else 0,
        rival_n=len(third),
        rival_med=st.median([st.median(v) for v in third.values()]) if third else 0,
        rival_top=sorted(((st.median(v), k) for k, v in third.items()), reverse=True)[:3],
    )


def selftest():
    d = [3600, 120, 1800, 30]          # episode, self-clip, episode, too short to count
    assert sum(x for x in d if x >= EPISODE_MIN) / 3600 == 1.5
    assert len([x for x in d if SELFCLIP_LO <= x < SELFCLIP_HI]) == 1
    assert ytdlp(["--flat-playlist", "--dump-json", "ytsearch1:test"], tries=1)
    print("selftest ok")


def main():
    out = []
    for label, handle in SOURCES.items():
        p = profile(label, handle)
        print(("  ..%s" % label) if p else ("  !!%s FAILED" % label))
        if p:
            out.append(p)
    (HERE / "scorecard.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("\nwrote scorecard.json  n=%d" % len(out))


if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
