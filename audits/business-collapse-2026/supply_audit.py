"""Incumbent audit: is faceless long-form business-collapse documentary a served or dead vertical?

Forked from scientist/projects/clipping-network-2026/audit/supply_audit.py. Same method,
same controls discipline (KB: "absence of search results is not an underserved market -
count incumbents AND their views-per-sub, against a control vertical"). Only the vertical
list, the classifier and the summary changed - a clip channel is short+frequent, a doc
channel is long+infrequent, so the old thresholds would have called every target inactive.

    py supply_audit.py            # full run (resumable)
    py supply_audit.py --selftest # classifier check, no API calls

ponytail: stdlib urllib, no google-api-client - one GET per endpoint is not worth a
dependency or an auth flow.
"""
import json, sys, time, statistics, re
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from datetime import datetime, timezone, timedelta

HERE = Path(__file__).parent
KEY_FILE = Path(r"C:\Users\ALLTRON\channel\workspace\integrations\youtube\api_key.txt")
API = "https://www.googleapis.com/youtube/v3/"

# Targets are the proposed territory. Controls are established faceless long-form doc
# ecosystems - they define what a HEALTHY served vertical looks like, so the target
# numbers are readable instead of just "some number".
VERTICALS = {
    "business-collapse":  ["rise and fall of company", "how company went bankrupt",
                           "company collapse documentary", "business failure documentary",
                           "corporate downfall explained"],
    "product-failure":    ["why this product failed", "failed product documentary",
                           "tech product failure explained", "discontinued product history",
                           "worst product launch"],
    "finance-fraud":      ["corporate fraud documentary", "ponzi scheme documentary",
                           "financial scandal explained", "white collar fraud documentary",
                           "biggest financial fraud"],
    # --- controls: known-healthy faceless long-form documentary verticals ---
    "CONTROL-engineering-disaster": ["engineering disaster documentary", "plane crash investigation",
                                     "structural failure analysis", "disaster analysis documentary",
                                     "why it collapsed engineering"],
    "CONTROL-true-crime":  ["true crime documentary", "true crime case analysis",
                            "unsolved case documentary", "criminal case explained"],
    "CONTROL-history-doc": ["history documentary channel", "ancient history documentary",
                            "fall of empire documentary", "historical deep dive"],
}

CUTOFF_DAYS = 90          # window for cadence measurement
FRESH_DAYS = 365          # window for the un-inflated views figure
RECENT_SAMPLE = 50        # uploads pulled per channel

# A doc channel is LONG and INFREQUENT - the opposite thresholds to the clip audit.
MIN_DOC_SECONDS = 480     # 8 min: below this it is not a documentary format
MIN_ACTIVE_90D = 2        # ~monthly. A doc channel posting less than that is dormant.


def get(endpoint, key, soft_missing=False, **params):
    """soft_missing: a 404 playlistNotFound is expected for terminated/empty channels -
    return None rather than dying. Everything else still crashes (only ever swallow the
    specific expected error, a quiet zero is a bug)."""
    params["key"] = key
    url = API + endpoint + "?" + urlencode(params)
    for attempt in range(5):
        try:
            with urlopen(url, timeout=30) as r:
                return json.load(r)
        except HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            # 403 quotaExceeded = the 10k unit budget. 429 = the SEPARATE "Search Queries
            # per day" cap, which search.list burns far faster than the unit budget suggests.
            if (e.code == 403 and "quotaExceeded" in body) or e.code == 429:
                raise SystemExit("SEARCH QUOTA EXCEEDED - stopping. Discovery is cached per "
                                 "vertical; re-run tomorrow to resume. Profiling cached "
                                 "channels still works now: --profile-only")
            if e.code == 404 and soft_missing and "playlistNotFound" in body:
                return None
            if e.code in (500, 503) and attempt < 4:
                time.sleep(2 ** attempt)
                continue
            raise SystemExit(f"HTTP {e.code} on {endpoint}: {body[:400]}")
        except (URLError, TimeoutError, ConnectionError, OSError) as e:
            if attempt < 4:
                time.sleep(2 ** attempt)
                continue
            raise SystemExit(f"network failure on {endpoint} after 5 tries: {e}")
    raise SystemExit("unreachable")


def save_json(path, obj):
    """ponytail: temp-then-replace, never open('w') over live data (KB rule)."""
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1), encoding="utf-8")
    assert json.loads(tmp.read_text(encoding="utf-8")) is not None
    tmp.replace(path)


def parse_duration(iso):
    """PT1M30S -> 90. Returns None if unparseable."""
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return None
    d, h, mi, s = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def classify(median_dur, uploads_90d):
    """'doc-channel' = long-form and still publishing. Deliberately crude and stated as such."""
    if median_dur is None:
        return "inactive"
    if median_dur >= MIN_DOC_SECONDS:
        return "doc-channel" if uploads_90d >= MIN_ACTIVE_90D else "doc-dormant"
    return "short-form" if uploads_90d >= MIN_ACTIVE_90D else "inactive"


def selftest():
    assert parse_duration("PT1M30S") == 90
    assert parse_duration("PT45S") == 45
    assert parse_duration("PT2H3M4S") == 7384
    assert parse_duration("P1DT2H") == 93600
    assert parse_duration("garbage") is None
    assert classify(1200, 6) == "doc-channel"
    assert classify(1200, 0) == "doc-dormant"
    assert classify(480, 2) == "doc-channel"        # boundary inclusive both sides
    assert classify(479, 2) == "short-form"
    assert classify(1200, 1) == "doc-dormant"       # below MIN_ACTIVE_90D
    assert classify(60, 40) == "short-form"
    assert classify(60, 0) == "inactive"
    assert classify(None, 99) == "inactive"
    print("selftest ok")


