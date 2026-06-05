# Carnie Troubleshooting

*Last verified: 2026-05-19*

Symptom → fix reference for Carnie-specific issues (gateway crashes, node connection, TLS, secrets injection, image attachments, cron-isolated session failures).

> **[CUSTOM]** Several entries here document custom workarounds (op-run wrapper, exec-approvals.json, sharp dependency reinstall, plist edits). See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Quick Diagnosis

```bash
openclaw gateway status              # Gateway running?
openclaw nodes status                # MacBook node connected?
tailscale status                     # Tailscale up?
tail -20 ~/.openclaw/logs/gateway.err.log     # stderr
tail -20 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log  # main log
```

## Common Issues

### Image attachments fail with `sharp` missing (2026-05-13)

**Status:** active
**Symptom:** `read` of any image file path returns `omitted image payload`; `image` tool errors with `No image model is configured` (separate but related — vision provider unset); multimodal models can't see attached images even though the model itself supports vision
**Error:** `Optional dependency sharp is required for image attachment processing`
**Affects:** Any OpenClaw install where `sharp` was pruned/removed from `/opt/homebrew/lib/node_modules/openclaw/node_modules/`. Confirmed on Carnie 2026-05-13 after Minh removed `sharp` on 2026-05-12.

**Mechanism:** OpenClaw's image attachment pipeline (used by `read` on image files and by inline image content blocks from chat surfaces like Slack) decodes/resizes images via `sharp` before passing them to the model as multimodal content. `sharp` is listed in `package.json` `onlyBuiltDependencies` but is treated as optional — the runtime checks for it at attachment time and falls back to omitting the payload if missing, rather than failing the whole tool call. Result: images silently don't reach the model, and the agent appears to "not be multimodal" even on Opus/Sonnet.

Why it gets pruned: `sharp` is a heavy native binary (~360 MB across platform-specific arch tarballs). It's a tempting target for `npm prune` / dependency cleanup, and being optional means removal doesn't break anything until someone sends an image.

**Workaround:**
```bash
cd /opt/homebrew/lib/node_modules/openclaw && npm install sharp --no-save
openclaw gateway restart  # required — runtime caches the failed module load
```
Verify with `read` on any PNG in `~/.openclaw/media/inbound/` — should return an `output_image` block.

**Obsolescence signal:** Run `ls /opt/homebrew/lib/node_modules/openclaw/node_modules/sharp/package.json` — if present, this entry doesn't apply. If OpenClaw eventually bundles a lighter image decoder (e.g. `@napi-rs/image` or pure-JS fallback) or makes `sharp` a hard dependency, remove this entry.

---

### `hud-openai/kimi-k2.6` returns `400 status code (no body)` on cron-isolated sessions (2026-05-19)

**Status:** active
**Symptom:** Cron jobs pinned to `hud-openai/kimi-k2.6` fire on schedule but produce zero output; downstream actions (e.g. moving files, posting to Slack) never run. No tokens billed (so the cron is invisible in HUD usage logs), but the job is effectively a no-op. Same failure observed when kimi is used as a *fallback* target from opus/sonnet timeouts.
**Error:** `400 status code (no body)` — captured in the session JSONL as `stopReason: error`, `usage: 0` tokens, and in `~/.openclaw/logs/gateway.err.log` as:
```
[agent/embedded] embedded run agent end: ... isError=true model=kimi-k2.6 provider=hud-openai error=400 status code (no body)
[model-fallback/decision] decision=candidate_succeeded requested=hud/claude-... candidate=hud-openai/kimi-k2.6 reason=unknown next=none
```
Note the misleading `candidate_succeeded` — OpenClaw's model-fallback logic treats a 400 with no body as "the candidate handled it" and stops cascading, so the failure is silent at the cron level.
**Affects:** Carnie Mac mini, openclaw 2026.5.18, `hud-openai` provider (`baseUrl: https://inference.hud.ai/v1`, `api: openai-completions`), `kimi-k2.6` model. Observed since at least 2026-05-13 in `gateway.err.log` and reconfirmed 2026-05-19 on the `pocket-webhook-processor` cron when migrated from sonnet → kimi.

