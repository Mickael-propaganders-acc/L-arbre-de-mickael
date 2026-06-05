#!/bin/bash
# archive-tweet.sh — archive a single X/Twitter post (and optionally its replies)
#                    into ehoy-data/raw/x/saved-tweets/
#
# Usage:
#   archive-tweet.sh <tweet-url-or-id> [--with-replies]
#
# Examples:
#   archive-tweet.sh https://x.com/menhguin/status/2057969805496668188
#   archive-tweet.sh 2057969805496668188 --with-replies
#
# Behavior:
#   - Requires xurl (https://github.com/xdevplatform/xurl) on PATH, authenticated.
#     If running on a machine without xurl, SSH-hops to Behemoth (the X-API workhorse).
#   - Writes <id>.json (normalized schema, matches existing saved-tweets format).
#   - Also writes <id>.raw.json (full xurl response, in case schema gaps matter later).
#   - With --with-replies: also writes <id>-replies.json from /2/tweets/search/recent
#     (covers last 7 days only — older threads fall back to single-post archive).
#   - Skips re-archive if <id>.json already exists (cheap idempotency for the daily-review
#     hook). Pass --force to re-fetch.
#
# Cost model (Pay-Per-Use v2 tier):
#   single post  ~$0.005
#   replies (per reply returned) ~$0.005, so 130-reply thread ~$0.65
#   24h UTC dedup window: refetching the same id same UTC day is free
#
# [CUSTOM] Created 2026-05-24 — see architecture/x-api.md for the broader xurl setup.

set -euo pipefail

# ---------- Config ----------
EHOY_DATA_ROOT="${EHOY_DATA_ROOT:-$HOME/local/ehoy-data}"
SAVED_TWEETS_DIR="$EHOY_DATA_ROOT/raw/x/saved-tweets"
BEHEMOTH_HOST="${X_API_HOST:-Minh-Macbook-Pro-Behemoth}"

# ---------- Args ----------
if [ $# -lt 1 ]; then
  echo "Usage: $0 <tweet-url-or-id> [--with-replies] [--force]" >&2
  exit 64
fi

INPUT="$1"
WITH_REPLIES=0
FORCE=0
shift
while [ $# -gt 0 ]; do
  case "$1" in
    --with-replies) WITH_REPLIES=1; shift ;;
    --force)        FORCE=1; shift ;;
    *) echo "Unknown flag: $1" >&2; exit 64 ;;
  esac
done

# Extract tweet ID from URL or accept raw ID
if [[ "$INPUT" =~ status/([0-9]+) ]]; then
  TWEET_ID="${BASH_REMATCH[1]}"
elif [[ "$INPUT" =~ ^[0-9]+$ ]]; then
  TWEET_ID="$INPUT"
else
  echo "❌ Could not parse tweet id from: $INPUT" >&2
  exit 64
fi

mkdir -p "$SAVED_TWEETS_DIR"
RAW_PATH="$SAVED_TWEETS_DIR/${TWEET_ID}.raw.json"
NORM_PATH="$SAVED_TWEETS_DIR/${TWEET_ID}.json"
REPLIES_PATH="$SAVED_TWEETS_DIR/${TWEET_ID}-replies.json"

# Idempotency: skip if already archived (unless --force)
if [ -f "$NORM_PATH" ] && [ $FORCE -eq 0 ]; then
  if [ $WITH_REPLIES -eq 1 ] && [ ! -f "$REPLIES_PATH" ]; then
    : # need to fetch replies, fall through
  else
    echo "✓ Already archived: $NORM_PATH (use --force to re-fetch)"
    exit 0
  fi
fi

# ---------- xurl dispatch (local or via Behemoth) ----------
# Resolution order:
#   1. X_API_VIA=behemoth or X_API_VIA=ssh   → force SSH to $BEHEMOTH_HOST
#   2. X_API_VIA=local                       → force local xurl
#   3. (default) if local xurl is on PATH AND has auth → use local
#                else SSH to $BEHEMOTH_HOST.
# We check auth once via `xurl auth status` because xurl is the X-API workhorse
# and we want a single canonical "is this machine the workhorse?" answer.

