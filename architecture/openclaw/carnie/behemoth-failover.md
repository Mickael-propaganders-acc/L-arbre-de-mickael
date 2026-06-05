# Carnie on Behemoth — Warm Failover

*Last verified: 2026-05-02*

MacBook Pro (Behemoth) can host Carnie's gateway when the Mac Mini is offline (travel, power outage, hardware move). Warm failover — same hardware family, same tooling, no rebuild. Created 2026-05-02, first used on the Rio → Singapore trip. Tested and working as of 2026-05-02.

> **[CUSTOM]** This file documents custom failover scripts and config (`op-sa` symlink, `behemoth-gateway-launch.sh`, modified gateway plist, pre-resolved secrets). See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

**[TODO — next trip] Repopulate openclaw workspace on Behemoth:**
`~/.openclaw/workspace/` was cleared after the May 2026 trip (stale ehoy clone, skills, memory, config). When activating Behemoth as gateway next time, repopulate the workspace with current files before starting the gateway. Minimum needed:
- `ehoy/` — either clone fresh from GitHub or symlink → `~/local/ehoy`
- `skills/` — copy from Mac Mini or re-install via ClawHub
- `memory/` — copy current Carnie memory files from Mac Mini
- `config/` — copy from Mac Mini workspace

Add this step to `behemoth-gateway-on.sh` once the right approach is decided (symlink vs fresh clone).

---

