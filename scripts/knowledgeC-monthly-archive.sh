#!/bin/bash
# knowledgeC-monthly-archive — bundle the *previous* month's daily snapshots
# into one tar.xz, drop it under raw/knowledgeC-snapshots/monthly/ in ehoy-data
# (LFS-tracked), and prune the local daily files older than 60 days.
#
# Why monthly + LFS instead of daily commits: keeps git history clean (one
# commit per month vs ~30), one downloadable bundle per month vs picking
# through dozens of LFS pointers, and gives a 60-day local rolling window
# for grep/forensics without round-trips to GitHub.
#
# Scheduled by ~/Library/LaunchAgents/com.ehoy.knowledgeC-monthly-archive.plist
# at 03:00 on the 1st of every month. launchd catches up missed runs on wake.

set -uo pipefail

DAILY_DIR="$HOME/local/ehoy-data/raw/knowledgeC-snapshots/daily"
MONTHLY_DIR="$HOME/local/ehoy-data/raw/knowledgeC-snapshots/monthly"
mkdir -p "$DAILY_DIR" "$MONTHLY_DIR"

# Previous calendar month, in YYYY-MM. Using -v means we hop back from today
# into last month regardless of how many days the current month has.
PREV_MONTH=$(date -v-1m +%Y-%m)
ARCHIVE="$MONTHLY_DIR/knowledgeC-$PREV_MONTH.tar.xz"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1"; }

log "Monthly archive run for $PREV_MONTH"

# Glob for that month's daily files
shopt -s nullglob
FILES=("$DAILY_DIR/$PREV_MONTH"-*.db.xz)
shopt -u nullglob

if [ ${#FILES[@]} -eq 0 ]; then
  log "  No daily snapshots found for $PREV_MONTH, nothing to do"
  exit 0
fi

log "  Found ${#FILES[@]} daily snapshots"

if [ -f "$ARCHIVE" ]; then
  log "  Archive already exists; skipping ($ARCHIVE)"
else
  # Bundle relative paths so the archive untars cleanly into daily/
  ( cd "$DAILY_DIR" && tar -cf - "${FILES[@]##*/}" ) | xz -9 > "$ARCHIVE.tmp"
  if [ $? -eq 0 ] && [ -s "$ARCHIVE.tmp" ]; then
    mv "$ARCHIVE.tmp" "$ARCHIVE"
    log "  → $ARCHIVE ($(du -h "$ARCHIVE" | awk '{print $1}'))"
  else
    log "  ✗ Archive creation failed"
    rm -f "$ARCHIVE.tmp"
    exit 1
  fi
fi

# Prune local daily snapshots older than 60 days (keeps a rolling local window
# while the monthly LFS archive holds the durable copy).
log "Pruning local dailies older than 60d..."
PRUNED=0
while IFS= read -r f; do
  rm -f "$f"
  PRUNED=$((PRUNED + 1))
done < <(find "$DAILY_DIR" -name "*.db.xz" -type f -mtime +60)
log "  Pruned $PRUNED files"

# Commit + push the monthly archive
cd "$HOME/local/ehoy-data"
git pull --rebase -q 2>/dev/null || true
git add "raw/knowledgeC-snapshots/monthly/" .gitattributes .gitignore 2>/dev/null
if git diff --cached --quiet; then
  log "  No changes to push"
else
  git commit -m "knowledgeC: monthly snapshot archive $PREV_MONTH ($(du -h "$ARCHIVE" | awk '{print $1}'))" -q
  git push origin main -q 2>&1 || log "  Push failed"
  log "  Pushed monthly archive for $PREV_MONTH"
fi

log "Done."
