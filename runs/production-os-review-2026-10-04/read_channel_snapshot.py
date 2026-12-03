"""Read current YouTube metadata using existing read credentials; never upload or edit.

No OAuth browser login, scope changes, or token-file writes. Saves only non-secret
channel/video summaries in this review folder. Missing/failed reads remain unknown.
"""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv
import json
import socket
import sys

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
socket.setdefaulttimeout(25)
ROOT = Path(r"C:\Users\ALLTRON\channel")
TOKENS = ROOT / "workspace/integrations/youtube/tokens"
REGISTRY = json.loads((ROOT / "workspace/registry/channels.json").read_text(encoding="utf-8-sig"))
EXPECTED = {c["id"]: c.get("channel_id") for c in REGISTRY["channels"]}
EXPECTED["warriors-at-war"] = "UC6PET-K2OAXrtSkmUtBrPYA"  # canonical channel profile
OUTPUT = Path(__file__).with_name("LIVE_CHANNEL_SNAPSHOT.json")
snapshot = {
    "observed_at_utc": datetime.now(timezone.utc).isoformat(),
    "observed_at_local": datetime.now(timezone(timedelta(hours=-6), "America/Guatemala")).isoformat(),
    "method": "YouTube Data API v3; existing read-only OAuth, existing public API key fallback; no external writes",
    "channels": [],
}

for slug in ("throughcut", "all-tron", "warriors-at-war", "recap-lab"):
    result = {"slug": slug, "read_status": "unknown", "expected_channel_id": EXPECTED.get(slug)}
    try:
        token = TOKENS / f"{slug}.json"
        if not token.exists():
            result["read_status"] = "no_existing_read_token"
        else:
            credentials = Credentials.from_authorized_user_file(str(token))
            if not credentials.valid:
                if not credentials.refresh_token:
                    raise RuntimeError("Existing read credential cannot refresh")
                credentials.refresh(Request())
            yt = build("youtube", "v3", credentials=credentials, cache_discovery=False)
            channel = yt.channels().list(part="id,snippet,statistics", mine=True).execute(num_retries=0)
            items = channel.get("items", [])
            if len(items) != 1:
                raise RuntimeError("Channel identity not unambiguous")
            item = items[0]
            result["channel_id"] = item["id"]
            if EXPECTED.get(slug) and item["id"] != EXPECTED[slug]:
                result["read_status"] = "channel_identity_mismatch"
            else:
                result.update(read_status="ok", title=item["snippet"]["title"], statistics=item["statistics"])
                log = ROOT / "channels" / slug / "publishing/upload-log.csv"
                rows = list(csv.DictReader(log.open(encoding="utf-8-sig", newline=""))) if log.exists() else []
                unique_ids = list(dict.fromkeys(row["video_id"] for row in rows if row.get("video_id")))
                ids = unique_ids[-8:]
                if ids:
                    response = yt.videos().list(part="id,snippet,status,statistics", id=",".join(ids)).execute(num_retries=0)
                    result["recent_logged_videos"] = [
                        {"id": v["id"], "title": v["snippet"]["title"],
                         "published_at": v["snippet"].get("publishedAt"),
                         "privacy_status": v["status"].get("privacyStatus"),
                         "upload_status": v["status"].get("uploadStatus"),
                         "scheduled_for": v["status"].get("publishAt"),
                         "contains_synthetic_media": v["status"].get("containsSyntheticMedia"),
                         "statistics": v.get("statistics", {})}
                        for v in response.get("items", [])
                    ]
                    result["requested_ids_not_returned"] = sorted(set(ids) - {v["id"] for v in response.get("items", [])})
    except Exception as exc:
        # Do not persist exception strings, which could include credentials or request URLs.
        result.update(read_status="read_failed", error_type=type(exc).__name__)
    if result["read_status"] in ("no_existing_read_token", "read_failed") and EXPECTED.get(slug):
        result["oauth_read_status"] = result["read_status"]
        try:
            key_path = TOKENS.parent / "api_key.txt"
            if key_path.exists():
                yt = build("youtube", "v3", developerKey=key_path.read_text().strip(), cache_discovery=False)
                response = yt.channels().list(part="id,snippet,statistics", id=EXPECTED[slug]).execute(num_retries=0)
                items = response.get("items", [])
                if len(items) == 1 and items[0]["id"] == EXPECTED[slug]:
                    item = items[0]
                    result.update(read_status="ok_public_only", channel_id=item["id"],
                                  title=item["snippet"]["title"], statistics=item["statistics"])
                    log = ROOT / "channels" / slug / "publishing/upload-log.csv"
                    rows = list(csv.DictReader(log.open(encoding="utf-8-sig", newline=""))) if log.exists() else []
                    ids = list(dict.fromkeys(row["video_id"] for row in rows if row.get("video_id")))[-8:]
                    if ids:
                        response = yt.videos().list(part="id,snippet,status,statistics", id=",".join(ids)).execute(num_retries=0)
                        result["recent_logged_videos"] = [
                            {"id": v["id"], "title": v["snippet"]["title"],
                             "published_at": v["snippet"].get("publishedAt"),
                             "privacy_status": v["status"].get("privacyStatus"),
                             "statistics": v.get("statistics", {})}
                            for v in response.get("items", [])
                        ]
                        result["requested_ids_not_returned"] = sorted(set(ids) - {v["id"] for v in response.get("items", [])})
                        result["missing_id_meaning"] = "Unknown: public API nonreturn is not proof of private/deleted state"
        except Exception as exc:
            result["public_read_error_type"] = type(exc).__name__
    snapshot["channels"].append(result)
    OUTPUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False), flush=True)
print("Saved " + str(OUTPUT))