xurl_via=""
case "${X_API_VIA:-}" in
  behemoth|ssh) xurl_via="ssh" ;;
  local)        xurl_via="local" ;;
  *)
    if command -v xurl >/dev/null 2>&1 && xurl auth status 2>/dev/null | grep -qE 'oauth2: [a-zA-Z0-9_-]'; then
      xurl_via="local"
    else
      xurl_via="ssh"
    fi
    ;;
esac

xurl_run() {
  if [ "$xurl_via" = "local" ]; then
    xurl "$@"
  else
    # SSH-quote args so they survive remote shell expansion
    ssh "$BEHEMOTH_HOST" "xurl $(printf '%q ' "$@")"
  fi
}

TWEET_FIELDS="author_id,created_at,public_metrics,conversation_id,in_reply_to_user_id,referenced_tweets,attachments,entities,lang"
USER_FIELDS="username,name,verified,profile_image_url"
MEDIA_FIELDS="type,url,preview_image_url,duration_ms,height,width,alt_text,variants"
EXPANSIONS="author_id,attachments.media_keys,referenced_tweets.id,referenced_tweets.id.author_id"

# ---------- Fetch root tweet ----------
echo "→ Fetching tweet $TWEET_ID …"
RAW_JSON="$(xurl_run "/2/tweets/${TWEET_ID}?tweet.fields=${TWEET_FIELDS}&expansions=${EXPANSIONS}&user.fields=${USER_FIELDS}&media.fields=${MEDIA_FIELDS}")"

# Error check
if echo "$RAW_JSON" | grep -q '"errors"' && ! echo "$RAW_JSON" | grep -q '"data"'; then
  echo "❌ X API returned error:" >&2
  echo "$RAW_JSON" | head -20 >&2
  exit 1
fi

echo "$RAW_JSON" > "$RAW_PATH"

# Normalize to existing saved-tweets schema (matches 2038894956459290963.json layout)
python3 - "$TWEET_ID" "$RAW_PATH" "$NORM_PATH" << 'PYEOF'
import json, sys
tweet_id, raw_path, norm_path = sys.argv[1], sys.argv[2], sys.argv[3]
with open(raw_path) as f:
    raw = json.load(f)
d = raw.get("data", {})
includes = raw.get("includes", {})
users = {u["id"]: u for u in includes.get("users", [])}
media_by_key = {m["media_key"]: m for m in includes.get("media", [])}

author = users.get(d.get("author_id"), {})
metrics = d.get("public_metrics", {})

media_list = []
for mk in (d.get("attachments", {}) or {}).get("media_keys", []):
    m = media_by_key.get(mk)
    if not m: continue
    media_list.append({
        "type": m.get("type"),
        "url": m.get("url") or m.get("preview_image_url"),
        "width": m.get("width"),
        "height": m.get("height"),
        "previewUrl": m.get("preview_image_url"),
        "altText": m.get("alt_text"),
    })

norm = {
    "id": d.get("id"),
    "text": d.get("text"),
    "createdAt": d.get("created_at"),
    "lang": d.get("lang"),
    "replyCount": metrics.get("reply_count"),
    "retweetCount": metrics.get("retweet_count"),
    "likeCount": metrics.get("like_count"),
    "quoteCount": metrics.get("quote_count"),
    "bookmarkCount": metrics.get("bookmark_count"),
    "impressionCount": metrics.get("impression_count"),
    "conversationId": d.get("conversation_id"),
    "inReplyToUserId": d.get("in_reply_to_user_id"),
    "referencedTweets": d.get("referenced_tweets", []),
    "author": {
        "username": author.get("username"),
        "name": author.get("name"),
        "verified": author.get("verified"),
    },
    "authorId": d.get("author_id"),
    "media": media_list,
    "_archivedAt": __import__("datetime").datetime.utcnow().isoformat() + "Z",
    "_source": "xurl",
}
with open(norm_path, "w") as f:
    json.dump(norm, f, indent=2, ensure_ascii=False)
print(f"✓ Saved {norm_path}")
print(f"  @{norm['author']['username']}: {(norm['text'] or '')[:100]}")
print(f"  metrics: {metrics}")
PYEOF