**What you lose vs Mac Mini:**
- Crons (daily review, heartbeat, finance — all fire on the gateway host)
- Mac Mini-specific tools (Peekaboo, spogo, birdclaw, osascript)
- Always-on (MacBook must stay awake and lid open, or use caffeinate)
- MacBook as a node host (it's now the gateway itself)

**What still works:**
- Slack + Telegram channels
- Honcho memory, HUD inference, GitHub, all remote APIs
- ehoy + carnie-the-carnifex repos (already cloned locally)
- Skills

---

## What Was Changed on Behemoth (2026-05-02)

**[CUSTOM] `/opt/homebrew/bin/op-sa` symlink**
```bash
ln -sf /opt/homebrew/bin/op /opt/homebrew/bin/op-sa
```
Carnie's `openclaw.json` from the Mac Mini references `op-sa` as the secrets provider command (a Mac Mini convention). The symlink makes it resolve on Behemoth. Needed once; survives reboots.

**[CUSTOM] `~/.openclaw/behemoth-gateway-launch.sh`**
```bash
#!/bin/bash
# Sources service-env for PATH/HOME, then execs openclaw gateway.
# Secrets pre-resolved into openclaw.json; no op run needed at startup.
. /Users/minh/.openclaw/service-env/ai.openclaw.gateway.env
exec /opt/homebrew/opt/node/bin/node \
  /opt/homebrew/lib/node_modules/openclaw/dist/index.js \
  gateway --port 18789
```
Custom launch script used by the gateway LaunchAgent. Simpler than the Mac Mini's `openclaw-launch.sh` because secrets are pre-resolved into `openclaw.json` rather than injected at startup via `op run` (which deadlocks in launchd on this machine).

**[CUSTOM] `~/Library/LaunchAgents/ai.openclaw.gateway.plist`**
Gateway LaunchAgent installed by `openclaw gateway install`, then modified to:
- Use `behemoth-gateway-launch.sh` as the program
- Set `OP_SERVICE_ACCOUNT_TOKEN` in EnvironmentVariables (needed for 1Password CLI even though not used at runtime — carrie-agent SA token)
- `RunAtLoad: true`, `KeepAlive: true` → autostart on boot ✅

**`~/.openclaw/openclaw.json` (gateway-mode)**
Modified from the Mac Mini's config:
- `gateway.mode: local`
- `secrets.providers` section **removed** — `op-sa` exec providers deadlock when called as subprocesses under launchd; replaced with pre-resolved values
- All channel tokens (`slack.botToken/appToken/userToken`, `telegram.botToken`) set to resolved string values
- All model API keys and `gateway.auth.token` resolved into `env` section
- `messages.groupChat.visibleReplies: "automatic"` — required since 2026.4.27 for Carnie to reply visibly in channels (default is now private)

**Original node-mode config backed up at:**
`~/.openclaw/openclaw.json.node-mode-active`

---

## Switch-On (Behemoth → active gateway)

**Use the script:**
```bash
~/local/ehoy/scripts/behemoth-gateway-on.sh
```

The script handles: stopping Mac Mini gateway → backing up node-mode config → resolving secrets into `openclaw.json` → writing `behemoth-gateway-launch.sh` → restoring the disabled plist → starting the gateway. Run from Behemoth.

If the plist is missing entirely (first time after a clean macOS install), the script will install a fresh one via `openclaw gateway install` and print instructions to modify it — follow the "What Was Changed" section below, then re-run the script.

**If secrets fail at startup** (error: `SecretProviderResolutionError`):
The pre-resolved secrets in `openclaw.json` may have rotated. Re-resolve them:
```bash
op run --env-file=/Users/minh/.openclaw/.env.op -- python3 << 'EOF'
import json, os
c = json.load(open('/Users/minh/.openclaw/openclaw.json'))
c['channels']['slack']['botToken'] = os.environ['SLACK_BOT_TOKEN']
c['channels']['slack']['appToken'] = os.environ['SLACK_APP_TOKEN']
c['channels']['slack']['userToken'] = os.environ['SLACK_USER_TOKEN']
c['channels']['telegram']['botToken'] = os.environ['TELEGRAM_BOT_TOKEN']
c['models']['providers']['moonshot']['apiKey'] = os.environ['MOONSHOT_API_KEY']
c['models']['providers']['anthropic']['apiKey'] = os.environ['ANTHROPIC_API_KEY']
c['models']['providers']['hud']['apiKey'] = os.environ['HUD_API_KEY']
c['models']['providers']['hud-openai']['apiKey'] = os.environ['HUD_API_KEY']
c['gateway']['auth']['token'] = os.environ['GATEWAY_AUTH_TOKEN']
c['plugins']['entries']['exa']['config']['webSearch']['apiKey'] = os.environ['EXA_API_KEY']
c['env']['HONCHO_API_KEY'] = os.environ['HONCHO_API_KEY']
c['env']['HUD_API_KEY'] = os.environ['HUD_API_KEY']
c['env']['MOONSHOT_API_KEY'] = os.environ['MOONSHOT_API_KEY']
c['env']['EXA_API_KEY'] = os.environ['EXA_API_KEY']
json.dump(c, open('/Users/minh/.openclaw/openclaw.json', 'w'), indent=2)
print('secrets re-resolved')
EOF
launchctl kickstart -k gui/501/ai.openclaw.gateway
```

---

## Switch-Back (Mac Mini → active gateway)

**Use the script:**
```bash
~/local/ehoy/scripts/behemoth-gateway-off.sh
```

The script handles: stopping Behemoth gateway → moving plist to `~/.openclaw/ai.openclaw.gateway.plist.disabled` (won't auto-start on reboot) → saving gateway config as `.behemoth-gateway` → restoring node-mode config → updating `last-good` (prevents auto-revert) → restarting Behemoth node → starting Mac Mini gateway.

After this, Behemoth's gateway LaunchAgent is fully deactivated — safe to close the lid or reboot without any conflict with Mac Mini.

---

## Performance Notes

- **First response after boot is slow (~60-90s)** — plugin-runtime-deps stage on first run, workspace indexing, skills loading. Subsequent responses are faster.
- **Hotel/travel WiFi adds latency** on every API hop. Switching model to direct Anthropic skips the HUD inference round-trip:
  ```bash
  openclaw config set agents.defaults.model.primary '"anthropic/claude-opus-4-7"'
  ```
  Switch back to `hud/claude-opus-4-7` when home.
- **Pong timeouts** are expected on hotel WiFi — socket auto-reconnects within ~2s, messages are not lost.
- **`caffeinate -dis`** if leaving the MacBook unattended — prevents sleep from killing the gateway.

---

## Key Differences vs Mac Mini

| | Mac Mini | Behemoth |
|--|--|--|
| `secrets.providers` | `op-sa` exec (works in launchd) | **Removed** — secrets pre-resolved into config |
| Launch script | `openclaw-launch.sh` (no-op wrapper) | `behemoth-gateway-launch.sh` |
| `gateway.bind` | `loopback` + Tailscale Serve | `loopback` (default) |
| Tailscale Serve URL | `minhs-mac-mini.tailcc8211.ts.net` | `minh-macbook-pro-behemoth.tailcc8211.ts.net` |
| Crons | ✅ 37 jobs | ❌ None (gateway-local) |
| `op run` at startup | ❌ deadlocks in launchd | n/a (not used) |
