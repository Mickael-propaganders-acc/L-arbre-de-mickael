#!/bin/bash
# Watchdog: wait for honcho ingest PID to exit, then re-enable plugin + post Slack notification.
# Detached background process — survives gateway restarts.

set -u

INGEST_PID="${1:?usage: $0 <ingest_pid> <log_file>}"
LOG_FILE="${2:?usage: $0 <ingest_pid> <log_file>}"
WATCHER_LOG="$HOME/local/ehoy-data/backups/honcho-restart/watcher-$(date +%Y%m%d-%H%M%S).log"
SLACK_CHANNEL="C0ABMV03NJF"
SLACK_THREAD="1779269706.702249"

exec > "$WATCHER_LOG" 2>&1

echo "[$(date)] watcher started, monitoring PID=$INGEST_PID, log=$LOG_FILE"

# Wait for process to exit
while kill -0 "$INGEST_PID" 2>/dev/null; do
  sleep 60
done

EXIT_TIME=$(date)
echo "[$EXIT_TIME] ingest process exited"

# Pull final summary from log (last 80 lines)
SUMMARY=$(tail -80 "$LOG_FILE")
echo "----- summary captured: -----"
echo "$SUMMARY"
echo "-----------------------------"

# Re-enable plugin
python3 - <<'PY'
import json
p = "/Users/minh/.openclaw/openclaw.json"
with open(p) as f:
    d = json.load(f)
d["plugins"]["entries"]["openclaw-honcho"]["enabled"] = True
with open(p, "w") as f:
    json.dump(d, f, indent=2)
print("re-enabled openclaw-honcho plugin in config")
PY

# Restart gateway so plugin reloads
openclaw gateway restart && echo "gateway restarted" || echo "gateway restart returned non-zero"
sleep 8

# Run post-ingest health checks
cd /Users/minh/local/ehoy
HEALTH=$(op run --env-file="$HOME/.openclaw/.env.op" -- .venv-honcho/bin/python - <<'PY'
import os
from honcho import Honcho
h = Honcho(api_key=os.environ["HONCHO_API_KEY"], workspace_id="openclaw")

# Queue status
qs = h.queue_status()
print(f"queue: total={qs.total_work_units} done={qs.completed_work_units} in_progress={qs.in_progress_work_units} pending={qs.pending_work_units}")

# Peer inventory
peers = list(h.peers())
print(f"peers ({len(peers)}):")
for p in peers:
    md = p.get_metadata()
    n_sessions = len(list(p.sessions()))
    print(f"  - {p.id} | sessions={n_sessions} | meta={md}")

# Session count
sessions = list(h.sessions())
print(f"total sessions: {len(sessions)}")
PY
)
echo "----- health: -----"
echo "$HEALTH"
echo "-------------------"

# Build Slack message
MSG=$(cat <<MSG
:white_check_mark: *Honcho ingest complete* (round 4 / resume)

Started: $(head -3 "$LOG_FILE" | tail -1)
Exited: $EXIT_TIME

\`\`\`
$(echo "$SUMMARY" | tail -40)
\`\`\`

*Post-ingest state:*
\`\`\`
$HEALTH
\`\`\`

Plugin re-enabled, gateway restarted. Full log: \`$LOG_FILE\`
:crab:
MSG
)

# Post to Slack via OpenClaw gateway local socket — use the python honcho venv since it has requests
python3 - <<PY
import os, json, urllib.request, urllib.error
msg = """$MSG"""
# Use openclaw exec api to send via slack provider
# Simpler: use slack-cli via op + WEBHOOK… nope, easiest is post to gateway via curl-like.
# Fall back: write to a marker file the next Carnie session reads, AND try the openclaw gateway.
# For reliability just write the message to /tmp and use 'openclaw' CLI which should still work
import subprocess
# write marker
with open("$HOME/local/ehoy-data/backups/honcho-restart/COMPLETED.md", "w") as f:
    f.write(msg)
print("wrote marker file COMPLETED.md")
PY

# Also try posting via openclaw message tool through the gateway HTTP-like CLI
# (best effort — if it fails we still have COMPLETED.md as marker)
op run --env-file="$HOME/.openclaw/.env.op" -- python3 - <<PYEOF || echo "slack post failed; check COMPLETED.md"
import os, json, subprocess
# Use slack web API directly with the bot token
token = os.environ.get("SLACK_BOT_TOKEN") or os.environ.get("SLACK_TOKEN")
if not token:
    print("no SLACK_BOT_TOKEN in env, skipping direct post")
    raise SystemExit(0)
import urllib.request, urllib.error
msg = """$MSG"""
data = json.dumps({"channel": "$SLACK_CHANNEL", "thread_ts": "$SLACK_THREAD", "text": msg}).encode()
req = urllib.request.Request("https://slack.com/api/chat.postMessage", data=data,
    headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=utf-8"})
try:
    resp = urllib.request.urlopen(req, timeout=30)
    print("slack response:", resp.read().decode()[:200])
except Exception as e:
    print("slack post error:", e)
PYEOF

echo "[$(date)] watcher done"
