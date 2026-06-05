#!/bin/bash
# Hourly Usage Export — Chrome History + App Usage (today, incremental)
# Runs at :55 every hour. Overwrites daily file with current day data so far.
# Output: ~/local/ehoy-data/raw/{google-chrome,app-usage,screen-state}/daily/
#
# Created: 2026-03-31 for headspace model (ehoy-autonomy-and-understanding)
# Updated: 2026-04-03 — write to daily/ instead of hourly/ to avoid git conflicts
# launchd: com.ehoy.hourly-usage-export (:55 every hour)

set -uo pipefail

DATE=$(date +%Y-%m-%d)
HOUR=$(date +%H)

EHOY_DATA="$HOME/local/ehoy-data/raw"
CHROME_DB="$HOME/Library/Application Support/Google/Chrome/Default/History"
KC_EXPORT="$HOME/local/ehoy/scripts/knowledgec-export"

log() { echo "[$(date '+%H:%M:%S')] $1"; }

log "Hourly export: $DATE hour $HOUR"

# ============================================================
# 1. Chrome — export today's visits so far
# ============================================================
CHROME_DIR="$EHOY_DATA/google-chrome/daily"
mkdir -p "$CHROME_DIR"

if [ -f "$CHROME_DB" ]; then
  TMP_DB="/tmp/chrome-history-hourly.sqlite"
  cp "$CHROME_DB" "$TMP_DB" 2>/dev/null

  sqlite3 "$TMP_DB" ".headers on" ".mode csv" \
    "SELECT datetime(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') as visit_time, u.title, u.url, v.visit_duration/1000000 as duration_seconds, CASE v.transition & 0xFF WHEN 0 THEN 'link' WHEN 1 THEN 'typed' WHEN 2 THEN 'auto_bookmark' WHEN 5 THEN 'generated' WHEN 6 THEN 'auto_toplevel' WHEN 7 THEN 'form_submit' WHEN 8 THEN 'reload' ELSE 'other' END as transition_type FROM visits v JOIN urls u ON v.url = u.id WHERE date(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') = '${DATE}' ORDER BY v.visit_time DESC;" \
    > "$CHROME_DIR/$DATE-visits.csv"

  rm -f "$TMP_DB"
  COUNT=$(tail -n +2 "$CHROME_DIR/$DATE-visits.csv" | wc -l | tr -d '[:space:]')
  log "  Chrome: $COUNT visits today -> $CHROME_DIR/$DATE-visits.csv"
else
  log "  Chrome DB not found"
fi

# ============================================================
# 2. App usage — export today via knowledgeC
# ============================================================
APP_DIR="$EHOY_DATA/app-usage/daily"
SCREEN_DIR="$EHOY_DATA/screen-state/daily"
mkdir -p "$APP_DIR" "$SCREEN_DIR"

if [ -x "$KC_EXPORT" ]; then
  "$KC_EXPORT" "$DATE" "$APP_DIR" "$SCREEN_DIR" 2>&1 && \
    log "  knowledgeC: exported" || \
    log "  knowledgeC: failed"
else
  log "  knowledgec-export binary not found"
fi

# ============================================================
# 3. Git push
# ============================================================
cd "$HOME/local/ehoy-data"
if ! git pull --rebase --autostash 2>&1; then
  git rebase --abort 2>&1 || true
  log "  WARN: git pull --rebase --autostash failed — skipping push this run (data safe on disk, will commit next run)"
  log "Done"
  exit 0
fi
git add -A
if ! git diff --cached --quiet; then
  git commit -m "hourly-sync: $DATE $HOUR:55" -q
  git push origin main -q 2>&1 || log "  Push failed"
  log "  Pushed"
else
  log "  No changes"
fi

log "Done"