# v1 searched type=channel, which matches channel NAMES and descriptions, not content -
# it returned Moriah Elizabeth for "why this product failed" and a swarm of 1-sub channels
# that had simply named themselves after the query. type=video matches what a channel
# actually publishes, then we keep whoever owns those videos. v1 files are preserved:
# their slop-density reading is a real finding, just not a demand measurement.
BY_VIDEO = "--by-video" in sys.argv
SUF = "-v2" if BY_VIDEO else ""
RAW = HERE / f"channels-raw{SUF}.json"
OUT = HERE / f"supply-audit{SUF}.json"


def discover(key):
    """Stage 1: search + channel stats. Cached per vertical - search.list costs 100 units
    a call, so a crash must never re-spend a vertical already paid for."""
    cache = json.loads(RAW.read_text(encoding="utf-8")) if RAW.exists() else {}
    seen = cache.get("channels", {})
    done = set(cache.get("verticals_done", []))
    if seen:
        print(f"resuming discovery: {len(seen)} channels, {len(done)}/{len(VERTICALS)} verticals cached")

    for vertical, queries in VERTICALS.items():
        if vertical in done:
            continue
        ids, hits = {}, {}
        for q in queries:
            r = get("search", key, part="snippet", q=q,
                    type="video" if BY_VIDEO else "channel",
                    maxResults=50, order="relevance")
            for it in r.get("items", []):
                cid = it["snippet"]["channelId"]
                ids.setdefault(cid, q)
                # how many result videos a channel owns across the query set: a channel
                # that keeps reappearing genuinely makes this content, one that appears
                # once may be a single stray upload.
                hits[cid] = hits.get(cid, 0) + 1
        print(f"{vertical}: {len(ids)} unique channels from {len(queries)} queries", flush=True)

        cids = [c for c in ids if c not in seen]
        for i in range(0, len(cids), 50):
            r = get("channels", key, part="snippet,statistics,contentDetails",
                    id=",".join(cids[i:i + 50]))
            for ch in r.get("items", []):
                st, cd = ch.get("statistics", {}), ch.get("contentDetails", {})
                seen[ch["id"]] = {
                    "vertical": vertical,
                    "channel_id": ch["id"],
                    "title": ch["snippet"]["title"],
                    "published": ch["snippet"]["publishedAt"][:10],
                    "subs": None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0)),
                    "videos": int(st.get("videoCount", 0)),
                    "views": int(st.get("viewCount", 0)),
                    "uploads_playlist": cd.get("relatedPlaylists", {}).get("uploads"),
                    "found_via": ids[ch["id"]],
                    "query_hits": hits.get(ch["id"], 0),
                }
        done.add(vertical)
        save_json(RAW, {"verticals_done": sorted(done), "channels": seen})
    return seen


def audit():
    key = KEY_FILE.read_text(encoding="utf-8").strip()
    now = datetime.now(timezone.utc)
    cutoff, fresh_cut = now - timedelta(days=CUTOFF_DAYS), now - timedelta(days=FRESH_DAYS)
    # playlistItems/videos cost 1 unit and draw on a different budget than search, so a
    # search-quota day still allows profiling whatever discovery already paid for.
    if "--profile-only" in sys.argv:
        seen = json.loads(RAW.read_text(encoding="utf-8"))["channels"]
        print(f"profile-only: {len(seen)} cached channels, skipping discovery")
    else:
        seen = discover(key)

    done = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    if done:
        print(f"resuming: {len(done)} already profiled")
    todo = [c for c in seen if c not in done]
    missing_playlist = 0

    for n, cid in enumerate(todo, 1):
        row = dict(seen[cid])
        pl = row.pop("uploads_playlist", None)
        row.update(uploads_90d=0, median_duration_s=None, median_views=None,
                   median_views_1y=None, klass="inactive")
        r = get("playlistItems", key, soft_missing=True, part="contentDetails",
                playlistId=pl, maxResults=RECENT_SAMPLE) if pl else None
        if r is None:
            missing_playlist += 1
            done[cid] = row
            continue

        recent, when = 0, {}
        for it in r.get("items", []):
            ts = it["contentDetails"].get("videoPublishedAt")
            vid = it["contentDetails"]["videoId"]
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00")) if ts else None
            if dt and dt >= cutoff:
                recent += 1
            when[vid] = dt
        vids = list(when)
        durs, vws, vws_fresh = [], [], []
        for i in range(0, len(vids), 50):
            rv = get("videos", key, part="contentDetails,statistics", id=",".join(vids[i:i + 50]))
            for v in rv.get("items", []):
                d = parse_duration(v.get("contentDetails", {}).get("duration"))
                if d is not None:
                    durs.append(d)
                vc = v.get("statistics", {}).get("viewCount")
                if vc is not None:
                    vws.append(int(vc))
                    # views on a 4-year-old upload are cumulative, not demand. Keep a
                    # last-12-months figure so slow channels are not flattered by history.
                    dt = when.get(v["id"])
                    if dt and dt >= fresh_cut:
                        vws_fresh.append(int(vc))
        row["uploads_90d"] = recent
        row["median_duration_s"] = int(statistics.median(durs)) if durs else None
        row["median_views"] = int(statistics.median(vws)) if vws else None
        row["median_views_1y"] = int(statistics.median(vws_fresh)) if vws_fresh else None
        row["klass"] = classify(row["median_duration_s"], recent)
        done[cid] = row

        if n % 50 == 0:
            save_json(OUT, done)
            print(f"  profiled {n}/{len(todo)}", flush=True)

    save_json(OUT, done)
    print(f"\nwrote {OUT}  ({len(done)} channels, {missing_playlist} with no reachable uploads)")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        audit()
