# Carnie Troubleshooting

*Last verified: 2026-04-03*

## Quick Diagnosis

```bash
openclaw gateway status              # Gateway running?
openclaw nodes status                # MacBook node connected?
tailscale status                     # Tailscale up?
tail -20 ~/.openclaw/logs/gateway.err.log     # stderr
tail -20 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log  # main log
```

## Common Issues

### Agent not responding — gateway down (2026-03-29)

**Status:** active  
**Symptom:** Agent doesn't respond to Slack or Telegram messages  
**Affects:** All hosts  

**Mechanism:** The OpenClaw gateway process has stopped or crashed. Without a running gateway, no channel messages are received or processed.

**Workaround:**
```bash
openclaw gateway restart
```

**Obsolescence signal:** N/A — gateway restarts will always be needed as a basic recovery step.

---

### Agent not responding — Telegram self-signed cert error (2026-03-29)

**Status:** active  
**Symptom:** Agent doesn't respond to Telegram messages; Slack may still work  
**Error:** `[telegram] connect error: self-signed certificate` in `gateway.err.log`  
**Affects:** All hosts using self-signed TLS certs  

**Mechanism:** The Telegram channel plugin's HTTPS client rejects the self-signed TLS cert during reconnection. This is intermittent and typically occurs after gateway restart or network hiccup.

**Workaround:** Gateway restart usually clears it:
```bash
openclaw gateway restart
```

**Obsolescence signal:** If Telegram channel connects reliably after 10+ gateway restarts without this error, consider this resolved. Alternatively, switching to a CA-signed cert eliminates it.

---

### MacBook node disconnected (2026-03-29)

**Status:** active  
**Symptom:** `openclaw nodes status` shows `Paired: 0` or `Connected: 0`  
**Affects:** Mac Mini gateway → MacBook node connection  

**Mechanism:** Multiple independent causes can disconnect the MacBook node. Diagnose by layer:

**Cause A: Tailscale not running on Mac**
```bash
# On MacBook
open -a Tailscale && sleep 5 && openclaw node restart
```
**Prevention:** Add Tailscale to Login Items (System Settings → General → Login Items).

**Cause B: Node service stopped**
```bash
# On MacBook
openclaw node restart
```

**Cause C: TLS certificate rejection**  
**Error:** `self-signed certificate` in `~/.openclaw/logs/node.err.log`
```bash
# Ensure NODE_TLS_REJECT_UNAUTHORIZED=0 in plist
/usr/libexec/PlistBuddy -c "Print :EnvironmentVariables:NODE_TLS_REJECT_UNAUTHORIZED" ~/Library/LaunchAgents/ai.openclaw.node.plist
# If missing, add it:
/usr/libexec/PlistBuddy -c "Add :EnvironmentVariables:NODE_TLS_REJECT_UNAUTHORIZED string 0" ~/Library/LaunchAgents/ai.openclaw.node.plist
launchctl bootout gui/501/ai.openclaw.node
launchctl bootstrap gui/501 ~/Library/LaunchAgents/ai.openclaw.node.plist
```

**Cause D: Node needs re-pairing**
```bash
openclaw nodes pending
openclaw nodes approve <requestId>
```

**Obsolescence signal:** If OpenClaw adds automatic node reconnection with proper TLS handling, causes B–D may become obsolete. Cause A (Tailscale not running) is external.

---

### system.run approval failures (v2026.3.13+) (2026-03-17)

**Status:** active  
**Symptom:** Remote exec commands fail silently or with approval errors  
**Error:** `approval required` or `approval expired`  
**Affects:** Mac Mini gateway + MacBook node (v2026.3.13+)  

**Mechanism:** v2026.3.13 changed `DEFAULT_ASK_FALLBACK` to `"deny"`. The gateway resolves `maxAsk(carnie_ask, mac_ask)` — takes the MORE restrictive value. If either side lacks `exec-approvals.json` with `ask: "off"`, the fallback is "on-miss" → approval required → "approval expired" (no interactive approval socket in headless mode).

**Workaround:** Both sides need `exec-approvals.json` with `ask: "off"`:

Mac (`~/.openclaw/exec-approvals.json`):
```json
{
  "version": 1,
  "defaults": {
    "security": "full",
    "ask": "off",
    "askFallback": "full"
  }
}
```

Carnie Mac Mini (`~/.openclaw/exec-approvals.json`):
```json
{
  "version": 1,
  "defaults": {
    "security": "full",
    "ask": "off"
  }
}
```

Restart Mac node after editing.

**Obsolescence signal:** If a future OpenClaw version restores `DEFAULT_ASK_FALLBACK = "full"` or adds a gateway-level override, these per-host files may no longer be needed. Test: remove one `exec-approvals.json` and run `openclaw nodes run --node 'Minh-Macbook-Pro-Behemoth' --raw 'echo hello'`.

---

### CLI operator pairing — "Gateway pairing approval required" (2026-03-29)

