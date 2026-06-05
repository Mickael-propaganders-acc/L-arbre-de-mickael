#!/bin/bash
# Daily Usage Export — knowledgeC.db + Chrome History
# Runs at midnight via launchd. Exports yesterday's data.
# Output: ~/local/ehoy-data/raw/{app-usage,screen-state,google-chrome}/daily/
#
# Data sources:
#   1. knowledgeC.db /app/usage     → app focus timeline (via knowledgec-export binary)
#   2. knowledgeC.db /display/isBacklit → screen on/off events (via knowledgec-export binary)
#   3. Chrome History SQLite        → URL-level browsing detail
#
# Replaces: active-window-tracker.sh (polling) + chrome-history-export.sh (standalone)
# Created: 2026-03-14 for #403
# Fixed: 2026-03-29 — knowledgeC queries via FDA-granted Swift binary instead of raw sqlite3
# launchd: com.ehoy.daily-usage-export (midnight daily)

set -uo pipefail

# Use yesterday's date by default, or accept DATE=YYYY-MM-DD override
DATE=${DATE:-$(date -v-1d +%Y-%m-%d)}

EHOY_DATA="$HOME/local/ehoy-data/raw"
CHROME_DB="$HOME/Library/Application Support/Google/Chrome/Default/History"
KC_EXPORT="$HOME/local/ehoy/scripts/knowledgec-export"

ERRORS=0

log() { echo "[$(date '+%H:%M:%S')] $1"; }

log "Daily usage export for $DATE"

# ============================================================
# 1 & 2. App usage + Screen state from knowledgeC.db (via Swift binary)
# ============================================================
APP_DIR="$EHOY_DATA/app-usage/daily"
SCREEN_DIR="$EHOY_DATA/screen-state/daily"
mkdir -p "$APP_DIR" "$SCREEN_DIR"

log "Exporting knowledgeC data (app-usage + screen-state)..."
if [ -x "$KC_EXPORT" ]; then
  if "$KC_EXPORT" "$DATE" "$APP_DIR" "$SCREEN_DIR" 2>&1; then
    log "  knowledgeC export succeeded"
  else
    log "  ✗ knowledgeC export failed (grant Full Disk Access to $KC_EXPORT)"
    ERRORS=$((ERRORS + 1))
  fi
else
  log "  ✗ knowledgec-export binary not found at $KC_EXPORT"
  ERRORS=$((ERRORS + 1))
fi

# ============================================================
# 3. Chrome browsing history
# ============================================================
CHROME_DIR="$EHOY_DATA/google-chrome/daily"
mkdir -p "$CHROME_DIR"

if [ -f "$CHROME_DB" ]; then
  TMP_DB="/tmp/chrome-history-$DATE.sqlite"
  log "Exporting Chrome history..."
  
  if cp "$CHROME_DB" "$TMP_DB" 2>&1; then
    sqlite3 "$TMP_DB" <<SQL > "$CHROME_DIR/$DATE-visits.csv"
.headers on
.mode csv
SELECT 
  datetime(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') as visit_time,
  u.title,
  u.url,
  v.visit_duration/1000000 as duration_seconds,
  CASE v.transition & 0xFF
    WHEN 0 THEN 'link'
    WHEN 1 THEN 'typed'
    WHEN 2 THEN 'auto_bookmark'
    WHEN 3 THEN 'auto_subframe'
    WHEN 4 THEN 'manual_subframe'
    WHEN 5 THEN 'generated'
    WHEN 6 THEN 'auto_toplevel'
    WHEN 7 THEN 'form_submit'
    WHEN 8 THEN 'reload'
    WHEN 9 THEN 'keyword'
    WHEN 10 THEN 'keyword_generated'
    ELSE 'other'
  END as transition_type
FROM visits v
JOIN urls u ON v.url = u.id
WHERE date(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') = '$DATE'
ORDER BY v.visit_time DESC;
SQL
    
    rm -f "$TMP_DB"
    
    CHROME_COUNT=$(wc -l < "$CHROME_DIR/$DATE-visits.csv" | tr -d ' ')
    CHROME_COUNT=$((CHROME_COUNT - 1))
    log "  → $CHROME_COUNT visits → $CHROME_DIR/$DATE-visits.csv"
  else
    log "  ✗ Failed to copy Chrome DB"
    ERRORS=$((ERRORS + 1))
  fi
else
  log "  Chrome History DB not found, skipping"
fi

# ============================================================
# 4. Snapshot raw knowledgeC.db (local, gitignored — monthly archive job
#    bundles + LFS-commits to ehoy-data once per month). Purpose: durable
#    retention beyond Apple's ~30 day rolling window so future questions
#    that touch streams we don't currently extract (e.g. /app/mediaUsage,
#    /bluetooth/isConnected) can still be answered.
# ============================================================
SNAP_DIR="$HOME/local/ehoy-data/raw/knowledgeC-snapshots/daily"
SNAP_KCDB="$HOME/Library/Application Support/Knowledge/knowledgeC.db"
mkdir -p "$SNAP_DIR"

if [ -f "$SNAP_KCDB" ]; then
  log "Snapshotting knowledgeC.db (via FDA-granted Swift binary)..."
  TMP_SNAP="/tmp/knowledgeC-snap-$DATE.db"
  # Bash sqlite3 has no FDA; must go through the Swift binary which does.
  # The binary uses sqlite3_backup_init/step which is WAL-safe and works
  # while assistantd has the source DB open.
  if "$KC_EXPORT" --snapshot "$TMP_SNAP" 2>&1; then
    if xz -9 -f "$TMP_SNAP" 2>&1; then
      mv "$TMP_SNAP.xz" "$SNAP_DIR/$DATE.db.xz"
      SNAP_SIZE=$(du -h "$SNAP_DIR/$DATE.db.xz" | awk '{print $1}')
      log "  → $SNAP_DIR/$DATE.db.xz ($SNAP_SIZE)"
    else
      log "  ✗ xz compression failed"
      rm -f "$TMP_SNAP"
      ERRORS=$((ERRORS + 1))
    fi
  else
    log "  ✗ knowledgec-export --snapshot failed (FDA?)"
    rm -f "$TMP_SNAP"
    ERRORS=$((ERRORS + 1))
  fi
else
  log "  knowledgeC.db not found, skipping snapshot"
fi

log "Done. Exported data for $DATE ($ERRORS errors)"

# ============================================================
# 5. Auto-push to GitHub
# ============================================================
log "Pushing to GitHub..."
cd "$HOME/local/ehoy-data"
git add -A
if git diff --cached --quiet; then
  log "  → No changes to push"
else
  git commit -m "auto-sync: daily usage export $DATE"
  git push origin main 2>&1 || log "  → Push failed (will retry next run)"
  log "  → Pushed to GitHub"
fi

log "All done."
