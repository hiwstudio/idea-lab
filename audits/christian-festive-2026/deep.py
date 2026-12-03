# Per-channel: subs, uploads in last 18 months, median views, December vs off-season median.
import json, urllib.request, urllib.parse, statistics as st, re
from pathlib import Path
from collections import defaultdict
K = Path(r"C:\Users\ALLTRON\channel\workspace\integrations\youtube\api_key.txt").read_text().strip()
def api(ep, **p):
    p["key"] = K
    return json.load(urllib.request.urlopen("https://www.googleapis.com/youtube/v3/%s?%s" % (ep, urllib.parse.urlencode(p))))
rows = json.load(open("search_rows.json"))
agg = defaultdict(lambda: {"best": 0, "lanes": set(), "title": ""})
for r in rows:
    a = agg[r["ch"]]; a["best"] = max(a["best"], r["views"]); a["lanes"].add(r["lane"]); a["title"] = r["chTitle"]
top = sorted(agg, key=lambda c: -agg[c]["best"])[:70]
def dur(s):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s); h, mi, se = (0,0,0) if not m else (int(x or 0) for x in m.groups()); return h*3600+mi*60+se
out = []
for i in range(0, len(top), 50):
    for it in api("channels", part="statistics,contentDetails,snippet", id=",".join(top[i:i+50]))["items"]:
        c = it["id"]; up = it["contentDetails"]["relatedPlaylists"]["uploads"]
        ids, tok = [], None
        for _ in range(4):  # up to 200 uploads
            kw = dict(part="contentDetails", playlistId=up, maxResults=50)
            if tok: kw["pageToken"] = tok
            try: pl = api("playlistItems", **kw)
            except Exception: break
            ids += [x["contentDetails"]["videoId"] for x in pl["items"]]
            tok = pl.get("nextPageToken")
            if not tok: break
        vids = []
        for j in range(0, len(ids), 50):
            for v in api("videos", part="statistics,contentDetails,snippet", id=",".join(ids[j:j+50]))["items"]:
                vids.append({"t": v["snippet"]["title"], "pub": v["snippet"]["publishedAt"][:10],
                             "views": int(v["statistics"].get("viewCount", 0)), "sec": dur(v["contentDetails"]["duration"])})
        out.append({"id": c, "title": it["snippet"]["title"], "created": it["snippet"]["publishedAt"][:10],
                    "subs": int(it["statistics"].get("subscriberCount", 0)), "total": int(it["statistics"].get("viewCount", 0)),
                    "nvid": int(it["statistics"].get("videoCount", 0)), "lanes": sorted(agg[c]["lanes"]), "best_hit": agg[c]["best"], "vids": vids})
json.dump(out, open("channels.json", "w"))
print(len(out))
