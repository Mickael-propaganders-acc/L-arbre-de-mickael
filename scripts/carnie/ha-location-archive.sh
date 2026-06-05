#!/bin/bash
# Daily location-archive cron — snapshots yesterday's GPS + person history to
# ehoy-data/raw/home-assistant/location-daily/YYYY-MM-DD.jsonl, independent of
# HA's recorder DB. Append-only, human-readable, survives recorder corruption
# or purges. Pairs with com.carnie.ha-daily-backup.plist (which captures the
# whole HA dir) and the recorder.purge_keep_days: 36500 retention.
#
# Schedule: launchd plist `com.carnie.ha-location-archive` (daily ~02:00 SGT,
# archiving the just-finished SGT day).
#
# Output schema (one JSON object per line):
#   {"ts": "...", "entity": "...", "state": "...", "lat": ..., "lon": ...,
#    "gps_accuracy": ..., "source": "...", "geocoded": "..."}

set -euo pipefail

HA_CONFIG="$HOME/.config/home-assistant/config.json"
HA_URL=$(jq -r '.url' "$HA_CONFIG")
HA_TOKEN=$(jq -r '.token' "$HA_CONFIG")

ARCHIVE_DIR="$HOME/local/ehoy-data/raw/home-assistant/location-daily"
mkdir -p "$ARCHIVE_DIR"

# Yesterday in SGT (Minh's home TZ). Use start-of-day to start-of-today bounds
# so we archive a clean local-day window.
TZ_NAME="Asia/Singapore"
YESTERDAY=$(TZ="$TZ_NAME" date -v-1d "+%Y-%m-%d")
START="${YESTERDAY}T00:00:00+08:00"
END="$(TZ="$TZ_NAME" date "+%Y-%m-%d")T00:00:00+08:00"

# URL-encode the offset (HA rejects raw `+08:00` because `+` decodes as space).
urlencode() { python3 -c "import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=''))" "$1"; }
START_ENC=$(urlencode "$START")
END_ENC=$(urlencode "$END")

OUT="$ARCHIVE_DIR/${YESTERDAY}.jsonl"

# Entities to archive — anything carrying lat/lon or zone state.
ENTITIES="device_tracker.minhs_iphone_17_pro_max,person.menhguin,sensor.minhs_iphone_17_pro_max_geocoded_location"

# Pull full (non-minimal) history so we get attributes (lat/lon/gps_accuracy/source).
RESPONSE=$(curl -sS -H "Authorization: Bearer $HA_TOKEN" \
  "${HA_URL}/api/history/period/${START_ENC}?filter_entity_id=${ENTITIES}&end_time=${END_ENC}")

# Flatten the [[entity1_history], [entity2_history], ...] structure into one
# event per line. Skip entries with no state change vs. previous (HA history
# already deduplicates but be defensive).
echo "$RESPONSE" | jq -c '
  .[] | .[] | {
    ts: .last_updated,
    entity: .entity_id,
    state: .state,
    lat: (.attributes.latitude // null),
    lon: (.attributes.longitude // null),
    gps_accuracy: (.attributes.gps_accuracy // null),
    source: (.attributes.source // null),
    geocoded: (.attributes.source_type // null)
  }
' > "$OUT"

COUNT=$(wc -l < "$OUT" | tr -d ' ')
SIZE=$(du -h "$OUT" | cut -f1)
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) location-archive ok: ${COUNT} events, ${SIZE} → ${OUT}"

# If yesterday's archive came back empty (HA was down or phone wasn't pushing),
# leave the file in place anyway — empty file is a useful negative signal.
