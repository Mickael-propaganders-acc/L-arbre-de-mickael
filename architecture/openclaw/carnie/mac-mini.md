# Carnie on Mac Mini — Operations Reference

*Last verified: 2026-05-19*

Carnie's primary host since 2026-03-29. Always-on Mac Mini at Minh's residence (SF).

> **[CUSTOM]** This machine runs extensive custom configs (disabled daemons, LaunchAgents, pmset, Chrome blocklist, usage export scripts). See [../../custom-scripts-and-crons.md](../../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

For the cold GCP fallback, see `vps.md` (this directory).
For shared infrastructure, see `../shared-infra.md` (reference map to all infra docs).
For troubleshooting, see `troubleshooting.md` (this directory).

---

## Connection Details

| Property | Value |
|----------|-------|
| Device | Mac Mini M4 |
| OS | macOS 15.6 (arm64) |
| Tailscale hostname | `minhs-mac-mini` |
| Tailscale IP | `100.67.86.52` |
| Local hostname | `Minhs-Mac-mini.local` |
| User | `minh` |
| OpenClaw | v2026.5.18 |
| Gateway port | `18789` |
| Gateway bind | `lan` (all interfaces) |
| Gateway auth | `token` (TLS enabled, self-signed cert) |
| Service type | **Standalone gateway** |
| Service manager | LaunchAgent (`ai.openclaw.gateway`) |
| Model | `hud/claude-opus-4-7` (via HUD inference) |
| Fallbacks | `hud-openai/kimi-k2.5`, `anthropic/claude-opus-4-7`, `moonshot/kimi-k2.5` |
| GitHub repo | `menhguin/carnie-the-carnifex` (private) |
| Telegram bot | `@carnifex_ehoy_bot` |
| Slack workspace | ehoy (menhguin) — see `../slack.md` for channel IDs |

---

## SSH Access

**From MacBook (Claude Code):**
```bash
ssh minhs-mac-mini  # Uses ~/.ssh/config alias (added 2026-03-29)
# or: ssh carnie-mac-mini
```

**Direct via Tailscale:**
```bash
ssh minh@100.67.86.52
```

**SSH Config (on MacBook `~/.ssh/config`):**
```
Host minhs-mac-mini carnie-mac-mini
    HostName 100.67.86.52
    User minh
    IdentityFile ~/.ssh/google_compute_engine
```

**From Carnie VPS:**
```bash
ssh minh@100.67.86.52  # Key already in authorized_keys
```

**All verified SSH paths:**
- Carnie VPS → Mac Mini ✅ (2026-03-29)
- MacBook → Mac Mini ✅ (2026-03-29, Claude Code debugging)
- VPS → MacBook ✅ (2026-03-29, existing)
- Mac Mini → Carnie VPS ✅ (2026-03-29)
- Mac Mini → MacBook Pro ✅ (2026-03-29) — `ssh minh@100.87.135.53`

**Mac Mini → VPS:** Username is `minh1228_gmail_com` (GCP OS Login), not `minh`:
```bash
ssh minh1228_gmail_com@100.108.250.64  # from Mac Mini
```

---

## Always-On Configuration

Mac Mini is configured to stay awake 24/7 and auto-recover from power outages.

**[CUSTOM]** pmset configured for always-on headless operation — sleep disabled, auto-restart on power failure, no standby. Not default macOS power settings.

**pmset settings (verified 2026-03-29):**
```
sleep 0          # Never sleep
disksleep 0      # Disk stays awake
displaysleep 0   # Display stays on
autorestart 1    # Auto-restart after power failure
standby 0        # No deep standby
```

**Boot chain:** Power on → auto-login (minh) → Tailscale connects → OpenClaw gateway starts (LaunchAgent `ai.openclaw.gateway`, `RunAtLoad: true`, `KeepAlive: true`) → Slack socket mode connects → Carnie online (~60-90s)

---

## Energy & Process Optimisation

*Last verified: 2026-04-04*

Headless server doesn't need desktop services. These optimisations free ~3+ GB of RAM.

### Disabled macOS Daemons (via `sudo launchctl disable`)

**[CUSTOM]** 29 macOS daemons disabled for headless server optimization. Saves ~1.6 GB RAM by killing Siri, Photos analysis, Safari sync, Apple Intelligence, accessibility agents, etc. Not default macOS — must be re-enabled if desktop use is needed.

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

**To re-enable any daemon:** `sudo launchctl enable gui/$(id -u)/com.apple.<service>`

### Chrome — Extensions Blocked via Policy

**[CUSTOM]** Chrome extensions blocked via managed preference (`ExtensionInstallBlocklist`). Device-local policy — prevents extension installs entirely. Chrome stays running only for `bird` CLI cookie access.

Chrome extensions disabled at device level (no sync propagation):
```bash
defaults write com.google.Chrome ExtensionInstallBlocklist -array "*"
```
**To undo:** `defaults delete com.google.Chrome ExtensionInstallBlocklist`

Also launch with lean flags after restart: `~/bin/chrome-lean` wrapper available.

Chrome stays running for `bird` CLI cookie access (Twitter/X auth reads Chrome's SQLite cookie DB). Tabs can be closed — cookies persist on disk.

### Quit Slack Desktop

Slack desktop app is unnecessary — Carnie connects via bot token (socket mode), not through the desktop app. Quit after setup/debugging sessions. Saves ~500 MB.

### Spotlight Indexing Disabled

**[CUSTOM]** Spotlight permanently disabled on all volumes. Headless server uses `grep`/`find` instead.

```bash
sudo mdutil -a -i off
```
Permanently disables Spotlight on all volumes. Carnie uses `grep`/`find` for file search. Saves ~600 MB RAM + CPU.

### Home Assistant — Native Core (no Docker/Colima)

**[CUSTOM]** HA runs as native Python Core via LaunchAgent (`org.homeassistant.core`) — migrated from Docker/Colima to save 3.7 GB. Custom venv install, not a standard HA install method.

Migrated from Docker container (3.8 GB VM overhead) to native Python Core (318 MB). Zero feature loss — was already running Container install which has same capabilities as Core.

- Venv: `~/homeassistant/` (Python 3.14 — manually `pip install aioesphomeapi` required, see HA Known Issues)
- Config: `~/.homeassistant/`
- LaunchAgent: `org.homeassistant.core` (KeepAlive + RunAtLoad)
- API: `http://localhost:8123` (also `http://192.168.0.47:8123` LAN, `http://100.67.86.52:8123` tailnet)
- Token: in `~/.config/home-assistant/config.json`
- Recorder retention: 100 years (`purge_keep_days: 36500` + `auto_purge: false`) — changed 2026-05-17 from the 10-day default after a 31-day silent purge incident
- Backup crons: `com.carnie.ha-daily-backup` (04:00 SGT, full snapshot) + `com.carnie.ha-location-archive` (02:00 SGT, GPS JSONL)
- Ehoy-data push cron: `com.carnie.hourly-data-sync` (:15 every hour) — commits + pushes `raw/home-assistant/` + `raw/oura/daily/` with **per-source fail-isolation** so one broken source doesn't block the others. Counterpart to Behemoth's `com.ehoy.hourly-usage-export` (:55) which handles Chrome/app-usage/screen-state from the MBP. Each machine pushes what it owns.

See [`architecture/home-assistant.md`](../../home-assistant.md) for the full HA architecture, sensor inventory, Known Issues postmortems, and LTS configuration.

**Colima deleted entirely.** Reinstall with `brew install colima && colima start` if Docker is ever needed again.

**[CUSTOM] [STALE]** The old Colima LaunchAgent plist may still exist as a disabled/orphan file. Colima itself is fully deleted — if a stale plist is found, it can be safely removed.

### Finder — Quit

**[CUSTOM]** Finder quit menu enabled via `defaults write` — not default macOS behavior. Headless server uses CLI-only file access.

```bash
defaults write com.apple.finder QuitMenuItem -bool true
```
Finder quit on headless server. CLI-only file access. Saves ~70 MB.

### 1Password — On-Demand Only

Killed. Carnie launches 1Password on-demand when reading secrets, then quits. Saves ~380 MB.

### Disk Cleanup

Deleted: Colima VM images (3.2 GB), Chrome/pip/SiriTTS/node-gyp/GeoServices caches, pnpm store pruned (78k unused files). ~10 GB total freed.

### TCC (Privacy Prompts)

macOS prompts for folder access once per binary. After initial approval, works headless. If Node is upgraded via Homebrew, new binary triggers re-prompt — add `/opt/homebrew/bin/node` to Full Disk Access in System Settings while screen is connected to avoid this.

### Auto Software Updates Disabled

**[CUSTOM]** macOS auto software updates disabled to prevent surprise reboots on always-on headless server.

```bash
sudo softwareupdate --schedule off
```
Prevents surprise reboots (critical for remote/headless operation, especially during travel).

### Results (2026-04-04)

| Action | RAM saved |
|--------|-----------|
| Killed 29 macOS daemons | ~1.6 GB |
| Chrome: disabled extensions, closed tabs | ~1.7 GB |
| HA: Docker/Colima → native Python | ~3.7 GB |
| Spotlight disabled | ~600 MB |
| 1Password on-demand | ~380 MB |
| Quit Slack desktop + Finder | ~570 MB |
| **Total RAM** | **~8.5 GB** |
| **Disk freed** | **~11 GB** |

---

## Gateway Management

### [CUSTOM] Group/channel reply visibility (2026-05-10)

**Status:** active
**Symptom:** Carnie appears silent in `#carnie-the-carnifex` after running tools — the reply existed but never hit Slack.
**Affects:** Carnie on OpenClaw releases where `messages.groupChat.visibleReplies` defaults to `"message_tool"`.

**Mechanism:** OpenClaw `messages.groupChat.visibleReplies` defaults to `"message_tool"` as of release [#73046](https://github.com/openclaw/openclaw/issues/73046). Under that default, normal final assistant replies in group/channel sessions render only in the agent's own session UI; visible channel output requires explicit `message(action=send)`. This caused Carnie to appear silent in `#carnie-the-carnifex` after running tools — the reply existed but never hit Slack.

**Workaround:** `~/.openclaw/openclaw.json` sets `messages.groupChat.visibleReplies: "automatic"` to restore legacy auto-posting. Carnie talks to a single human in dedicated channels, so the lurk-by-default safety isn't useful here.

**Obsolescence signal:** If OpenClaw flips the default back to `"automatic"` (CHANGELOG mentions it as a deliberate policy change with `doctor` warnings, so unlikely soon), the override becomes a no-op and can be removed. Verify by deleting the key, restarting the gateway, sending a test reply from a tools-using turn, and checking Slack.

```bash
# Local (on Mac Mini itself)
openclaw status
openclaw gateway status

# Remote (from MacBook via SSH)
ssh minhs-mac-mini 'openclaw status'
ssh minhs-mac-mini 'openclaw gateway status'
ssh minhs-mac-mini '/opt/homebrew/bin/openclaw gateway restart'

# View logs
tail -50 ~/.openclaw/logs/gateway.log       # stdout
tail -50 ~/.openclaw/logs/gateway.err.log   # stderr
# or: tail -50 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log

# LaunchAgent management
launchctl list | grep openclaw
launchctl kickstart -k gui/501/ai.openclaw.gateway  # force restart
```

---

## Channels

**Slack (ehoy workspace):** See `../slack.md` for full channel list and IDs.

Key channels:
| Channel | ID | Purpose |
|---------|-----|---------|
| `#main` | `C08HLS8N831` | Deep work, task management |
| `#random` | `C08HLS8QML7` | Quick questions, catch-all |
| `#carnie-the-carnifex` | `C0ABMV03NJF` | Carnie debugging & config |
| `#automations` | `C0ACD2BU01X` | Cron jobs, scheduled notifications |

**Telegram:** `@carnifex_ehoy_bot` — Minh's personal DM channel.

---

## Cron Jobs

Cron jobs originally seeded from the VPS via `scp` of `jobs.json` on 2026-03-29 (initial set ~37 jobs). The active set has churned since then via the weekly-claudesday security sweep + ongoing additions; current jobs live in `~/.openclaw/cron/jobs.json` and are the source of truth.

See the canonical entry for the `openclaw cron list` RPC probe issue in [Known Issues & Gotchas #1](#1-openclaw-cron-list--openclaw-status-rpc-probe-fails-intermittent-2026-03-29) below.

**Key recurring crons:**
- `weekly-update-openclaw-clawhub` — Sundays 10:00 AM PT (Claudesday)
- `daily-review` — midnight PT
- `Monthly: Finance review` — 1st of month 6:00 PM PT

---

## Workspace

| What | Path |
|------|------|
| OpenClaw workspace | `~/.openclaw/workspace/` |
| ehoy repo (nested git) | `~/local/ehoy/` |
| ehoy-data repo | `~/local/ehoy-data/` |
| Config | `~/.openclaw/openclaw.json` |
| Cron jobs | `~/.openclaw/cron/jobs.json` |
| GitHub bot auth | `~/.openclaw/workspace/extensions/github-bot-auth/` |
| Logs (gateway) | `~/.openclaw/logs/gateway.log` |

---

## Plugins

| Plugin | Status |
|--------|--------|
| `openclaw-honcho` | ✅ v1.2.1, loaded and working |
| `exa` | ✅ Configured |

---

## Mac-Exclusive Tools

Tools available on Mac Mini that weren't possible on the VPS:

| Tool | Purpose | Auth | Notes |
|------|---------|------|-------|
| **Peekaboo** 3.0.0-beta3 | Screen capture + UI automation | ✅ Screen Recording + Accessibility granted | `peekaboo image`, `peekaboo list` |
| **spogo** | Spotify playback control | ✅ Chrome cookies decrypted → `~/Library/Application Support/spogo/cookies/default.json` | `spogo status`, `spogo play/pause/next` |
| **bird** (read-only) | Twitter/X read access | ✅ Chrome cookies (auto) | Use `bird-readonly` wrapper — blocks write ops. Logged in as @menhguin |
| **birdclaw** | Local Twitter cache + web UI | ✅ Via bird | `~/Projects/birdclaw`, `pnpm cli` commands |
| **gcloud** | GCP management | ✅ `minh1228@gmail.com` | Manage VPS fallback instances |
| **osascript** | Apple Notes, Shortcuts, native macOS | ✅ Built-in | No extra install needed |
| **Chrome** | Browser automation via Peekaboo | ✅ Installed, logged into Spotify + Twitter + Google | `open -a "Google Chrome" <url>` then peekaboo screenshot |

**Cookie decryption (Chrome on macOS):** Chrome cookies are AES-CBC encrypted using a Keychain key ("Chrome Safe Storage"). Decryption works via Python (`pycryptodome` + `hashlib.pbkdf2_hmac`). Spogo's built-in `sweetcookie` can't access the Keychain from a LaunchAgent context — manual decryption is the workaround. See setup history for the exact Python script.

---

## Setup History

Migrated 2026-03-29 from GCP VPS (`carnie-the-carnifex`, us-central1-a).

| Date | Event |
|------|-------|
| 2026-01-17 | Original Carnie created on GCP VPS |
| 2026-03-29 | **Migrated to Mac Mini** — VPS gateway stopped, Mac Mini gateway started |
| 2026-03-29 | SSH paths verified (VPS→Mini, MacBook→Mini, VPS→MacBook) |
| 2026-03-29 | LaunchAgent installed with RunAtLoad + KeepAlive |
| 2026-03-29 | Stale supermemory plugin config cleaned |
| 2026-03-29 | VPS downsized to e2-micro (free tier, $0/mo) |
| 2026-03-29 | Peekaboo installed, Screen Recording + Accessibility granted |
| 2026-03-29 | spogo (Spotify) installed and auth'd via Chrome cookie decryption |
| 2026-03-29 | bird CLI installed (read-only wrapper), birdclaw cloned |
| 2026-03-29 | gcloud SDK installed and auth'd |
| 2026-03-29 | gh CLI auth'd as menhguin |
| 2026-03-29 | 6 tz-switch crons deleted (Mac Mini uses system timezone) |

**Key setup decisions:**
- Gateway bind `lan` (accessible from all Tailscale nodes + local CLI works)
- TLS enabled (self-signed cert auto-generated)
- Config SCP'd from VPS (API keys, channel tokens — not in git)
- Cron jobs SCP'd separately (`jobs.json`)
- Workspace cloned fresh from GitHub, ehoy + ehoy-data as nested repos
- Symlinks: `TOOLS.md → ehoy/.claude/claude.md`, `SOUL.md → ehoy/SOUL.md`, `USER.md → ehoy/USER.md`

---

## Connected Node Hosts

The Mac Mini gateway currently has one registered node host:

| Node | Tailscale IP | Status | Capabilities |
|------|-------------|--------|--------------|
| Minh-Macbook-Pro-Behemoth | `100.87.135.53` | paired · connected | browser, system |

**MacBook (Behemoth) config:**
- Node LaunchAgent: `~/Library/LaunchAgents/ai.openclaw.node.plist`
- plist args: `node run --host minhs-mac-mini.tailcc8211.ts.net --port 443 --tls` (Tailscale Serve since 2026-04-14 — see `../../tailscale.md`)
- `~/.openclaw/identity/device-auth.json` has **two tokens**: `node` (for the daemon) and `operator` (for the CLI)
- `paired.json` on Mac Mini has `approvedScopes: []`, `roles: [node, operator]`

**Verify the node is connected:**
```bash
# On MacBook:
openclaw nodes status          # shows Known/Paired/Connected count + table
# NOT: openclaw nodes list — that shows pairing-request state, not live connections
```

**Restart the node:**
```bash
openclaw node restart          # on MacBook
```

---

## Known Issues & Gotchas

### 1. `openclaw cron list` / `openclaw status` RPC probe fails (intermittent) (2026-03-29)

**Status:** active
**Symptom:** CLI management commands get "pairing required" or "unreachable" when run locally on Mac Mini
**Error:** `Gateway pairing approval required` or connection timeout
**Affects:** Mac Mini when gateway bind reverts to tailnet after updates

**Mechanism:** Gateway bind=tailnet means the CLI's RPC probe hits the tailnet address (`100.67.86.52`) instead of loopback. The CLI token is scoped for localhost, causing auth mismatch.

**Workaround:** Currently resolved with `bind=lan`. Run CLI commands from the MacBook via the operator token instead. For cron list: read `~/.openclaw/cron/jobs.json` directly.

**Obsolescence signal:** Run `openclaw cron list` locally on Mac Mini. If it returns the cron list without errors, this workaround can be removed.

---

### 2. `openclaw nodes list` shows `Paired: 0` even when nodes are connected (2026-03-29)

**Status:** active
**Symptom:** `nodes list` shows no paired devices despite active node connections
**Affects:** All hosts

**Mechanism:** `nodes list` queries the pairing-request protocol (pending approvals + registered devices), not the live WebSocket state. `nodes status` checks the actual connection state. The two commands answer different questions — one is about pairing registration, the other is about active connections.

**Workaround:** Use `openclaw nodes status` to see live connections.

**Obsolescence signal:** If `nodes list` and `nodes status` begin showing consistent results, this entry can be removed.

---

### 3. CLI and node daemon are separately paired (2026-03-29)

**Status:** active
**Symptom:** `openclaw status` shows "Gateway pairing approval required" even though node is connected
**Error:** `Gateway pairing approval required`
**Affects:** Fresh installs or re-paired nodes

**Mechanism:** The node LaunchAgent process (`clientId: node-host, role: node`) and the CLI tool (`clientId: cli, role: operator`) are two distinct device registrations on the gateway, even though they share the same `deviceId`. Both need tokens in `device-auth.json`. On a fresh pairing, only the node token exists.

**Workaround:** Run `openclaw status` (it submits the CLI pairing request), then approve it on the gateway with `openclaw devices approve --latest` (or via Node.js REPL if the CLI can't reach the gateway).

**Obsolescence signal:** If OpenClaw merges node and operator roles into a single registration, this entry can be removed.

---

### 4. Slack `missing_scope` on channel resolve (2026-03-29)

**Status:** active
**Symptom:** Channel resolve fails during Slack initialization
**Affects:** All hosts

**Mechanism:** The Slack app token lacks the `channels:read` scope needed to resolve channel names to IDs. Socket mode still works because it uses pre-configured channel IDs from `openclaw.json`.

**Workaround:** None needed — channels are configured by ID in `openclaw.json`, so name resolution failure is non-critical.

**Obsolescence signal:** If Slack socket mode stops working or channel configuration changes to use names instead of IDs, re-evaluate. If `channels:read` scope is added to the bot token, this entry can be removed.

---

### 5. Tailscale CLI version mismatch (2026-03-29)

**Status:** active
**Symptom:** Warning about client vs daemon version mismatch
**Affects:** Mac Mini

**Mechanism:** Client v1.96.4 vs tailscaled v1.94.2 — usually from partial update or Homebrew vs system daemon version drift.

**Workaround:** Functional despite warning. Update tailscaled when convenient via `sudo tailscale update` or system update.

**Obsolescence signal:** Run `tailscale version`. If versions match, this entry can be removed.

---

### 6. Homebrew PATH in SSH (2026-03-29)

**Status:** resolved
**Symptom:** Commands fail with "not found" over SSH
**Affects:** Mac Mini

**Mechanism:** SSH non-interactive shells don't load `.zshrc`, so Homebrew's `bin` directory isn't in PATH.

**Workaround:** Fixed via `.zshenv` sourcing `brew shellenv`. If commands fail with "not found" over SSH, check `.zshenv` exists.

**Obsolescence signal:** N/A — fix is durable.

---

### 7. Dual gateway conflict (2026-03-29)

**Status:** active
**Symptom:** Slack bot appears offline or messages duplicating
**Affects:** Any time both Mac Mini and VPS gateways run simultaneously

**Mechanism:** Both gateways use the same Slack bot token. Discord will kick the previous connection when a new one connects, causing flapping.

**Workaround:** Never run both Mac Mini and VPS gateways simultaneously. See `vps.md` for failover protocol.

**Obsolescence signal:** If separate bot tokens are configured for each gateway, this entry can be removed.

---

### 8. Auto-update disabled (2026-03-29)

**Status:** active by design (replaced by weekly propose-and-approve flow 2026-05-13)
**Symptom:** Manual updates required — `openclaw update` does not run unattended.
**Affects:** Mac Mini

**Mechanism:** Auto-update was disabled (`update.auto.enabled: false`) on 2026-03-29 during migration stabilization. The original obsolescence signal (re-evaluate ~2026-04-29 and re-enable if stable) is **superseded** — the May 13 2026 Mini Shai-Hulud / @mistralai/mistralai supply-chain incident changed the cost-benefit calculation. See `../shared-infra.md` § Supply Chain Security for the full context. Auto-update is now permanently replaced by the weekly-claudesday propose-and-approve flow (`crons/weekly-claudesday.md` Phase 2 security sweep → Phase 3 proposal → Phase 4 Slack approval).

**Workaround:** Manual updates via `openclaw update` or `npm i -g openclaw@latest`, gated through the weekly approval flow.

**Obsolescence signal:** This entry is obsolete only if (a) the weekly propose-and-approve flow is replaced with a different security model, or (b) OpenClaw ships first-party lockfile/dependency-pinning that makes silent floats impossible. Don't re-enable raw auto-update without an equivalent supply-chain guard.

---

### 9. `gateway.bind` reverts after update/install (2026-03-29)

Canonical entry lives in [`../carnie/troubleshooting.md` — `gateway.bind` reverts after update](./troubleshooting.md#gatewaybind-reverts-after-update-2026-03-29) (includes Error field). Same mechanism, same workaround.

**Quick reference:** Gateway binds to `127.0.0.1` after `openclaw update` or `openclaw gateway install` because both regenerate `openclaw.json` with `gateway.bind: auto`, which resolves to loopback. After any update on Mac Mini: `ssh minhs-mac-mini 'openclaw config set gateway.bind lan && openclaw gateway start'`.

### 10. Slack plugin silently missing after update to v2026.5.18 (2026-05-19)

**Status:** active
**Symptom:** After `openclaw update` to v2026.5.18, gateway starts with reduced plugin set (e.g. only `exa, openclaw-honcho, telegram` — no Slack). No error log; Slack channel just doesn't appear in `openclaw channels list`, Slack stops responding entirely.
**Affects:** Any host that updates *to* v2026.5.18 (and likely 2026.5.x onward where Slack is externalized).

**Mechanism:** v2026.5.18 *externalized the Slack plugin* — it's no longer bundled in the OpenClaw npm package. The update strips the old bundled copy without auto-installing the externalized replacement, so the gateway boots with Slack absent. No fatal error because Slack is technically optional.

**Workaround:** Run `openclaw doctor --fix`. Doctor detects the missing-but-configured Slack plugin and reinstalls it from the trusted catalog. After fix, `openclaw channels list` shows `Slack default: installed, configured, enabled` and socket mode reconnects.

**Also after this update:** Behemoth (MacBook node) needs `openclaw node update` separately — same protocol-version mismatch pattern as past major updates (`node v2026.5.7, expected protocol v4`).

**Obsolescence signal:** If a future OpenClaw release auto-runs `doctor --fix` (or equivalent plugin reconciliation) after `openclaw update` completes, or if Slack returns to bundled distribution, this entry can be removed.

---

## Backup & Failover

**Daily backup:** Workspace changes are pushed to GitHub via `git-as-bot` after every commit. GitHub is always current.

**Failover to GCP VPS:** See `vps.md` → Fallback Activation Protocol. Key steps: `git pull` on VPS → `systemctl start openclaw` → verify channels → ensure Mac Mini gateway is STOPPED.

**⚠️ Only ONE instance should have the gateway running** — Slack token conflict if both are active.