**Mechanism:** Cron-isolated sessions in OpenClaw send the full bootstrap system prompt (workspace files, SOUL.md, MEMORY.md, TOOLS.md, agent metadata) plus tool definitions plus the cron's `payload.message`. This payload appears to violate something in HUD's OpenAI-compatible proxy for kimi-k2.6 specifically — likely a strictness issue with how `anthropic-messages` style content (e.g. content arrays containing image-capable blocks, or system-prompt sizing) is translated into the OpenAI completions schema kimi expects. Anthropic-format models on `hud/*` accept the same payload without issue. The proxy returns HTTP 400 with an empty body, so we get no diagnostic detail at all.

**Workaround:** Pin cost-sensitive crons to `hud/claude-sonnet-4-5` (or whatever cheap Anthropic-format model is current). The `pocket-webhook-processor` cron at hourly cadence is ~$0.70/day on sonnet, acceptable. Do *not* use `hud-openai/kimi-k2.6` for any unattended cron without testing the exact payload manually first — silent failures will not show up in HUD usage logs.

To test whether kimi handles a given cron payload, run it once interactively:
```bash
cat ~/.openclaw/agents/main/sessions/<run_id>.jsonl | head -10
# look for `stopReason: error` and `errorMessage: 400 status code (no body)`
```

**Obsolescence signal:** Either (a) HUD's inference proxy fixes the kimi-k2.6 schema translation — test by setting any low-stakes cron's `payload.model` to `hud-openai/kimi-k2.6` and confirming the session JSONL shows non-zero token usage and tool calls execute, or (b) we migrate kimi access to a different provider (e.g. direct moonshot). Until then, treat `hud-openai/kimi-k2.6` as unsafe for unattended use.

---

### openclaw@2026.4.29 broken npm publish — `workspace:^` dep crash-loop (2026-05-02)

**Status:** active (awaiting fixed upstream publish)
**Symptom:** Gateway crash-loops immediately after `npm install -g openclaw@latest` upgrades to 2026.4.29; agent goes offline
**Error:** `ERR_PNPM_WORKSPACE_PKG_NOT_FOUND: @smithy/types@workspace:^` in `~/.openclaw/logs/gateway.err.log`
**Affects:** All hosts on openclaw@2026.4.29 using pnpm ≥10

**Mechanism:** `@smithy/util-retry@4.7.0` and `@aws-sdk/*@3.1038.0` were published with `workspace:^` protocol references in their dependency fields — a monorepo-only protocol that pnpm rejects in standalone installs. OpenClaw's `plugin-runtime-deps` staging invokes pnpm to install these packages on every gateway start; pnpm aborts with `ERR_PNPM_WORKSPACE_PKG_NOT_FOUND` because `workspace:^` has no resolution outside the smithy/AWS monorepo. Additionally, `chalk` was missing from the generated `plugin-runtime-deps/package.json`, causing a secondary `Cannot find package 'chalk'` crash.

**Workaround:** Pin both Carnie and Peter to `openclaw@2026.4.26` until a fixed version is published:
```bash
npm install -g openclaw@2026.4.26 --ignore-scripts
launchctl kickstart -k gui/501/ai.openclaw.gateway
```
If `plugin-runtime-deps` staging times out after fresh install, rsync the working `node_modules` from another machine with the same version rather than waiting for a fresh pnpm install.

Weekly autoupdate (`weekly-claudesday.md` § 2b) is disabled until 2026-05-09 — re-enable after verifying `npm view openclaw@latest version` shows a fixed publish.

**Obsolescence signal:** Run `npm view openclaw@latest version` — if it's > 2026.4.29, install it and verify the gateway starts without `workspace:^` errors. Check: `grep -c "workspace" ~/.openclaw/plugin-runtime-deps/openclaw-*/pnpm-lock.yaml` should return 0.

---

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

### `op` hangs system-wide after macOS security update re-quarantines binary (2026-06-04)

**Status:** resolved
**Symptom:** `op --version` hangs indefinitely from any context (SSH, LaunchAgent, GUI session). Process appears at 32 bytes RSS and never progresses. Gateway crash-loops; Carnie goes completely offline.
**Error:** No error — process hangs silently at pre-execution stage
**Affects:** Carnie Mac Mini after macOS automatic security content update (mobileassetd/installd) ran at 06:06am 2026-06-04 re-quarantined the op binary with `com.apple.quarantine: 0181` flag