# ---------- Optionally fetch replies ----------
if [ $WITH_REPLIES -eq 1 ]; then
  # Use conversation_id from the root tweet (falls back to tweet_id if it IS the root)
  CONV_ID="$(python3 -c "import json; d=json.load(open('$NORM_PATH')); print(d.get('conversationId') or d.get('id'))")"
  echo "→ Fetching replies for conversation_id=$CONV_ID (last 7 days)…"

  REPLIES_QUERY="conversation_id%3A${CONV_ID}"
  ALL_REPLIES='{"data":[],"includes":{"users":[]},"meta":{"total_fetched":0}}'
  NEXT_TOKEN=""
  PAGE=0
  MAX_PAGES=10  # safety cap: 10 pages × 100 = 1000 replies max per archive call

  while [ $PAGE -lt $MAX_PAGES ]; do
    PAGE=$((PAGE + 1))
    PAGE_URL="/2/tweets/search/recent?query=${REPLIES_QUERY}&max_results=100&tweet.fields=${TWEET_FIELDS}&expansions=author_id&user.fields=${USER_FIELDS}"
    if [ -n "$NEXT_TOKEN" ]; then
      PAGE_URL="${PAGE_URL}&next_token=${NEXT_TOKEN}"
    fi
    PAGE_JSON="$(xurl_run "$PAGE_URL")"

    if echo "$PAGE_JSON" | grep -q '"errors"' && ! echo "$PAGE_JSON" | grep -q '"data"'; then
      echo "❌ search/recent error on page $PAGE:" >&2
      echo "$PAGE_JSON" | head -20 >&2
      break
    fi

    # Merge into accumulator
    ALL_REPLIES="$(python3 - "$ALL_REPLIES" "$PAGE_JSON" << 'PYEOF'
import json, sys
acc = json.loads(sys.argv[1])
new = json.loads(sys.argv[2])
acc["data"].extend(new.get("data", []) or [])
acc["includes"]["users"].extend((new.get("includes") or {}).get("users", []) or [])
acc["meta"]["total_fetched"] = len(acc["data"])
print(json.dumps(acc))
PYEOF
)"

    NEXT_TOKEN="$(echo "$PAGE_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('meta',{}).get('next_token',''))" 2>/dev/null || echo '')"
    COUNT_THIS_PAGE="$(echo "$PAGE_JSON" | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d.get('data',[])))" 2>/dev/null || echo 0)"
    echo "  page $PAGE: +$COUNT_THIS_PAGE replies (next_token=${NEXT_TOKEN:-(none)})"
    [ -z "$NEXT_TOKEN" ] && break
  done

  # Dedup includes.users by id
  echo "$ALL_REPLIES" | python3 -c "
import json, sys
d = json.load(sys.stdin)
seen = {}
for u in d['includes']['users']:
    seen[u.get('id')] = u
d['includes']['users'] = list(seen.values())
d['_archivedAt'] = __import__('datetime').datetime.utcnow().isoformat() + 'Z'
d['_source'] = 'xurl'
d['_conversationId'] = '$CONV_ID'
json.dump(d, sys.stdout, indent=2, ensure_ascii=False)
" > "$REPLIES_PATH"

  REPLY_TOTAL="$(python3 -c "import json; d=json.load(open('$REPLIES_PATH')); print(len(d.get('data',[])))")"
  echo "✓ Saved $REPLIES_PATH ($REPLY_TOTAL replies total)"
fi

# ---------- Download media (if any) ----------
MEDIA_URLS="$(python3 -c "import json; d=json.load(open('$NORM_PATH')); [print(m['url']) for m in (d.get('media') or []) if m.get('url')]" 2>/dev/null || true)"
if [ -n "$MEDIA_URLS" ]; then
  IDX=0
  while IFS= read -r URL; do
    [ -z "$URL" ] && continue
    IDX=$((IDX + 1))
    EXT="$(basename "$URL" | sed -E 's/.*\.([a-zA-Z0-9]+)(\?.*)?$/\1/' | cut -c1-4)"
    [ -z "$EXT" ] && EXT="bin"
    MEDIA_OUT="$SAVED_TWEETS_DIR/${TWEET_ID}-media-${IDX}.${EXT}"
    if [ ! -f "$MEDIA_OUT" ]; then
      echo "→ Downloading media $IDX → $MEDIA_OUT"
      curl -sfL "$URL" -o "$MEDIA_OUT" || echo "  (media download failed, skipping)" >&2
    fi
  done <<< "$MEDIA_URLS"
fi

echo "✅ Done: $NORM_PATH"
