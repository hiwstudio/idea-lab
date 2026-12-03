"""Measure every video on a channel, one CSV row each. Resumable — skips finished runs.

    py batch.py <channel-url> [--limit N] [--csv runs/<name>.csv]

Pairs with watch.py. Use when one video is not enough evidence to trust a pattern.
"""
import argparse, csv, json, re, sys
from pathlib import Path

from watch import ROOT, COOKIES_FROM, run, watch

FIELDS = ["id", "views", "title", "duration_sec", "cuts", "cuts_per_sec", "first_cut_sec",
          "median_shot_sec", "hook_words", "error"]


def listing(url, limit):
    code, out, err = run(["yt-dlp", "--no-warnings", "--cookies-from-browser", COOKIES_FROM,
                          "--flat-playlist", "--print", "%(id)s|%(view_count)s|%(title)s", url],
                         timeout=900)
    rows = []
    for line in out.splitlines():
        parts = line.strip().split("|", 2)
        if len(parts) == 3 and re.fullmatch(r"[\w-]{11}", parts[0]):
            rows.append({"id": parts[0], "views": parts[1], "title": parts[2]})
    if not rows:
        raise RuntimeError(f"no videos found: {err.strip()[-400:]}")
    return rows[:limit] if limit else rows


def main(url, limit, csv_path):
    vids = listing(url, limit)
    done = {}
    if csv_path.exists():  # resume: keep rows that already have a measurement
        with csv_path.open(newline="", encoding="utf-8") as fh:
            done = {r["id"]: r for r in csv.DictReader(fh) if r.get("duration_sec")}
    print(f"{len(vids)} videos, {len(done)} already measured", flush=True)

    rows = []
    for i, v in enumerate(vids, 1):
        if v["id"] in done:
            rows.append(done[v["id"]])
            continue
        row = dict(v, error="")
        try:
            s = watch(f"https://www.youtube.com/watch?v={v['id']}", out_name=v["id"])
            row.update({k: s.get(k, "") for k in FIELDS if k in s})
            row["hook_words"] = " ".join(str(s.get("hook_words", "")).split()[:25])
        except Exception as e:
            row["error"] = str(e)[:200]
        rows.append(row)
        print(f"[{i}/{len(vids)}] {v['id']} views={v['views']} "
              f"cuts={row.get('cuts', '-')} {row['error']}", flush=True)

        with csv_path.open("w", newline="", encoding="utf-8") as fh:  # rewrite each time: crash-safe
            w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)

    ok = [r for r in rows if not r["error"]]
    print(f"\ndone: {len(ok)}/{len(rows)} measured -> {csv_path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--csv", default=None)
    a = ap.parse_args()
    out = Path(a.csv) if a.csv else ROOT / "runs" / "batch.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    main(a.url, a.limit, out)
