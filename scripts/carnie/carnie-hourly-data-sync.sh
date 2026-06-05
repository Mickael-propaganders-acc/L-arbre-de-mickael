#!/bin/bash
# Carnie Hourly Data Sync — commits + pushes HA archives + Oura dailies to ehoy-data.
#
# Why this exists:
# Behemoth (the MBP) runs com.ehoy.hourly-usage-export at :55 every hour and pushes
# Chrome/app-usage/screen-state from that machine. But the HA archives + Oura dailies
# are written on Carnie (Mac mini) by:
#   - com.carnie.ha-location-archive (02:00 SGT daily)
#   - com.carnie.ha-daily-backup     (04:00 SGT daily)
#   - oura-daily snapshot during daily-review (variable time)
# Nothing was committing those files to ehoy-data, so they accumulated as untracked
# on Carnie until something else triggered a commit. Closed that gap on 2026-05-19.
#
# Design choices:
#   - Runs at :15 (Behemoth at :55, daily archive at 02:00, daily backup at 04:00 —
#     :15 lets each get pushed within ~1h of being written without racing the
#     Behemoth push or the within-hour writes themselves).
#   - Fail-isolated: each path-add is in a subshell. A missing dir, broken permission,
#     or weird filename in source N does NOT block sources N+1..M. We log warnings
#     and keep going.
#   - Idempotent: if nothing changed, exits cleanly with "no changes".
#   - Pulls before pushing to absorb Behemoth's commits and avoid push conflicts.
#
# Schedule: launchd plist com.carnie.hourly-data-sync (:15 every hour)
#
# Created: 2026-05-19 (Carnie + Minh)

set -uo pipefail  # NOT -e: continue past individual source failures

EHOY_DATA="$HOME/local/ehoy-data"
LOG_DIR="$HOME/local/log"
mkdir -p "$LOG_DIR"

log() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') carnie-hourly-sync: $1"; }

cd "$EHOY_DATA" 2>/dev/null || { log "ERR cd $EHOY_DATA failed"; exit 1; }

# Pull first to absorb whatever Behemoth pushed at :55 last hour
if ! git pull --rebase --autostash -q 2>&1; then
  git rebase --abort 2>/dev/null || true
  log "ERR pull --rebase --autostash failed; skipping this run, will retry next hour"
  exit 1
fi

# Fail-isolated source list. Each loop iteration is independent.
# Add new sources by appending. Glob expansion happens inside the subshell.
sources=(
  "raw/home-assistant/location-daily"
  "raw/home-assistant"
  "raw/oura/daily"
)

for src in "${sources[@]}"; do
  # Subshell with set -e so failures inside don't propagate up
  if (
    set -e
    # `git add` with a glob may "succeed" by adding nothing — that's fine.
    git add "$src" 2>/dev/null
  ); then
    : # ok
  else
    log "WARN add failed for: $src (continuing)"
  fi
done

# Anything actually staged?
if git diff --cached --quiet; then
  log "no changes"
  exit 0
fi

# Compose a meaningful commit message listing what changed
CHANGED_FILES=$(git diff --cached --name-only | wc -l | tr -d ' ')
CHANGED_DIRS=$(git diff --cached --name-only | awk -F/ '{print $1"/"$2}' | sort -u | tr '\n' ' ')
COMMIT_TS=$(date "+%Y-%m-%d %H:%M")

if git -c user.name="Carnie (Claude)" -c user.email="carnie@menhguin.dev" \
     commit -m "carnie-hourly-sync: $COMMIT_TS ($CHANGED_FILES files: $CHANGED_DIRS)" -q; then
  if git push origin main -q 2>&1; then
    log "ok: committed + pushed ($CHANGED_FILES files)"
  else
    log "ERR push failed; commit kept locally, will retry next hour"
    exit 1
  fi
else
  log "ERR commit failed"
  exit 1
fi
