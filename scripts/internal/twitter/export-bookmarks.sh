#!/bin/bash
# export-bookmarks.sh — export all API-reachable X bookmarks + folder structure
#                      to ehoy-data/raw/x/bookmarks/YYYY-MM-DD/
#
# Usage: export-bookmarks.sh [--url-only]
#
# Output:
#   ehoy-data/raw/x/bookmarks/YYYY-MM-DD/folders.json    # 20 folders, name+id
#   ehoy-data/raw/x/bookmarks/YYYY-MM-DD/bookmarks.json  # full tweet objects + _folders[]
#   ehoy-data/raw/x/bookmarks/YYYY-MM-DD/metadata.json   # export run info, counts, costs
#
# Limitations (X API v2):
#   - Folder endpoint (/2/users/{id}/bookmarks/folders/{folder_id}) accepts ONLY
#     {id, folder_id} params — no pagination params accepted, hard-capped at ~20
#     most-recent tweets per folder server-side. Documented behavior; not our cap.
#   - Root /bookmarks endpoint supports max_results=100 + pagination_token but X
#     caps total returnable to recent history (~98 in practice today).
#   - Net: ~403 unique tweets reachable via API. Historical bulk (30-40k from
#     years of bookmarking) requires GraphQL/cookie auth, which we explicitly
#     don't do autonomously. See task #699 for bird-based historical migration.
#
# Cost (Pay-Per-Use v2):
#   ~$0.005 per unique tweet body, $0 for folder membership listings.
#   ~$2 one-shot for current run.
#
# [CUSTOM] Created 2026-05-24 — see architecture/x-api.md for the broader xurl setup.

set -euo pipefail

EHOY_DATA_ROOT="${EHOY_DATA_ROOT:-$HOME/local/ehoy-data}"
BEHEMOTH_HOST="${X_API_HOST:-Minh-Macbook-Pro-Behemoth}"
URL_ONLY=0

while [ $# -gt 0 ]; do
  case "$1" in
    --url-only) URL_ONLY=1; shift ;;
    *) echo "Unknown flag: $1" >&2; exit 64 ;;
  esac
done

TODAY=$(date +%Y-%m-%d)
OUT_DIR="$EHOY_DATA_ROOT/raw/x/bookmarks/$TODAY"
mkdir -p "$OUT_DIR"

# ---------- xurl dispatch (same pattern as archive-tweet.sh) ----------
xurl_via=""
if command -v xurl >/dev/null 2>&1 && xurl auth status 2>/dev/null | grep -qE 'oauth2: [a-zA-Z0-9_-]'; then
  xurl_via="local"
else
  xurl_via="ssh"
fi
echo "→ xurl dispatch: $xurl_via"

xurl_run() {
  if [ "$xurl_via" = "local" ]; then
    xurl "$@"
  else
    ssh "$BEHEMOTH_HOST" "xurl $(printf '%q ' "$@")"
  fi
}

# Get authenticated user id
USER_ID="$(xurl_run /2/users/me | python3 -c "import json,sys; print(json.load(sys.stdin)['data']['id'])")"
echo "→ Authenticated as user_id=$USER_ID"

START_TS=$(date -u +%s)

# ---------- Step 1: List all folders ----------
echo "→ Fetching folder list…"
FOLDERS_JSON="$(xurl_run "/2/users/$USER_ID/bookmarks/folders?max_results=100")"
echo "$FOLDERS_JSON" > "$OUT_DIR/folders.json"
FOLDER_COUNT=$(echo "$FOLDERS_JSON" | python3 -c "import json,sys; print(len(json.load(sys.stdin).get('data',[])))")
echo "  → $FOLDER_COUNT folders"

