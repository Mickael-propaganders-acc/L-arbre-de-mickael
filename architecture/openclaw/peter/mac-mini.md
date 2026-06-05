# Peter on Mac Mini — Operations Reference

*Last verified: 2026-05-10*

Peter's primary host since 2026-02-22. Always-on Mac Mini at HUD office.

> **[CUSTOM]** This machine runs custom configs (disabled daemons, Chrome blocklist, multi-org credential helper, group-chat reply override). See [../../custom-scripts-and-crons.md](../../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

For the cold GCP fallback, see `vps.md` (this directory).
For shared infrastructure, see `../shared-infra.md` (reference map to all infra docs).
For troubleshooting, see `troubleshooting.md` (this directory).

---

## Connection Details

| Property | Value |
|----------|-------|
| Device | Mac Mini M4 |
| OS | macOS 15.5 (arm64) |
| RAM | 24GB |
| Tailscale hostname | `peters-mac-mini` |
| Tailscale IP | `100.108.83.55` |
| Local hostname | `Peters-Mac-mini.local` |
| User | `peterbot` |
| OpenClaw | v2026.5.7 |
| Gateway port | `18789` |
| Gateway bind | `loopback` (127.0.0.1) |
| Gateway auth | `token` (loopback-only) |
| Service type | **Standalone gateway** (migrated from node 2026-03-23) |
| Service manager | LaunchAgent (`ai.openclaw.gateway`) |
| Model | `hud/claude-opus-4-6` (via HUD inference) |
| Model fallbacks | `anthropic/claude-opus-4-6`, `moonshot/kimi-k2.5` |
| GitHub repo | `hud-evals/peter-bot` (private) |

---

## SSH Access

**From Carnie:**
```bash
ssh peter-mac  # Uses ~/.ssh/config alias
```

**Direct via Tailscale:**
```bash
ssh peterbot@100.108.83.55
```

**SSH Config (`~/.ssh/config` on Carnie):**
```
Host peter-mac
    HostName 100.108.83.55
    User peterbot
    IdentityFile ~/.ssh/id_ed25519
    StrictHostKeyChecking accept-new
```

**Adding SSH keys to Mac Mini:**
```bash
# On the Mac Mini terminal:
mkdir -p ~/.ssh && chmod 700 ~/.ssh
echo "your-public-key" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

---

## Slack Configuration

| Property | Value |
|----------|-------|
| Slack User ID (HUD) | `U0AEAGB58R5` |
| Slack App ID (HUD) | `A0ADWAEJT8W` |
| Connection | Socket Mode |

**Channels (HUD workspace):**

| Channel | ID | requireMention |
|---------|-----|----------------|
| `#peter-chat` | `C0ADW3R47LN` | ❌ No |
| `#recruiting-admin` | `C08LETZ1C93` | ✅ Yes |
| `#standup` | `C0AJ1L0RWFL` | ✅ Yes |
| `#office` | `C08P7EN92AD` | ✅ Yes |

---

## Energy & Process Optimisation

*Last verified: 2026-04-04*

Headless server doesn't need desktop services. These optimisations free ~4+ GB of RAM.

### Disabled macOS Daemons (via `sudo launchctl disable`)

**[CUSTOM]** 29+ macOS daemons disabled for headless server optimization (same set as Carnie). Saves ~2 GB RAM by killing Siri, Photos analysis, Safari sync, Apple Intelligence, accessibility agents, etc.

Run once — persists across reboots:
```bash
sudo launchctl disable gui/$(id -u)/com.apple.mediaanalysisd && \
sudo launchctl disable gui/$(id -u)/com.apple.photoanalysisd && \
sudo launchctl disable gui/$(id -u)/com.apple.photolibraryd && \
sudo launchctl disable gui/$(id -u)/com.apple.intelligence.knowledgeconstructiond && \
sudo launchctl disable gui/$(id -u)/com.apple.siriinferenced && \
sudo launchctl disable gui/$(id -u)/com.apple.siriknowledged && \
sudo launchctl disable gui/$(id -u)/com.apple.suggestd && \
sudo launchctl disable gui/$(id -u)/com.apple.assistantd && \
sudo launchctl disable gui/$(id -u)/com.apple.assistant_cdmd && \
sudo launchctl disable gui/$(id -u)/com.apple.Siri.agent && \
sudo launchctl disable gui/$(id -u)/com.apple.nbagent && \
sudo launchctl disable gui/$(id -u)/com.apple.avatarsd && \
sudo launchctl disable gui/$(id -u)/com.apple.askpermissiond && \
sudo launchctl disable gui/$(id -u)/com.apple.appstoreagent && \
sudo launchctl disable gui/$(id -u)/com.apple.betaenrollmentagent && \
sudo launchctl disable gui/$(id -u)/com.apple.SafariBookmarksSyncAgent && \
sudo launchctl disable gui/$(id -u)/com.apple.Safari.PasswordBreachAgent && \
sudo launchctl disable gui/$(id -u)/com.apple.SafariNotificationAgent && \
sudo launchctl disable gui/$(id -u)/com.apple.Safari.History && \
sudo launchctl disable gui/$(id -u)/com.apple.appplaceholdersyncd && \
sudo launchctl disable gui/$(id -u)/com.apple.GameController.gamecontrolleragentd && \
sudo launchctl disable gui/$(id -u)/com.apple.CloudPhotosConfiguration && \
sudo launchctl disable gui/$(id -u)/com.apple.ap.promotedcontentd && \
sudo launchctl disable gui/$(id -u)/com.apple.amsengagementd && \
sudo launchctl disable gui/$(id -u)/com.apple.amsondevicestoraged && \
sudo launchctl disable gui/$(id -u)/com.apple.businessservicesd && \
sudo launchctl disable gui/$(id -u)/com.apple.accessibility.heard && \
sudo launchctl disable gui/$(id -u)/com.apple.accessibility.AccessibilityVisualsAgent && \
sudo launchctl disable gui/$(id -u)/com.apple.MobileAccessoryUpdater.fudHelperAgent
```

**Kept running:** Screen Time (iCloud sync), Maps syncd (favourites sync), Apple Music agents, Call History sync.

### Chrome — Extensions Blocked via Policy

**[CUSTOM]** Chrome extensions blocked via managed preference (`ExtensionInstallBlocklist`). Same as Carnie — device-local policy, prevents all extension installs.

```bash
defaults write com.google.Chrome ExtensionInstallBlocklist -array "*"
```
Device-local, no sync propagation. **To undo:** `defaults delete com.google.Chrome ExtensionInstallBlocklist`

### Slack Desktop — Quit

Peter connects via bot token (socket mode), not through Slack desktop. Desktop app unnecessary. Killed 2026-04-04.

### Spotlight Indexing Disabled

Needs `sudo` on Peter's terminal:
```bash
sudo mdutil -a -i off
```

### Finder — Quit

**[CUSTOM]** Finder quit menu enabled via `defaults write` — same as Carnie. Not default macOS behavior.

```bash
defaults write com.apple.finder QuitMenuItem -bool true
```

### 1Password — On-Demand Only

Killed. Launch on-demand when reading secrets.

### Disk Cleanup

Deleted: Colima/Docker leftovers, Chrome/pip/SiriTTS/node-gyp/GeoServices caches, Homebrew cleanup, pnpm store pruned.

### Auto Software Updates

Needs `sudo` on Peter's terminal:
```bash
sudo softwareupdate --schedule off
```

### Results (2026-04-04)

| Action | Saved |
|--------|-------|
| Killed 30+ macOS daemons | ~2 GB RAM |
| Slack desktop quit | ~1.8 GB RAM |
| Chrome extensions blocked | ~200 MB RAM |
| 1Password + Finder + Spotlight killed | ~500 MB RAM |
| Disk cleanup (caches, Colima, pnpm) | ~1.3 GB disk |
| **Total RAM** | **~4.5 GB** |

⚠️ **Still needs `sudo` paste on Peter's terminal** for launchctl disable + mdutil + softwareupdate schedule off.

---

## Always-On Configuration

Mac Mini is configured to stay awake 24/7 and auto-recover from power outages.

**pmset settings (verified 2026-02-23):**
```
sleep 0          # Never sleep
disksleep 0      # Disk stays awake
displaysleep 0   # Display stays on
womp 1           # Wake on network access
autorestart 1    # Auto-restart after power failure
standby 0        # No deep standby
tcpkeepalive 1   # Keep network connections alive
```

**Boot chain:** Power on → auto-login (peterbot) → Tailscale connects → OpenClaw gateway starts (LaunchAgent `ai.openclaw.gateway`) → Slack socket mode connects → Peter online (~60-90 sec)

**Prerequisites for auto-recovery:**
- Auto-login enabled (System Settings → Users & Groups → peterbot)
- FileVault OFF
- Tailscale set to launch at login
- OpenClaw LaunchAgent installed

---

## Gateway Management

### [CUSTOM] Group/channel reply visibility (2026-05-10)

**Status:** active
**Symptom:** Peter appears silent in shared channels after running tools — the reply existed but never hit Slack.
**Affects:** Peter on OpenClaw releases where `messages.groupChat.visibleReplies` defaults to `"message_tool"`.

**Mechanism:** OpenClaw `messages.groupChat.visibleReplies` defaults to `"message_tool"` as of release [#73046](https://github.com/openclaw/openclaw/issues/73046). Under that default, normal final assistant replies in group/channel sessions render only in the agent's own session UI; visible channel output requires explicit `message(action=send)`. Same upstream change that affected Carnie.

**Workaround:** `/Users/peterbot/.openclaw/openclaw.json` sets `messages.groupChat.visibleReplies: "automatic"` to restore legacy auto-posting. Applied alongside Carnie even though Peter sometimes operates in multi-human channels — Minh's call, the friction of forgetting to call `message(action=send)` outweighed the lurk-by-default safety. Revisit if Peter starts over-replying in `#nepenthes` or similar shared rooms.

**Obsolescence signal:** If OpenClaw flips the default back to `"automatic"`, the override becomes a no-op and can be removed. Verify the same way as Carnie: delete the key, restart the gateway, send a test reply from a tools-using turn.

```bash
# Check status (from Carnie via SSH)
ssh peter-mac 'openclaw status'
ssh peter-mac 'openclaw gateway status'

# View logs
ssh peter-mac 'openclaw logs --follow'
# Or: ssh peter-mac 'tail -50 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log'

# Restart
ssh peter-mac 'openclaw gateway restart'

# Check LaunchAgent
ssh peter-mac 'launchctl list | grep openclaw'
```

---

## Cron Jobs

**Query live** — Carnie can SSH in and check:
```bash
ssh peter-mac '/opt/homebrew/bin/openclaw cron list'
```

Convention: all recurring crons should use `America/Los_Angeles` timezone (auto-handles DST).

---

## Skills & Integrations

**Query live** — skills and integrations change frequently. Check directly:
```bash
ssh peter-mac 'ls ~/.openclaw/workspace/skills/'
ssh peter-mac '/opt/homebrew/bin/openclaw status'
```

**Workflow skills** (default behaviors triggered by Jay's instructions):
- `lead-sourcing` — Research → create in Ashby at "New Lead"
- `lead-outreach` — Confirm with Jay → send email → move to "Reached Out"

**Convention:** Workflow skills describe default flows. API `-custom` skills are low-level wrappers — building blocks, not entry points.

---

## Setup History

Migrated 2026-02-22 from GCP VPS. Full playbook: `tasks/task-files/00000416-openclaw-mac-mini-migration.md`.

| Date | Event |
|------|-------|
| 2026-02-06 | Created on GCP VM (peter-bot-hud, us-west1-a) |
| 2026-02-22 | Mac Mini setup started (peterbot user, OpenClaw installed) |
| 2026-02-23 | **Migrated to Mac Mini** — GCP VPS gateway stopped + disabled |
| 2026-02-23 | Always-on configured, auto-login enabled, boot chain verified |
| 2026-03-23 | **Migrated from node → standalone gateway** — was running as `openclaw-node` connecting to Carnie's gateway; converted to independent `openclaw-gateway` with own Slack socket connection |

**Key setup decisions:**
- Gateway auth mode `token` (loopback-only, low risk)
- Stale identity/devices cleared before first start (`rm -rf ~/.openclaw/devices ~/.openclaw/identity`)
- Workspace cloned fresh from GitHub (not copied from VPS)
- Config SCP'd from VPS (has API keys/tokens not in git)
- Cron jobs SCP'd separately (`~/.openclaw/cron/jobs.json`)

### Node → Gateway Migration (2026-03-23)

**Why:** Peter was running as `openclaw-node` connecting to Carnie's VPS gateway (`wss://100.108.250.64:18789`). After auto-update to v2026.3.22, TLS validation tightened and Peter's node could no longer connect — `self-signed certificate` error in a loop. The self-signed gateway cert wasn't in macOS's CA store, and the old `NODE_TLS_REJECT_UNAUTHORIZED=0` workaround was removed in newer versions.

**What changed:**
1. Stopped `ai.openclaw.node` LaunchAgent
2. Backed up config (`openclaw.json.pre-gateway-migration`)
3. Updated `openclaw.json`: removed tailscale node config, enabled TLS, added `allowFrom: ["*"]` for Slack DM policy
4. Disabled old node plist → `ai.openclaw.node.plist.disabled`
5. Installed gateway service via `openclaw gateway install` (creates proper plist)
6. Started gateway — Slack socket mode connected, health probe OK

**Result:** Peter is now fully independent — own gateway, own Slack connection, no dependency on Carnie's VPS. Carnie still has SSH access via Tailscale for troubleshooting.

**Prerequisites installed via Homebrew:**
- Node.js 25 (was 22, updated via brew), Tailscale, Git, GitHub CLI
- SSH enabled: System Settings → General → Sharing → Remote Login ON
- Default browser: Chrome (for OAuth flows)
- `.zshenv` sources brew shellenv (fixes PATH for non-interactive SSH sessions — added 2026-03-22)

---

## Backup & Failover

**Daily backup to GCP:**
- Workspace git push (automated or via daily review cron)
- Periodic SCP of `openclaw.json` + `cron/jobs.json` to GCP VPS

**Failover to GCP:** See `vps.md` → Failover Protocol.

**⚠️ Only ONE instance should have the gateway running** — Slack token conflict if both are active.

---

## Auto-Update

**Current status:** Replaced by the weekly propose-and-approve flow (since 2026-05-13). Same supply-chain rationale as Carnie — see `../carnie/mac-mini.md` § Known Issues entry #8 and `../shared-infra.md` § Supply Chain Security for the May 13 2026 Mini Shai-Hulud / @mistralai/mistralai context. Raw `update.auto.enabled: true` should not be re-enabled without an equivalent guard.

**Verify current state:** `ssh peter-mac 'cat ~/.openclaw/openclaw.json | python3 -c "import sys,json; print(json.dumps(json.load(sys.stdin).get(\"update\",{}), indent=2))"'`.

**Earlier history (pre-supply-chain-incident, retained for context):**
- 2026-02-24: Auto-update killed gateway, launchd didn't restart (bootout without bootstrap — OpenClaw #14161, #26904). Required manual reboot.
- 2026-03-04: Re-enabled after bugs reportedly fixed. Plist regenerated with `KeepAlive: true`, `ThrottleInterval: 1`.
- Disabled again at some point between 2026-03-04 and 2026-03-22 (unclear when/why — most likely auto-disabled after another bad update, but not logged at the time).
- 2026-03-22: Re-enabled with `gateway install --force` for latest plist settings.
- 2026-05-13: Superseded by weekly-claudesday propose-and-approve flow.

**If auto-update kills the gateway:** SSH in from Carnie (`ssh peter-mac`) and run `openclaw gateway restart`. If that fails, `launchctl bootstrap gui/501 ~/Library/LaunchAgents/ai.openclaw.gateway.plist`.

**Why it works here but not on Carnie VPS:** Peter's npm global dir (`/opt/homebrew/lib/node_modules/openclaw`) is owned by `peterbot` (Homebrew install). Carnie's VPS has it owned by `root` (installed via `sudo npm i -g`), so auto-update can't write. See `../carnie/vps.md` for the fix.

---

## Known Issues & Gotchas

### Device pairing demands after restart (2026-02-22)

**Status:** active
**Symptom:** Gateway starts demanding device pairing after restart, blocking all connections.
**Affects:** Peter Mac Mini after gateway restart or power cycle.
**Mechanism:** OpenClaw's identity/device store can become stale after restarts, causing the gateway to treat the local machine as an unknown device requiring pairing.
**Workaround:** Set `gateway.auth.mode = "none"`, clear `~/.openclaw/devices` + `~/.openclaw/identity`, restart gateway. See migration task #416.
**Obsolescence signal:** If OpenClaw ships a persistent identity mechanism that survives restarts cleanly, test: restart gateway 3x and verify no pairing prompts appear.

---

### Smart quotes from Slack breaking commands (2026-02-22)

**Status:** active
**Symptom:** Copy-pasting commands from Slack renders `"` as `\u201c` / `\u201d` (smart quotes), causing shell syntax errors.
**Affects:** All Slack-based command sharing.
**Mechanism:** Slack's rich text editor auto-converts straight quotes to typographic (smart) quotes on paste. These are invalid in shell contexts.
**Workaround:** Always use single quotes when posting commands in Slack chat. Or manually replace smart quotes after pasting.
**Obsolescence signal:** If Slack adds a "code paste" mode that preserves straight quotes, or OpenClaw adds a command sanitizer, this may resolve.

---

### SSH key setup for GCP VMs (2026-02-22)

**Status:** active
**Symptom:** `Permission denied (publickey)` when trying to SSH from Mac Mini to GCP VPS.
**Affects:** Peter Mac Mini → GCP VPS SSH connections.
**Mechanism:** GCP VMs only allow pubkey auth. The Mac Mini's SSH key must be explicitly added to the GCP VM's `authorized_keys`. There's no password fallback.
**Workaround:** Use an already-authenticated machine (like Carnie) as bridge to add the Mac Mini's public key to GCP.
**Obsolescence signal:** If GCP adds OS Login with Tailscale identity or a similar zero-config SSH mechanism, this manual step becomes unnecessary.

---

### TLS on Mac Mini (informational) (2026-03-23)

**Status:** active
**Symptom:** N/A — informational entry, not a bug.
**Affects:** Peter Mac Mini gateway configuration.
**Mechanism:** Gateway has TLS enabled but binds to loopback only. No remote node connections are needed — Carnie accesses Peter via Tailscale SSH, not the gateway WebSocket. This means TLS is effectively redundant but harmless.
**Workaround:** No action needed. TLS can remain enabled.
**Obsolescence signal:** If Peter ever needs remote node connections (non-loopback), TLS config would need review. Otherwise this is a non-issue.

---

### Homebrew PATH missing in SSH sessions (2026-03-22)

**Status:** resolved (fixed 2026-03-22)
**Symptom:** Commands like `openclaw`, `node`, `gh` fail with "command not found" when run over SSH.
**Error:** `zsh: command not found: openclaw`
**Affects:** Peter Mac Mini — any command run via `ssh peter-mac '<command>'`.
**Mechanism:** Homebrew installs to `/opt/homebrew/bin` which isn't in macOS's default SSH PATH. Non-interactive SSH sessions don't source `.zshrc`, only `.zshenv`.
**Workaround:** Ensure `~/.zshenv` exists and sources `eval "$(/opt/homebrew/bin/brew shellenv)"`. Added 2026-03-22.
**Obsolescence signal:** Fixed. If `.zshenv` is accidentally deleted or overwritten, symptom will recur. Verify: `ssh peter-mac 'which openclaw'` should return `/opt/homebrew/bin/openclaw`.
