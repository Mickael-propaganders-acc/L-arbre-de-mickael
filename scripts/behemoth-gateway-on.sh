#!/usr/bin/env bash
# Activate Carnie gateway on MacBook Pro (Behemoth) for travel.
# Run from Behemoth. Mac Mini gateway must be stopped first.
# Reference: architecture/openclaw/carnie/behemoth-failover.md
set -euo pipefail

OPENCLAW_JSON="$HOME/.openclaw/openclaw.json"
LAUNCH_SCRIPT="$HOME/.openclaw/behemoth-gateway-launch.sh"
PLIST_DISABLED="$HOME/.openclaw/ai.openclaw.gateway.plist.disabled"
PLIST_ACTIVE="$HOME/Library/LaunchAgents/ai.openclaw.gateway.plist"

# ── 1. Stop Mac Mini gateway ──────────────────────────────────────────────────
echo "==> Stopping Mac Mini gateway..."
ssh -o ConnectTimeout=8 minhs-mac-mini "launchctl bootout gui/501/ai.openclaw.gateway" 2>/dev/null \
  && echo "    Mac Mini gateway stopped." \
  || echo "    Mac Mini unreachable or already stopped (OK if travelling)."

# ── 2. Back up node-mode config ───────────────────────────────────────────────
echo "==> Backing up node-mode config..."
if [ ! -f "$OPENCLAW_JSON.node-mode-active" ]; then
  cp "$OPENCLAW_JSON" "$OPENCLAW_JSON.node-mode-active"
  echo "    Saved to $OPENCLAW_JSON.node-mode-active"
else
  echo "    Backup already exists, skipping."
fi

# ── 3. Resolve secrets into openclaw.json ────────────────────────────────────
# Behemoth can't use secrets.providers (op exec deadlocks under launchd).
# We pre-resolve all tokens once here and bake them directly into the config.
echo "==> Resolving secrets into openclaw.json..."
if [ ! -f "$HOME/.openclaw/.env.op" ]; then
  echo "ERROR: ~/.openclaw/.env.op not found. Cannot resolve secrets." >&2
  exit 1
fi

op run --env-file="$HOME/.openclaw/.env.op" -- python3 << 'PYEOF'
import json, os
path = os.path.expanduser('~/.openclaw/openclaw.json')
c = json.load(open(path))

# Remove op:// exec providers — they deadlock in launchd on Behemoth
c.pop('secrets', None)

# Set gateway to local mode
c.setdefault('gateway', {})['mode'] = 'local'

# Resolve channel tokens
c['channels']['slack']['botToken'] = os.environ['SLACK_BOT_TOKEN']
c['channels']['slack']['appToken'] = os.environ['SLACK_APP_TOKEN']
c['channels']['slack']['userToken'] = os.environ['SLACK_USER_TOKEN']
c['channels']['telegram']['botToken'] = os.environ['TELEGRAM_BOT_TOKEN']

# Resolve model API keys
c['models']['providers']['moonshot']['apiKey'] = os.environ['MOONSHOT_API_KEY']
c['models']['providers']['anthropic']['apiKey'] = os.environ['ANTHROPIC_API_KEY']
c['models']['providers']['hud']['apiKey'] = os.environ['HUD_API_KEY']
c['models']['providers']['hud-openai']['apiKey'] = os.environ['HUD_API_KEY']

# Resolve gateway auth + plugin keys
c['gateway']['auth']['token'] = os.environ['GATEWAY_AUTH_TOKEN']
c['plugins']['entries']['exa']['config']['webSearch']['apiKey'] = os.environ['EXA_API_KEY']

# Inject into env section for subprocesses
c.setdefault('env', {}).update({
    'HONCHO_API_KEY': os.environ['HONCHO_API_KEY'],
    'HUD_API_KEY': os.environ['HUD_API_KEY'],
    'MOONSHOT_API_KEY': os.environ['MOONSHOT_API_KEY'],
    'EXA_API_KEY': os.environ['EXA_API_KEY'],
})

json.dump(c, open(path, 'w'), indent=2)
print('    Secrets resolved into', path)
PYEOF

# ── 4. Ensure op-sa symlink exists ───────────────────────────────────────────
if [ ! -e /opt/homebrew/bin/op-sa ]; then
  echo "==> Creating op-sa symlink..."
  ln -sf /opt/homebrew/bin/op /opt/homebrew/bin/op-sa
  echo "    Created /opt/homebrew/bin/op-sa -> op"
fi

# ── 5. Write gateway launch script ───────────────────────────────────────────
echo "==> Writing $LAUNCH_SCRIPT..."
cat > "$LAUNCH_SCRIPT" << 'SHEOF'
#!/bin/bash
# Carnie on Behemoth — gateway launch script.
# Secrets pre-resolved into openclaw.json; no op run at startup.
. /Users/minh/.openclaw/service-env/ai.openclaw.gateway.env
exec /opt/homebrew/opt/node/bin/node \
  /opt/homebrew/lib/node_modules/openclaw/dist/index.js \
  gateway --port 18789
SHEOF
chmod +x "$LAUNCH_SCRIPT"

# ── 6. Install / restore gateway LaunchAgent plist ───────────────────────────
if [ -f "$PLIST_DISABLED" ]; then
  echo "==> Restoring disabled plist to LaunchAgents..."
  mv "$PLIST_DISABLED" "$PLIST_ACTIVE"
else
  echo "==> Installing fresh gateway LaunchAgent..."
  openclaw gateway install
  echo "    NOTE: plist installed but NOT yet modified for Behemoth."
  echo "    You need to edit $PLIST_ACTIVE:"
  echo "      - Set ProgramArguments to [$LAUNCH_SCRIPT]"
  echo "      - Add OP_SERVICE_ACCOUNT_TOKEN to EnvironmentVariables"
  echo "    Then re-run: launchctl kickstart -k gui/501/ai.openclaw.gateway"
  exit 0
fi

# ── 7. Start gateway ──────────────────────────────────────────────────────────
echo "==> Starting gateway..."
launchctl kickstart -k gui/501/ai.openclaw.gateway
sleep 8

if curl -sf http://localhost:18789/health > /dev/null 2>&1; then
  echo "==> Gateway is healthy. Carnie is running on Behemoth."
  echo ""
  echo "Performance tip: On hotel WiFi, switch to direct Anthropic to avoid HUD latency:"
  echo "  openclaw config set agents.defaults.model.primary '\"anthropic/claude-opus-4-7\"'"
  echo "  launchctl kickstart -k gui/501/ai.openclaw.gateway"
else
  echo "ERROR: Gateway not responding after 8s. Check logs:" >&2
  tail -5 ~/.openclaw/logs/gateway.log >&2
  exit 1
fi
