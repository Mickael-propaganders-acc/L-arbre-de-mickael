#!/usr/bin/env bash
# Deactivate Carnie gateway on MacBook Pro (Behemoth), restore Mac Mini setup.
# Run from Behemoth after travel, once Mac Mini is back on the home network.
# Reference: architecture/openclaw/carnie/behemoth-failover.md
set -euo pipefail

OPENCLAW_JSON="$HOME/.openclaw/openclaw.json"
PLIST_ACTIVE="$HOME/Library/LaunchAgents/ai.openclaw.gateway.plist"
PLIST_DISABLED="$HOME/.openclaw/ai.openclaw.gateway.plist.disabled"

# ── 1. Stop Behemoth gateway ──────────────────────────────────────────────────
echo "==> Stopping Behemoth gateway..."
launchctl bootout gui/501/ai.openclaw.gateway 2>/dev/null \
  && echo "    Gateway stopped." \
  || echo "    Gateway was not running (OK)."

# ── 2. Deactivate LaunchAgent plist (prevent auto-start on reboot) ───────────
if [ -f "$PLIST_ACTIVE" ]; then
  echo "==> Disabling gateway LaunchAgent..."
  mv "$PLIST_ACTIVE" "$PLIST_DISABLED"
  echo "    Moved to $PLIST_DISABLED (preserved for next trip; won't auto-load)"
fi

# ── 3. Save gateway-mode config for next trip ─────────────────────────────────
echo "==> Saving gateway-mode config..."
cp "$OPENCLAW_JSON" "$OPENCLAW_JSON.behemoth-gateway"
echo "    Saved to $OPENCLAW_JSON.behemoth-gateway"

# ── 4. Restore node-mode config ───────────────────────────────────────────────
if [ ! -f "$OPENCLAW_JSON.node-mode-active" ]; then
  echo "ERROR: $OPENCLAW_JSON.node-mode-active not found." >&2
  echo "Cannot restore node-mode config. Manual intervention needed." >&2
  exit 1
fi

echo "==> Restoring node-mode config..."
mv "$OPENCLAW_JSON" "$OPENCLAW_JSON.gateway-mode"
mv "$OPENCLAW_JSON.node-mode-active" "$OPENCLAW_JSON"

# Set gateway mode to remote explicitly (guards against last-good auto-revert)
python3 -c "
import json
c = json.load(open('$OPENCLAW_JSON'))
c.setdefault('gateway', {})['mode'] = 'remote'
json.dump(c, open('$OPENCLAW_JSON', 'w'), indent=2)
print('    gateway.mode = remote')
"

# Update last-good to avoid OpenClaw treating the smaller config as corruption
cp "$OPENCLAW_JSON" "$OPENCLAW_JSON.last-good"

# ── 5. Restart Behemoth node (reconnects to Mac Mini gateway) ─────────────────
echo "==> Restarting Behemoth node..."
openclaw node restart 2>&1 | tail -2

# ── 6. Start Mac Mini gateway ─────────────────────────────────────────────────
echo "==> Starting Mac Mini gateway..."
ssh -o ConnectTimeout=10 minhs-mac-mini "launchctl kickstart -k gui/501/ai.openclaw.gateway" 2>/dev/null \
  || { echo "ERROR: Could not reach Mac Mini or start gateway." >&2; exit 1; }

sleep 10

if ssh -o ConnectTimeout=10 minhs-mac-mini "curl -sf http://localhost:18789/health" > /dev/null 2>&1; then
  echo "==> Mac Mini gateway is healthy."
else
  echo "ERROR: Mac Mini gateway not healthy after 10s." >&2
  ssh minhs-mac-mini "tail -5 ~/.openclaw/logs/gateway.log" >&2
  exit 1
fi

echo ""
echo "==> Switch-back complete. Carnie is running on Mac Mini."
echo "    Behemoth gateway LaunchAgent is disabled — safe to close lid / reboot."
