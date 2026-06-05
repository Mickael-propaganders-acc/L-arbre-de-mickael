#!/bin/bash
# export-user-timeline.sh — export a public user's recent timeline (up to X API v2
#                          ~3,200 tweet ceiling) via /2/users/:id/tweets, with
#                          media expansions and a video-bearing flag.
#
# Usage: export-user-timeline.sh <handle> [--max-tweets N] [--dry-run]
#
# Output (per handle, today's date):
#   $EHOY_DATA_ROOT/raw/x/users/<handle>/YYYY-MM-DD/tweets.json     # all
#   $EHOY_DATA_ROOT/raw/x/users/<handle>/YYYY-MM-DD/videos.json     # _hasVideo subset
#   $EHOY_DATA_ROOT/raw/x/users/<handle>/YYYY-MM-DD/metadata.json   # run info, counts, cost
#
# Limitations (X API v2):
#   - /2/users/:id/tweets caps at ~3,200 most-recent tweets per user (server-side).
#     Replies are included; retweets surface as referenced_tweets entries.
#   - Pinned tweets older than the 3,200 ceiling won't appear.
#   - Suspended/locked accounts return 401/403; we stop cleanly and save partials.
#
# Cost (Pay-Per-Use v2): ~$0.005 per tweet body returned.
#
# [CUSTOM] Created 2026-05-30 for task #205 — model: export-bookmarks.sh. See
#          architecture/x-api.md for the canonical xurl setup.

set -euo pipefail

EHOY_DATA_ROOT="${EHOY_DATA_ROOT:-$HOME/local/ehoy-data}"
BEHEMOTH_HOST="${X_API_HOST:-Minh-Macbook-Pro-Behemoth}"
HARD_CAP=3200
DRY_RUN=0
MAX_TWEETS=$HARD_CAP
HANDLE=""

while [ $# -gt 0 ]; do
  case "$1" in
    --max-tweets) MAX_TWEETS="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help)
      sed -n '1,30p' "$0"; exit 0 ;;
    -*) echo "Unknown flag: $1" >&2; exit 64 ;;
    *) HANDLE="$1"; shift ;;
  esac
done

[ -z "$HANDLE" ] && { echo "Usage: $0 <handle> [--max-tweets N] [--dry-run]" >&2; exit 64; }
HANDLE="${HANDLE#@}"

TODAY=$(date +%Y-%m-%d)
OUT_DIR="$EHOY_DATA_ROOT/raw/x/users/$HANDLE/$TODAY"
mkdir -p "$OUT_DIR"

# ---------- xurl dispatch (same pattern as export-bookmarks.sh) ----------
xurl_via=""
if command -v xurl >/dev/null 2>&1 && xurl auth status 2>/dev/null | grep -qE 'oauth2: [a-zA-Z0-9_-]'; then
  xurl_via="local"
else
  xurl_via="ssh"
fi
echo "→ xurl dispatch: $xurl_via"
echo "→ handle:        @$HANDLE"
echo "→ max-tweets:    $MAX_TWEETS$([ $DRY_RUN -eq 1 ] && echo ' (dry-run: single page only)' )"
echo "→ output:        $OUT_DIR"

START_TS=$(date -u +%s)

# Export for python heredoc consumption
export HANDLE OUT_DIR DRY_RUN MAX_TWEETS HARD_CAP xurl_via BEHEMOTH_HOST

python3 - <<'PYEOF'
import json, os, subprocess, sys, time
from datetime import datetime, timezone

HANDLE       = os.environ["HANDLE"]
OUT_DIR      = os.environ["OUT_DIR"]
DRY_RUN      = os.environ["DRY_RUN"] == "1"
MAX_TWEETS   = int(os.environ["MAX_TWEETS"])
HARD_CAP     = int(os.environ["HARD_CAP"])
XURL_VIA     = os.environ["xurl_via"]
BEHEMOTH     = os.environ["BEHEMOTH_HOST"]

