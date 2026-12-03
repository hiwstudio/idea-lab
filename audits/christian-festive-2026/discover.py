# ponytail: one-shot discovery; search.list costs 100 units/query, ~24 queries.
import json, urllib.request, urllib.parse, statistics as st, sys
from pathlib import Path
K = Path(r"C:\Users\ALLTRON\channel\workspace\integrations\youtube\api_key.txt").read_text().strip()
OUT = Path(__file__).parent
def api(ep, **p):
    p["key"] = K
    return json.load(urllib.request.urlopen("https://www.googleapis.com/youtube/v3/%s?%s" % (ep, urllib.parse.urlencode(p))))
Q = {
 "christmas": ["christmas story of jesus", "true meaning of christmas", "nativity story", "christmas bible story",
               "jesus birth animation", "christmas sermon short", "christmas carol meaning"],
 "season": ["easter story jesus", "good friday crucifixion", "advent devotional", "thanksgiving prayer",
            "pentecost explained"],
 "evergreen": ["bible story animation", "prayer before sleep", "jesus loves you", "bible verse of the day",
               "christian motivation", "bible facts you didn't know", "faith testimony", "god message for you today",
               "worship song", "christian kids bible story"],
}
rows = []
for lane, qs in Q.items():
    for q in qs:
        for dur in ("short", "medium"):
            r = api("search", part="snippet", q=q, type="video", videoDuration=dur, order="viewCount",
                    publishedAfter="2024-06-01T00:00:00Z", maxResults=25, relevanceLanguage="en")
            for it in r.get("items", []):
                rows.append({"lane": lane, "q": q, "dur": dur, "vid": it["id"]["videoId"],
                             "ch": it["snippet"]["channelId"], "chTitle": it["snippet"]["channelTitle"],
                             "title": it["snippet"]["title"], "pub": it["snippet"]["publishedAt"]})
        print(q, file=sys.stderr)
# video stats
vids = list({r["vid"] for r in rows})
vs = {}
for i in range(0, len(vids), 50):
    for it in api("videos", part="statistics", id=",".join(vids[i:i+50]))["items"]:
        vs[it["id"]] = int(it["statistics"].get("viewCount", 0))
for r in rows: r["views"] = vs.get(r["vid"], 0)
(OUT / "search_rows.json").write_text(json.dumps(rows, indent=1))
print(len(rows), "rows", len({r['ch'] for r in rows}), "channels")
