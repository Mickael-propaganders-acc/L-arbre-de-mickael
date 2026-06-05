# Task #00000415: Fix OpenClaw Node TLS Connection (MacBook → Carnie VPS)

## Context

OpenClaw `2026.2.19-2` added security hardening that blocks plaintext `ws://` connections to non-loopback addresses. The Carnie VPS gateway now has TLS enabled (`gateway.tls.enabled: true` in `openclaw.json`), which auto-generates a self-signed cert. The MacBook node needs to connect via `wss://` but Node.js rejects the self-signed certificate.

**Current state:**
- VPS gateway: TLS enabled, running on `wss://100.108.250.64:18789` ✅
- MacBook `~/.openclaw/node.json`: Updated to `"tls": true` ✅  
- MacBook LaunchAgent: Reinstalled with TLS flag ✅
- **Problem:** Node.js rejects the self-signed cert → `"self-signed certificate"` error
- Node shows as `paired · disconnected` on the gateway

## Task

Fix the MacBook OpenClaw node LaunchAgent so it accepts the gateway's self-signed TLS certificate and reconnects successfully.

## Steps

1. Edit `~/Library/LaunchAgents/ai.openclaw.node.plist` to add an `EnvironmentVariables` dictionary
2. Add `NODE_TLS_REJECT_UNAUTHORIZED` = `0` to that dictionary
3. Restart the node service via `launchctl`
4. Verify the node connects to the gateway

### Specific Commands

```bash
# Step 1-2: Add env var to plist
/usr/libexec/PlistBuddy -c "Add :EnvironmentVariables dict" ~/Library/LaunchAgents/ai.openclaw.node.plist 2>/dev/null
/usr/libexec/PlistBuddy -c "Add :EnvironmentVariables:NODE_TLS_REJECT_UNAUTHORIZED string 0" ~/Library/LaunchAgents/ai.openclaw.node.plist

# Step 3: Restart the LaunchAgent
launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/ai.openclaw.node.plist
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/ai.openclaw.node.plist

# Step 4: Verify
sleep 5
openclaw node status
```

## Verification

- [ ] `openclaw node status` shows `Runtime: running`
- [ ] Node error log (`~/.openclaw/logs/node.err.log`) has no new `self-signed certificate` errors after restart
- [ ] From Carnie VPS (or ask Carnie in Slack): `openclaw nodes status` shows `minh-macbook` as `connected: true`

## Notes

- `NODE_TLS_REJECT_UNAUTHORIZED=0` is acceptable here because:
  - Traffic is over Tailscale (already encrypted + authenticated)
  - The self-signed cert is our own gateway's cert
  - This is a private node-to-gateway connection, not public internet
- Long-term fix: Pin the gateway cert in `node.json` or use a proper CA cert
- If `PlistBuddy` fails because `EnvironmentVariables` already exists, that's fine — the second command will still add the key

## Troubleshooting Reference

After completing this task, update `ehoy/.claude/reference/carnie.md` → Node Pairing section with:
1. The TLS migration steps (what changed in `2026.2.19-2`)
2. The self-signed cert workaround
3. Updated `node.json` config (now `"tls": true`)
4. Updated architecture diagram (now `wss://` not `ws://`)

---

## Progress

### 2026-02-20 23:30
**Problem:** OpenClaw 2026.2.19-2 security hardening broke node connections
**Solution (in progress):** Enabled TLS on gateway, updated node.json, need to add NODE_TLS_REJECT_UNAUTHORIZED=0 to LaunchAgent plist
**Changes so far:**
- VPS: Added `"tls": { "enabled": true }` to `~/.openclaw/openclaw.json` gateway section
- VPS: Approved device re-pairing after TLS change
- Mac: Updated `~/.openclaw/node.json` from `"tls": false` to `"tls": true`
- Mac: Reinstalled LaunchAgent (`openclaw node uninstall && openclaw node install`)
- **Remaining:** Add env var to plist, restart, verify, update carnie.md

### 2026-02-20 23:39
**Status:** ✅ COMPLETED
**Solution:** Added `NODE_TLS_REJECT_UNAUTHORIZED=0` to LaunchAgent plist `EnvironmentVariables` via PlistBuddy, restarted service.
**Verification:**
- [x] `openclaw node status` shows `Runtime: running (pid 51403, state active)`
- [x] No new `self-signed certificate` errors in `~/.openclaw/logs/node.err.log` after restart
- [x] Gateway reachable over TLS: `curl -sk https://100.108.250.64:18789/health` returns OpenClaw control panel
- [x] Node actively processing commands (PATH log entries = shell executions from gateway)
- [ ] From Carnie VPS: `openclaw nodes status` shows `minh-macbook` as `connected: true` (verify next Carnie session)

**Documentation updated:**
- `carnie.md` architecture diagram: `Direct WS` → `WSS (TLS)`
- `carnie.md` connection details: gateway port now shows TLS
- `carnie.md` node config: `"tls": true`, self-signed cert workaround documented
- `carnie.md` Tailscale section: `ws://` → `wss://`
- `carnie.md` TLS Migration subsection added to Openclaw Migration Notes
- `carnie.md` health check URLs updated to `https://` with `-k` flag

*Claude Opus 4.6 via Code — 2026-02-20 23:39*
