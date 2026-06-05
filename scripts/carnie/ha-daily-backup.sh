#!/bin/bash
# Daily Home Assistant backup → ehoy-data/raw/home-assistant/
# Snapshots configuration.yaml, .storage/ (config entries, registry, history),
# and a recent slice of the DB. Excludes hot logs and __pycache__.
#
# Schedule: launchd plist `com.carnie.ha-daily-backup` (daily ~04:00 SGT).
# Output: ehoy-data/raw/home-assistant/YYYY-MM-DD_HH.MM.SS+ZZZZ.config-snapshot.tar.gz

set -euo pipefail

HA_DIR="/Users/minh/.homeassistant"
BACKUP_DIR="/Users/minh/local/ehoy-data/raw/home-assistant"
TIMESTAMP=$(date "+%Y-%m-%d_%H.%M.%S%z")
ARCHIVE="$BACKUP_DIR/${TIMESTAMP}.config-snapshot.tar.gz"

mkdir -p "$BACKUP_DIR"

# Bundle everything that matters for restore; skip logs (huge, transient) and venv junk.
tar -czf "$ARCHIVE" \
    --exclude="*.log" \
    --exclude="*.log.*" \
    --exclude="*.log.fault" \
    --exclude="__pycache__" \
    --exclude=".cache" \
    --exclude="deps" \
    -C "$(dirname "$HA_DIR")" \
    "$(basename "$HA_DIR")"

# Retain ~90 days of daily snapshots locally; archive keeps everything in git LFS / cloud.
find "$BACKUP_DIR" -maxdepth 1 -name "*.config-snapshot.tar.gz" -mtime +90 -delete

echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) backup ok: $(du -h "$ARCHIVE" | cut -f1) → $ARCHIVE"