**Mechanism:** macOS security content updates (XProtect/MRT, pushed via mobileassetd) can re-quarantine third-party binaries. When the quarantine flag is set, GateKeeper (syspolicyd) must validate the binary before it can run. Validation requires an OCSP check against `ocsp.apple.com` to verify AgileBits' Developer ID certificate. On Carnie's Mac Mini, the OCSP TLS handshake starts but never completes (Apple's OCSP server responds to TCP/TLS connect but the cert verification stalls). GateKeeper then holds the process indefinitely at 32 bytes RSS — before `_dyld_start` ever executes — waiting for OCSP to respond. The process appears "running" in `ps` but is effectively frozen.

Confirmed root cause: `xattr -l /opt/homebrew/Caskroom/1password-cli/2.34.0/op` showed `com.apple.quarantine: 0181`. `curl -v --max-time 5 https://ocsp.apple.com/` connected but TLS verification stalled. Running op from `/tmp` with `xattr -c` cleared worked immediately.

**Fix:**
```bash
# Set OCSP to soft-fail (allow execution when OCSP server is unreachable)
sudo defaults write com.apple.security OCSPStyle SoftFail

# Remove quarantine from op binary and symlink
xattr -d com.apple.quarantine /opt/homebrew/Caskroom/1password-cli/2.34.0/op
xattr -c /opt/homebrew/bin/op

# Unlock the login keychain (needed post-cold-boot for op daemon to auth)
security unlock-keychain -p <login_password> ~/Library/Keychains/login.keychain-db

# Restart gateway
launchctl kickstart -k gui/501/ai.openclaw.gateway
```

The `OCSPStyle SoftFail` setting persists across reboots. Future security updates may re-quarantine the binary; if op starts hanging again, re-run `xattr -d` on the binary.

**Obsolescence signal:** If Apple's OCSP TLS verification resumes working from Carnie's network (`curl -v --max-time 5 https://ocsp.apple.com/` completes the handshake and returns HTTP 200), the soft-fail setting can be reverted: `sudo defaults delete com.apple.security OCSPStyle`.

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

### `openclaw gateway install` wipes full openclaw.json on reboot recovery (2026-05-02)

**Status:** active
**Symptom:** After a power cycle or reboot where the LaunchAgent is missing, running `openclaw gateway install` to recover the service wipes the entire `openclaw.json` — all channel configs (Slack, Telegram), plugin settings, model config, and secrets.providers are replaced with a minimal skeleton
**Error:** No error — silent data loss; gateway starts but with no channels configured
**Affects:** Mac Mini after any reboot where the LaunchAgent isn't auto-loaded (first boot after hardware move, macOS updates, etc.)

**Mechanism:** `openclaw gateway install` generates a new `openclaw.json` from scratch using only the current binary's defaults. It does not merge with the existing config. The command also sets `gateway.mode=remote` and `gateway.mode=local` separately, further overwriting the existing config.

**Recovery:** Restore channels manually from 1Password:
```bash
# Verify you're on the Mac Mini first: hostname should show Minhs-Mac-mini
# Slack
SLACK_BOT=$(op item get hpg6tisjyfv5amkdsruu7h3vuq --fields credential --reveal)
SLACK_APP=$(op item get 6mgrctwqe6z5rhysnlezghh7yi --fields credential --reveal)
TELEGRAM=$(op item get ljzuudkkw65jtw5tabqtpuhn7e --fields credential --reveal)
HONCHO=$(op item get b54fesn6l7bb4myvifb2txhvlu --vault Global --fields credential --reveal)
openclaw config set channels.slack.botToken "$SLACK_BOT"
openclaw config set channels.slack.appToken "$SLACK_APP"
openclaw config set channels.telegram.botToken "$TELEGRAM"
openclaw config set plugins.entries.openclaw-honcho.apiKey "$HONCHO"
openclaw config set gateway.mode local
openclaw config set gateway.bind loopback
openclaw config set gateway.tailscale.mode serve
openclaw config set gateway.tls.enabled false
openclaw config set gateway.remote.url '"wss://minhs-mac-mini.tailcc8211.ts.net"'
launchctl kickstart -k gui/501/ai.openclaw.gateway
```
Also restore Slack channel IDs (from architecture/openclaw/carnie/mac-mini.md § Channels) and any other plugin config.

**Prevention:** Snapshot `~/.openclaw/openclaw.json` to the ehoy-data repo or a 1Password secure note after any config change. Do NOT use `openclaw gateway install` as a first recovery step — check `launchctl bootstrap gui/501 ~/Library/LaunchAgents/ai.openclaw.gateway.plist` first.

**Obsolescence signal:** If `openclaw gateway install` gains a `--preserve-config` flag or merges rather than overwrites.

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