# ---------- Step 2: For each folder, fetch tweet IDs (free, no body) ----------
# Output: temp mapping file {folder_name: [tweet_ids]}
echo "→ Fetching tweet IDs per folder…"
FOLDER_MAP_FILE=$(mktemp)
python3 << PYEOF > "$FOLDER_MAP_FILE"
import json, subprocess, time, sys
folders = json.loads('''$FOLDERS_JSON''').get("data", [])
result = {}
for f in folders:
    fid, name = f["id"], f["name"]
    # Folder endpoint takes no params, returns up to ~20
    via = "$xurl_via"
    if via == "local":
        cmd = ["xurl", f"/2/users/$USER_ID/bookmarks/folders/{fid}"]
    else:
        cmd = ["ssh", "$BEHEMOTH_HOST", f"xurl /2/users/$USER_ID/bookmarks/folders/{fid}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    try:
        d = json.loads(r.stdout)
        ids = [t["id"] for t in d.get("data", [])]
    except Exception:
        ids = []
    result[name] = {"id": fid, "tweet_ids": ids, "count": len(ids)}
    print(f"  {name:25s} {len(ids):4d}", file=sys.stderr)
    time.sleep(0.4)
print(json.dumps(result))
PYEOF

# ---------- Step 3: Fetch root /bookmarks (the only paginated path) ----------
echo "→ Fetching root /bookmarks (paginated)…"
ROOT_BOOKMARKS_FILE=$(mktemp)
python3 << PYEOF > "$ROOT_BOOKMARKS_FILE"
import json, subprocess, time, sys
all_data = []
all_includes_users = {}
all_includes_media = {}
all_includes_tweets = {}
pt = None
page = 0
while page < 50:
    path = f"/2/users/$USER_ID/bookmarks?max_results=100&tweet.fields=author_id,created_at,public_metrics,attachments,conversation_id,entities,lang,referenced_tweets&expansions=author_id,attachments.media_keys,referenced_tweets.id&user.fields=username,name,verified&media.fields=type,url,preview_image_url,width,height,alt_text"
    if pt: path += f"&pagination_token={pt}"
    via = "$xurl_via"
    if via == "local":
        cmd = ["xurl", path]
    else:
        cmd = ["ssh", "$BEHEMOTH_HOST", f"xurl {path}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    try:
        d = json.loads(r.stdout)
    except Exception as e:
        print(f"  page {page+1}: parse error {e}", file=sys.stderr); break
    page_data = d.get("data", [])
    all_data.extend(page_data)
    inc = d.get("includes", {}) or {}
    for u in inc.get("users", []) or []:
        all_includes_users[u["id"]] = u
    for m in inc.get("media", []) or []:
        all_includes_media[m["media_key"]] = m
    for rt in inc.get("tweets", []) or []:
        all_includes_tweets[rt["id"]] = rt
    pt = d.get("meta", {}).get("next_token")
    page += 1
    print(f"  page {page}: +{len(page_data)} (next={pt or 'none'})", file=sys.stderr)
    if not pt: break
    time.sleep(0.5)
out = {
    "data": all_data,
    "includes": {
        "users": list(all_includes_users.values()),
        "media": list(all_includes_media.values()),
        "tweets": list(all_includes_tweets.values()),
    },
    "meta": {"total_pages": page, "total_data": len(all_data)},
}
print(json.dumps(out))
PYEOF

# ---------- Step 4: For folder-only bookmark IDs (not in root response), batch-fetch ----------
echo "→ Identifying folder-only tweet IDs (not surfaced in root /bookmarks)…"
FOLDER_ONLY_FILE=$(mktemp)
python3 << PYEOF > "$FOLDER_ONLY_FILE"
import json
fm = json.load(open("$FOLDER_MAP_FILE"))
root = json.load(open("$ROOT_BOOKMARKS_FILE"))
root_ids = {t["id"] for t in root["data"]}
folder_ids = set()
for name, info in fm.items():
    folder_ids.update(info["tweet_ids"])
folder_only = folder_ids - root_ids
print(json.dumps(sorted(folder_only)))
PYEOF
FOLDER_ONLY_COUNT=$(python3 -c "import json; print(len(json.load(open('$FOLDER_ONLY_FILE'))))")
echo "  → $FOLDER_ONLY_COUNT tweets in folders but not in root (need batch-fetch)"

# ---------- Step 5: Batch-fetch folder-only tweet bodies (unless --url-only) ----------
FOLDER_ONLY_TWEETS_FILE=$(mktemp)
echo '{"data":[],"includes":{"users":[],"media":[],"tweets":[]}}' > "$FOLDER_ONLY_TWEETS_FILE"
if [ $URL_ONLY -eq 0 ] && [ $FOLDER_ONLY_COUNT -gt 0 ]; then
  echo "→ Batch-fetching $FOLDER_ONLY_COUNT folder-only tweet bodies…"
  python3 << PYEOF > "$FOLDER_ONLY_TWEETS_FILE"
import json, subprocess, time
ids = json.load(open("$FOLDER_ONLY_FILE"))
all_data = []
all_users = {}
all_media = {}
all_tweets = {}
import sys
for i in range(0, len(ids), 100):
    chunk = ids[i:i+100]
    path = f"/2/tweets?ids={','.join(chunk)}&tweet.fields=author_id,created_at,public_metrics,attachments,conversation_id,entities,lang,referenced_tweets&expansions=author_id,attachments.media_keys&user.fields=username,name,verified&media.fields=type,url,preview_image_url,width,height,alt_text"
    via = "$xurl_via"
    if via == "local":
        cmd = ["xurl", path]
    else:
        cmd = ["ssh", "$BEHEMOTH_HOST", f"xurl {path}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    try:
        d = json.loads(r.stdout)
    except Exception as e:
        print(f"  chunk {i}: parse error {e}", file=sys.stderr); continue
    all_data.extend(d.get("data", []) or [])
    inc = d.get("includes", {}) or {}
    for u in inc.get("users", []) or []: all_users[u["id"]] = u
    for m in inc.get("media", []) or []: all_media[m["media_key"]] = m
    for rt in inc.get("tweets", []) or []: all_tweets[rt["id"]] = rt
    print(f"  chunk {i//100+1}: +{len(d.get('data',[]))}", file=sys.stderr)
    time.sleep(0.5)
print(json.dumps({"data": all_data, "includes": {"users": list(all_users.values()), "media": list(all_media.values()), "tweets": list(all_tweets.values())}}))
PYEOF
fi

# ---------- Step 6: Stitch everything together ----------
echo "→ Stitching final output…"
python3 << PYEOF
import json, os
from datetime import datetime, timezone

folder_map = json.load(open("$FOLDER_MAP_FILE"))
root = json.load(open("$ROOT_BOOKMARKS_FILE"))
folder_only_tweets = json.load(open("$FOLDER_ONLY_TWEETS_FILE"))

# Index everything by tweet_id
tweets = {}
users = {}
media = {}
referenced_tweets = {}

# Merge root
for u in (root.get("includes") or {}).get("users", []): users[u["id"]] = u
for m in (root.get("includes") or {}).get("media", []): media[m["media_key"]] = m
for rt in (root.get("includes") or {}).get("tweets", []): referenced_tweets[rt["id"]] = rt
for t in root.get("data", []):
    tweets[t["id"]] = t

# Merge folder-only fetched bodies
for u in (folder_only_tweets.get("includes") or {}).get("users", []): users[u["id"]] = u
for m in (folder_only_tweets.get("includes") or {}).get("media", []): media[m["media_key"]] = m
for rt in (folder_only_tweets.get("includes") or {}).get("tweets", []): referenced_tweets[rt["id"]] = rt
for t in folder_only_tweets.get("data", []):
    tweets[t["id"]] = t

# Build folder-membership map
tweet_to_folders = {}
for name, info in folder_map.items():
    for tid in info["tweet_ids"]:
        tweet_to_folders.setdefault(tid, []).append(name)

# Normalize each tweet to enriched schema
def author_for(authid):
    u = users.get(authid, {})
    return {"id": authid, "username": u.get("username"), "name": u.get("name"), "verified": u.get("verified")}

def media_for(media_keys):
    if not media_keys: return []
    out = []
    for mk in media_keys:
        m = media.get(mk)
        if not m: continue
        out.append({"type": m.get("type"), "url": m.get("url") or m.get("preview_image_url"),
                    "previewUrl": m.get("preview_image_url"), "width": m.get("width"), "height": m.get("height"),
                    "altText": m.get("alt_text")})
    return out

bookmarks_out = []
for tid in sorted(tweets.keys()):
    t = tweets[tid]
    metrics = t.get("public_metrics", {})
    bookmarks_out.append({
        "id": tid,
        "url": f"https://x.com/i/status/{tid}",
        "text": t.get("text"),
        "createdAt": t.get("created_at"),
        "lang": t.get("lang"),
        "author": author_for(t.get("author_id")),
        "metrics": metrics,
        "conversationId": t.get("conversation_id"),
        "media": media_for((t.get("attachments", {}) or {}).get("media_keys", [])),
        "folders": tweet_to_folders.get(tid, []),
        "referencedTweets": t.get("referenced_tweets", []),
    })

out = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "userId": "$USER_ID",
    "totalBookmarks": len(bookmarks_out),
    "totalFolders": len(folder_map),
    "folderlessCount": sum(1 for b in bookmarks_out if not b["folders"]),
    "bookmarks": bookmarks_out,
}
with open("$OUT_DIR/bookmarks.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

# Also drop a compact folders summary
fld_summary = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "folders": [{"name": n, "id": info["id"], "count": info["count"], "tweet_ids": info["tweet_ids"]}
                for n, info in folder_map.items()],
}
with open("$OUT_DIR/folders.json", "w") as f:
    json.dump(fld_summary, f, indent=2, ensure_ascii=False)

# Metadata
meta = {
    "exportedAt": datetime.now(timezone.utc).isoformat(),
    "userId": "$USER_ID",
    "totalUniqueBookmarks": len(bookmarks_out),
    "totalFolders": len(folder_map),
    "rootBookmarkCount": len(root.get("data", [])),
    "folderOnlyCount": $FOLDER_ONLY_COUNT,
    "folderlessBookmarks": sum(1 for b in bookmarks_out if not b["folders"]),
    "urlOnlyMode": bool($URL_ONLY),
    "estimatedCostUSD": 0.0 if $URL_ONLY else round(0.005 * len(bookmarks_out), 3),
    "apiLimitations": {
        "folderEndpoint": "Server-capped ~20 most-recent per folder (no pagination params accepted)",
        "rootEndpoint": "Supports max_results+pagination_token but X caps historical depth",
        "fullHistoryPath": "Requires GraphQL/cookie auth — see task #699 + future bird-supervised pull"
    }
}
with open("$OUT_DIR/metadata.json", "w") as f:
    json.dump(meta, f, indent=2, ensure_ascii=False)

print(f"✓ {len(bookmarks_out)} unique bookmarks → $OUT_DIR/bookmarks.json")
print(f"  folder summary → $OUT_DIR/folders.json")
print(f"  metadata → $OUT_DIR/metadata.json")
print(f"  est cost: \${0.0 if $URL_ONLY else round(0.005 * len(bookmarks_out), 3):.2f}")
PYEOF

# Cleanup temp files
rm -f "$FOLDER_MAP_FILE" "$ROOT_BOOKMARKS_FILE" "$FOLDER_ONLY_FILE" "$FOLDER_ONLY_TWEETS_FILE"

echo "✅ Done in $(($(date -u +%s) - START_TS))s"
echo "   Output: $OUT_DIR"
