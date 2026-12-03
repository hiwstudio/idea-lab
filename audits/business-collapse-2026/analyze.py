"""Read supply-audit.json and answer the four questions the raw table hides:
contamination by big general/news channels, real demand (views per upload, not subs),
whether small channels can win, and whether NEW channels can still enter."""
import json, statistics, sys
from datetime import date
from pathlib import Path

SRC = "supply-audit-v2.json" if "--v2" in sys.argv else "supply-audit.json"
rows = list(json.loads((Path(__file__).parent / SRC).read_text("utf-8")).values())
print(f"source: {SRC}  ({len(rows)} channels)\n")
VERT = ["business-collapse", "product-failure", "finance-fraud",
        "CONTROL-engineering-disaster", "CONTROL-true-crime", "CONTROL-history-doc"]


def med(xs):
    xs = [x for x in xs if x is not None]
    return int(statistics.median(xs)) if xs else 0


def docs(v):
    return [r for r in rows if r["vertical"] == v and r["klass"] == "doc-channel"]


print("=" * 100)
print("1. CONTAMINATION CHECK - top 10 doc channels by subs per vertical")
print("   (if these are news networks, the vertical's numbers are not about faceless docs)")
print("=" * 100)
for v in VERT:
    d = sorted(docs(v), key=lambda r: r["subs"] or 0, reverse=True)
    print(f"\n--- {v}  ({len(d)} doc channels) ---")
    for r in d[:10]:
        print(f"  {(r['subs'] or 0):>10,} subs | med {(r['median_views'] or 0):>9,} views "
              f"| {r['uploads_90d']:>3} up/90d | {(r['median_duration_s'] or 0)//60:>3}min "
              f"| {r['published'][:4]} | {r['title'][:40]}")

print("\n" + "=" * 100)
print("2. DEMAND - median views per upload beats subscriber count as a signal")
print("=" * 100)
print(f"{'vertical':30} {'docs':>5} {'medViews':>9} {'med1yr':>9} {'p75_1yr':>9} {'medSubs':>9} "
      f"{'v/sub':>6} {'up/90d':>7} {'min':>4}")
print("-" * 100)
for v in VERT:
    d = docs(v)
    if not d:
        continue
    mv, m1 = med([r["median_views"] for r in d]), med([r["median_views_1y"] for r in d])
    fresh = sorted(r["median_views_1y"] or 0 for r in d)
    p75 = fresh[int(len(fresh) * 0.75)] if fresh else 0
    ms = med([r["subs"] for r in d])
    print(f"{v:30} {len(d):5} {mv:9,} {m1:9,} {p75:9,} {ms:9,} "
          f"{(mv / ms if ms else 0):6.2f} {med([r['uploads_90d'] for r in d]):7} "
          f"{med([r['median_duration_s'] for r in d]) // 60:4}")

print("\n" + "=" * 100)
print("3. SMALL-BUT-WORKING - doc channels under 100k subs whose median upload beats their sub count")
print("   (proof the algorithm still distributes to newcomers rather than only to incumbents)")
print("=" * 100)
for v in VERT:
    d = docs(v)
    hits = [r for r in d if (r["subs"] or 0) < 100_000
            and (r["median_views_1y"] or 0) > max(r["subs"] or 1, 1)]
    pct = 100 * len(hits) / len(d) if d else 0
    print(f"\n{v:30} {len(hits):>3} of {len(d):>3} doc channels ({pct:.0f}%)")
    for r in sorted(hits, key=lambda r: r["median_views_1y"] or 0, reverse=True)[:6]:
        ratio = (r["median_views_1y"] or 0) / max(r["subs"] or 1, 1)
        print(f"     {(r['subs'] or 0):>8,} subs | med1yr {(r['median_views_1y'] or 0):>8,} "
              f"| {ratio:>5.1f}x subs | est {r['published'][:4]} | {r['title'][:38]}")

print("\n" + "=" * 100)
print("4. NEW-ENTRANT WINDOW - channels created in the last 3 years, and how they are doing")
print("   (the number that actually decides 'can I still start one of these today')")
print("=" * 100)
cut = f"{date.today().year - 3}-01-01"
print(f"{'vertical':30} {'new':>5} {'%ofdocs':>8} {'med1yr':>9} {'medSubs':>9} {'best 1yr':>10}")
print("-" * 100)
for v in VERT:
    d = docs(v)
    new = [r for r in d if r["published"] >= cut]
    if not d:
        continue
    best = max((r["median_views_1y"] or 0) for r in new) if new else 0
    print(f"{v:30} {len(new):5} {100*len(new)/len(d):7.0f}% {med([r['median_views_1y'] for r in new]):9,} "
          f"{med([r['subs'] for r in new]):9,} {best:10,}")
for v in VERT:
    new = sorted([r for r in docs(v) if r["published"] >= cut],
                 key=lambda r: r["median_views_1y"] or 0, reverse=True)[:5]
    if new:
        print(f"\n  --- {v}, best post-{cut[:4]} entrants ---")
        for r in new:
            print(f"     {(r['subs'] or 0):>8,} subs | med1yr {(r['median_views_1y'] or 0):>8,} "
                  f"| {r['uploads_90d']:>3} up/90d | est {r['published']} | {r['title'][:38]}")

print("\n" + "=" * 100)
print("5. THE DECISION TABLE - targets vs controls on identical method")
print("   ENTRY SCORE = median views of post-2023 entrants / median views of all doc channels.")
print("   High = newcomers perform near incumbents, i.e. the door is open.")
print("=" * 100)
print(f"{'vertical':30} {'docs':>5} {'medViews1y':>11} {'new23+':>7} {'newMed1y':>10} {'entry':>7} "
      f"{'>=50k n':>8} {'medMin':>7}")
print("-" * 100)
for v in VERT:
    d = docs(v)
    if not d:
        print(f"{v:30}    -   (no data - discovery did not complete)")
        continue
    allmed = med([r["median_views_1y"] for r in d])
    new = [r for r in d if r["published"] >= cut]
    newmed = med([r["median_views_1y"] for r in new])
    work = [r for r in d if (r["median_views_1y"] or 0) >= 50_000]
    print(f"{v:30} {len(d):5} {allmed:11,} {len(new):7} {newmed:10,} "
          f"{(newmed/allmed if allmed else 0):7.2f} {len(work):8} "
          f"{med([r['median_duration_s'] for r in work]) // 60 if work else 0:7}")
print("\nQuery-relevance check (channels matching 3+ of a vertical's queries own that territory):")
for v in VERT:
    core = sorted([r for r in docs(v) if r.get("query_hits", 0) >= 3],
                  key=lambda r: r.get("query_hits", 0), reverse=True)[:6]
    if core:
        print(f"  {v}: " + ", ".join(f"{r['title'][:24]}({r['query_hits']})" for r in core))