def xurl(path):
    if XURL_VIA == "local":
        cmd = ["xurl", path]
    else:
        cmd = ["ssh", BEHEMOTH, f"xurl {path}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        return {"_error": "subprocess", "stderr": r.stderr, "stdout": r.stdout}
    try:
        return json.loads(r.stdout)
    except Exception as e:
        return {"_error": f"json: {e}", "raw": r.stdout[:500]}

# --- Resolve handle ---
print(f"→ Resolving @{HANDLE} → user_id…", flush=True)
ur = xurl(f"/2/users/by/username/{HANDLE}?user.fields=created_at,description,public_metrics,verified,protected")
if "_error" in ur or "data" not in ur:
    print(f"✗ Failed to resolve user: {ur}", file=sys.stderr); sys.exit(2)
user = ur["data"]
USER_ID = user["id"]
print(f"  → id={USER_ID} name={user.get('name')!r} followers={user.get('public_metrics',{}).get('followers_count')}", flush=True)

# --- Paginate timeline ---
TWEET_FIELDS = "author_id,created_at,public_metrics,attachments,conversation_id,entities,lang,referenced_tweets,in_reply_to_user_id"
EXPANSIONS   = "attachments.media_keys,referenced_tweets.id,in_reply_to_user_id"
MEDIA_FIELDS = "type,url,preview_image_url,width,height,alt_text,duration_ms,variants"
USER_FIELDS  = "username,name,verified"

base = (f"/2/users/{USER_ID}/tweets?max_results=100"
        f"&tweet.fields={TWEET_FIELDS}"
        f"&expansions={EXPANSIONS}"
        f"&media.fields={MEDIA_FIELDS}"
        f"&user.fields={USER_FIELDS}")

all_tweets = []
media_by_key = {}
users_by_id = {}
ref_tweets_by_id = {}
page = 0
next_token = None
anomalies = []
target = min(MAX_TWEETS, HARD_CAP)

while True:
    path = base + (f"&pagination_token={next_token}" if next_token else "")
    page += 1
    resp = xurl(path)
    if "_error" in resp:
        anomalies.append({"page": page, "error": resp})
        print(f"  ✗ page {page} error: {resp.get('_error')}; stopping", file=sys.stderr)
        break
    if "errors" in resp and "data" not in resp:
        anomalies.append({"page": page, "errors": resp.get("errors")})
        print(f"  ✗ page {page} api-errors: {resp.get('errors')}; stopping", file=sys.stderr)
        break
    data = resp.get("data") or []
    includes = resp.get("includes") or {}
    for m in includes.get("media", []) or []:
        media_by_key[m["media_key"]] = m
    for u in includes.get("users", []) or []:
        users_by_id[u["id"]] = u
    for rt in includes.get("tweets", []) or []:
        ref_tweets_by_id[rt["id"]] = rt
    all_tweets.extend(data)
    meta = resp.get("meta") or {}
    next_token = meta.get("next_token")
    print(f"  page {page}: +{len(data)} (total {len(all_tweets)}, next={next_token or 'none'})", flush=True)
    if DRY_RUN:
        print("  (dry-run) stopping after first page", flush=True); break
    if not next_token:
        break
    if len(all_tweets) >= target:
        print(f"  → reached target ({target}); stopping", flush=True); break
    time.sleep(0.5)

# --- Enrich with _hasVideo / _mediaTypes ---
VIDEO_TYPES = {"video", "animated_gif"}
for t in all_tweets:
    keys = (t.get("attachments") or {}).get("media_keys") or []
    types = [media_by_key.get(k, {}).get("type") for k in keys]
    types = [x for x in types if x]
    t["_mediaTypes"] = types
    t["_hasVideo"] = any(x in VIDEO_TYPES for x in types)

video_tweets = [t for t in all_tweets if t["_hasVideo"]]

# --- Output (skip writes on dry-run) ---
if DRY_RUN:
    print(f"\n[dry-run] would write {len(all_tweets)} tweets ({len(video_tweets)} with video) to {OUT_DIR}")
    sys.exit(0)

tweets_payload = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "handle": HANDLE,
    "userId": USER_ID,
    "user": user,
    "count": len(all_tweets),
    "pageCount": page,
    "videoCount": len(video_tweets),
    "tweets": all_tweets,
    "includes": {
        "media": list(media_by_key.values()),
        "users": list(users_by_id.values()),
        "tweets": list(ref_tweets_by_id.values()),
    },
}
with open(os.path.join(OUT_DIR, "tweets.json"), "w") as f:
    json.dump(tweets_payload, f, ensure_ascii=False, indent=2)

videos_payload = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "handle": HANDLE,
    "userId": USER_ID,
    "videoCount": len(video_tweets),
    "tweets": video_tweets,
    "mediaKeys": {k: media_by_key[k] for t in video_tweets for k in (t.get("attachments") or {}).get("media_keys") or [] if k in media_by_key},
}
with open(os.path.join(OUT_DIR, "videos.json"), "w") as f:
    json.dump(videos_payload, f, ensure_ascii=False, indent=2)

metadata = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "handle": HANDLE,
    "userId": USER_ID,
    "userName": user.get("name"),
    "userVerified": user.get("verified"),
    "userProtected": user.get("protected"),
    "userFollowers": (user.get("public_metrics") or {}).get("followers_count"),
    "tweetCount": len(all_tweets),
    "pageCount": page,
    "videoCount": len(video_tweets),
    "hitHardCap": len(all_tweets) >= HARD_CAP,
    "estimatedCostUSD": round(0.005 * len(all_tweets), 3),
    "anomalies": anomalies,
    "apiLimitations": {
        "ceiling": "X API v2 caps /2/users/:id/tweets at ~3,200 most-recent tweets per user",
        "scope": "includes replies; retweets surface as referenced_tweets entries",
        "videoFlag": "_hasVideo true if any attached media.type ∈ {video, animated_gif}",
    },
}
with open(os.path.join(OUT_DIR, "metadata.json"), "w") as f:
    json.dump(metadata, f, ensure_ascii=False, indent=2)

print(f"\n✓ wrote {len(all_tweets)} tweets ({len(video_tweets)} with video) over {page} page(s)")
print(f"  → {OUT_DIR}/tweets.json")
print(f"  → {OUT_DIR}/videos.json")
print(f"  → {OUT_DIR}/metadata.json")
print(f"  est cost: ${0.005 * len(all_tweets):.3f}")
PYEOF

echo "✅ Done in $(($(date -u +%s) - START_TS))s"