**Status:** active  
**Symptom:** `openclaw status` prints "Gateway pairing approval required" even though node is connected  
**Error:** `Gateway pairing approval required`  
**Affects:** Any host where CLI and node daemon are separate registrations  

**Mechanism:** Node daemon and CLI are separate device registrations. The node LaunchAgent has its own token, but the CLI tool needs a separate operator token. On first run after pairing, only the node token exists.

**Workaround:**
```bash
openclaw status          # Submits CLI pairing request
openclaw devices approve --latest  # Approve it
```
If gateway is tailnet-bound (can't reach via loopback), use REPL on gateway host — see `migration-history.md` for the exact commands.

**Obsolescence signal:** If OpenClaw merges node and operator roles into a single registration, this entry can be removed.

---

### `op run` wrapper hangs silently in launchd context (2026-04-08)

**Status:** active  
**Symptom:** LaunchAgent loads, `op run` process has a PID, port 18789 never binds, no log entries from node, no children of `op run` process  
**Affects:** Mac Mini when `openclaw-launch.sh` wraps the gateway with `op run --env-file`  

**Mechanism:** `op run --env-file` hangs indefinitely inside the launchd Mach bootstrap namespace. Root cause is unclear (possibly related to `op` attempting Mach/XPC communication with the 1Password browser helper in the launchd context), but it reproduces reliably. Works fine from SSH. Removing `--cache=false` doesn't help.

The hang is a non-issue when OpenClaw's native `secrets.providers` mechanism is used instead — `openclaw.json` can define providers that call `op read` directly (passing only `OP_SERVICE_ACCOUNT_TOKEN` via `passEnv`), and node resolves secrets internally. The `op run` wrapper is then completely unnecessary.

Note: plugin `apiKey` fields that only accept strings (e.g., `openclaw-honcho`) cannot use the provider format — inject via plist `EnvironmentVariables` directly (reading from 1Password at setup time via `op read`).

**Workaround:** Strip the `op run` wrapper from `openclaw-launch.sh`, run node directly:
```bash
cat > ~/.openclaw/openclaw-launch.sh << 'EOF'
#!/bin/bash
# OP_SERVICE_ACCOUNT_TOKEN is set via plist EnvironmentVariables.
# OpenClaw resolves secrets internally via secrets.providers (calling `op read` per-secret).
exec /opt/homebrew/opt/node/bin/node \
  /opt/homebrew/lib/node_modules/openclaw/dist/index.js \
  gateway --port 18789
EOF
chmod +x ~/.openclaw/openclaw-launch.sh
launchctl kickstart -k gui/501/ai.openclaw.gateway
```

Convert `${ENV_VAR}` references in `openclaw.json` to the provider format where the field type allows it (SecretRef fields only, not plain string fields).

**Obsolescence signal:** If `op run` starts working inside a launchd LaunchAgent context (test: add `op run --env-file=~/.openclaw/.env.op -- echo ok` as the plist command and verify node starts), the wrapper can be restored.

---

### Gateway crashes / crash-loop (2026-03-29)

**Status:** active  
**Symptom:** Gateway process dies immediately after start, or enters rapid restart loop  
**Affects:** All hosts  

**Mechanism:** Two known triggers:
1. Invalid `gateway.bind` value — only `"tailnet"`, `"loopback"`, or `"lan"` are valid
2. v2026.2.24+ requires `gateway.controlUi.dangerouslyAllowHostHeaderOriginFallback = true` for non-loopback binds — without it, the control UI health check fails and the gateway exits

**Workaround:**
```bash
openclaw config set gateway.bind '"lan"'
openclaw config set gateway.controlUi.dangerouslyAllowHostHeaderOriginFallback true
openclaw gateway restart
```

**Obsolescence signal:** If OpenClaw removes the host-header origin check or defaults `dangerouslyAllowHostHeaderOriginFallback` to `true` for non-loopback binds, trigger #2 can be removed.

---

### Device pairing hell — every command demands pairing (2026-03-29)

**Status:** active  
**Symptom:** Every CLI command demands pairing after gateway restart  
**Affects:** All hosts  

**Mechanism:** Stale identity/device files from a previous gateway instance cause token mismatch. The gateway's device registry and the CLI's stored tokens refer to different trust roots.

**Workaround:**

| Scenario | Fix |
|----------|-----|
| Loopback gateway | Set `gateway.auth.mode` to `"none"` |
| Tailnet gateway | Clear `~/.openclaw/devices` + `~/.openclaw/identity` + restart |
| After migration | Always clear stale identity before first start on new host |

**Obsolescence signal:** If OpenClaw adds automatic identity migration or token reconciliation across restarts, this entry can be removed.

---

### MacBook node triple-failure (v2026.3.13) (2026-03-17)

**Status:** resolved  
**Symptom:** MacBook node completely unable to connect — three simultaneous regressions  
**Affects:** MacBook node on v2026.3.13  

**Mechanism:** Three independent failures hit simultaneously:
1. **TLS mismatch** — `node.json` had `tls: false` while config had `ws://`
2. **Plist env var dropped** — `NODE_TLS_REJECT_UNAUTHORIZED=0` missing from plist after update
3. **Exec approval policy changed** — both gateway AND node need `ask: "off"`

**Workaround:** Verify each stack layer independently — TLS, env vars, AND approval policy — before assuming single failure mode. See the individual entries above for each fix.

**Obsolescence signal:** Resolved. Retained as post-mortem documentation — the key lesson is to diagnose each layer independently when multiple things break simultaneously.

---

### `gateway.bind` reverts after update (2026-03-29)

**Status:** active  
**Symptom:** Gateway binds to loopback (`127.0.0.1`) after `openclaw update`; remote nodes and local CLI lose connectivity  
**Error:** Connection refused / pairing required (after update)  
**Affects:** Mac Mini  

**Mechanism:** `openclaw update` and `openclaw gateway install` regenerate `openclaw.json` and write `auto` for `gateway.bind`. `resolveGatewayBindHost("auto")` always returns `127.0.0.1` because loopback is always bindable.

**Workaround:** After any update:
```bash
openclaw config set gateway.bind lan && openclaw gateway restart
```

**Obsolescence signal:** If OpenClaw adds a `--bind` flag to `gateway install` that preserves the existing config value, or if `auto` resolution improves to detect the previous bind setting, this entry can be removed.

---

## Gateway Bind Config

| Host | Recommended bind | Why |
|------|-----------------|-----|
| Carnie Mac Mini | `lan` | Both local tools AND remote nodes work |
| Carnie VPS (fallback) | `tailnet` | GCP LAN unreachable from Tailscale |

---

## Mac Mini Migration Playbook

Full playbook: `tasks/task-files/00000416-openclaw-mac-mini-migration.md`

Key gotchas:
- `openclaw node install --force` overwrites plist — update `--host` arg AFTER reinstall
- `node.json` gets overwritten on every restart — plist ProgramArguments is source of truth
- MacBook CLI needs operator pairing separate from node pairing
- v2026.3.28 `approvedScopes` — old paired.json entries need re-pairing

---

### Self-restart orphans service via launchctl unload (2026-04-08)

**Status:** active — permanent operational rule  
**Symptom:** Carnie restarts himself with `launchctl unload` + `launchctl load`, service never comes back. Agent offline until human intervenes.  
**Error:** No error — process just doesn't restart because `unload` kills the session the agent is running in before `load` can fire.

**Mechanism:** `launchctl unload` removes the service registration entirely. When the agent process (running inside that service) issues `unload`, it kills itself mid-execution. The subsequent `load` command never runs. The service stays unregistered until a human re-loads it.

**Workaround:** Always use `launchctl kickstart -k gui/501/ai.openclaw.gateway` for self-restarts. The `-k` flag tells launchd to kill the current process and restart it atomically — the service stays registered throughout.

```bash
# ✅ CORRECT — atomic restart, service stays registered
launchctl kickstart -k gui/501/ai.openclaw.gateway

# ❌ WRONG — orphans the service, agent goes offline
launchctl unload ~/Library/LaunchAgents/ai.openclaw.gateway.plist
launchctl load ~/Library/LaunchAgents/ai.openclaw.gateway.plist
```

**Obsolescence signal:** Never — this is a fundamental launchd behavior, not a bug.

### op run --env-file deadlocks inside launchd Mach bootstrap (2026-04-08)

**Status:** active  
**Symptom:** Gateway never starts — no port binding, no logs, no errors. `op run` hangs silently.  
**Affects:** `op run --env-file` used as plist ProgramArguments wrapper on macOS (launchd context)

**Mechanism:** `op run` spawns a subprocess to resolve secrets via the 1Password cloud API. Inside the launchd Mach bootstrap namespace, `op`'s internal IPC (XPC or socket-based auth) deadlocks — it never returns from secret resolution. This doesn't happen in SSH sessions or interactive terminals because those have a different Mach bootstrap context.

**Workaround:** Don't use `op run --env-file` as the plist launch wrapper. Instead:
1. Use OpenClaw's native `secrets.providers` exec mechanism (calls `op read` per-secret internally)
2. For env vars that can't use SecretRef (e.g., `HONCHO_API_KEY`), resolve them at plist-write time via `op read` and store the value directly in the plist `EnvironmentVariables`.

**Note:** `op run` works fine on Peter's Mac Mini (different execution context or macOS version). The deadlock is specific to Carnie's Mac Mini launchd namespace. Document both patterns.

**Obsolescence signal:** Test `op run --cache=false --env-file=... -- echo test` inside a launchd-launched shell. If it returns, the deadlock is fixed.

---

## Diagnostic Commands

```bash
# Gateway health
openclaw doctor
tail -50 ~/.openclaw/logs/gateway.err.log

# Node connection
openclaw nodes status

# Tailscale
tailscale status

# Disk usage
df -h
```
