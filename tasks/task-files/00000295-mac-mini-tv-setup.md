# Mac Mini + TV Physical Setup Checklist
**Parent task:** #295 (Mac Migration + Campaigns Architecture)
**Related:** #401 (local tools), #402 (Oregon migration), #413 (subagent limits)
**Created:** 2026-02-21
**Status:** IN PROGRESS

---

## Hardware Context
- **Mac Mini:** Visible on shelf, plugged into power (USB-C), ports facing right
- **TV:** Samsung, mounted above shelf unit
- **MacBook:** On Tailscale as `macbook-pro-2` (100.87.135.53), active
- **Mac Mini:** NOT yet on Tailscale or any network

## Complete Setup Steps (replicable for Peter or future machines)

### Phase 1: Physical Setup (MANUAL — needs hands on machine)
- [x] **Connect monitor** — HDMI cable from Mac Mini → external monitor (Dell monitor used; Samsung TV deferred)
  - Mac Mini M4 has 1x HDMI + 3x Thunderbolt/USB-C. Any port works with adapter.
  - ⚠️ MacBooks can NOT be used as displays (output only, no video input)
- [x] **Connect mouse** — USB or Bluetooth
- [x] **Connect keyboard** — USB or Bluetooth (needed for initial setup wizard)
  - Workaround if no keyboard: install Cursor IDE on the Mini for its built-in terminal, use mouse + on-screen keyboard for initial navigation
- [x] **Power on Mac Mini** — Button on back, bottom-right when facing ports

### Phase 2: macOS Initial Setup (MANUAL — on-screen wizard)
- [x] Language / Region
- [x] Connect to WiFi (house/office network)
- [x] Apple ID sign-in
  - ⚠️ For Peter: Jay must decide which Apple ID (personal? shared HUD? none?)
- [x] Create user account — username: `minh` (for Carnie setup)
  - ⚠️ For Peter: decide username convention (`peter`? `hud`? `minh1`?)
- [x] Enable Location Services (for timezone)
- [x] Skip/defer: Siri, Screen Time, analytics
- [x] macOS version confirmed: 15.6 Sequoia, Apple M4, 24GB RAM, 460GB SSD

### Phase 3: Essential App Downloads (MANUAL — from Mac Mini screen)
- [x] **Chrome** — `https://google.com/chrome` (download + install .dmg)
- [x] **Slack** — `https://slack.com/downloads/mac` or App Store
- [x] **Cursor** — `https://cursor.sh` (used as terminal workaround when no keyboard)
  - Not strictly required if you have a physical keyboard — just use Terminal.app
- [x] **1Password** — App Store or `https://1password.com/downloads/mac`
  - Sign in to your 1Password account
  - Settings → Developer → **"Integrate with 1Password CLI"** → ON
  - This enables `op` CLI commands without password prompts

### Phase 4: Network & Remote Access (MANUAL — System Settings)
- [x] **Install Tailscale** — `https://tailscale.com/download/mac` or App Store
  - Sign in with same Tailscale account
  - Carnie's Mac Mini: `minhs-mac-mini` at `100.67.86.52`
- [x] **Enable Remote Login (SSH)** — System Settings → General → Sharing → Remote Login ON
- [x] **Enable sharing services** (for headless operation):
  - ✅ Remote Login (SSH) — primary remote access
  - ✅ Screen Sharing (VNC) — GUI access when needed
  - ✅ Remote Management — full remote control
  - ✅ Remote Apple Events — automation
  - ✅ File Sharing — if needed
  - ⚠️ macOS may lock you out after repeated failed VNC password attempts (~15 min cooldown)
- [x] **Add agent's SSH key** — on the Mac Mini terminal:
  ```bash
  mkdir -p ~/.ssh && chmod 700 ~/.ssh
  echo "AGENT_SSH_PUBLIC_KEY_HERE" >> ~/.ssh/authorized_keys
  chmod 600 ~/.ssh/authorized_keys
  ```
  - Carnie's key: `ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIG056quDiYkEG9pEVLVUNtsztIPEFqD2Y+HJApp8Ruqa`
  - Verify: agent should be able to `ssh minh@TAILSCALE_IP`

### Phase 5: CLI Tools (can be done via SSH after Phase 4)
- [x] **Homebrew** — `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
  - ⚠️ Requires sudo (password prompt) — must be done on the machine or with TTY
  - Add to PATH: `echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile && source ~/.zprofile`
- [x] **1Password CLI** — `brew install 1password-cli`
  - Verify: `op whoami` (requires desktop app unlocked)
  - Verify vault access: `op vault list`
- [x] **Node.js** — `brew install node` (v25.6.1 installed)
- [x] **gog (Google OAuth CLI)** — `brew install steipete/tap/gogcli`
  - Credentials + encrypted keyring copied from VPS
  - Verified: can read minh1228@gmail.com email
- [ ] **OpenClaw** — `npm install -g openclaw`
- [ ] **mcporter** — `npm install -g mcporter` (MCP bridge)
- [ ] **QMD** — `npm install -g @tobilu/qmd` (local memory embeddings)
- [ ] **steipete tools** (#401) — `brew install steipete/tap/remindctl steipete/tap/summarize steipete/tap/peekaboo`

### Phase 6: OpenClaw Configuration (agent can do via SSH)
- [ ] Clone workspace: `git clone https://github.com/menhguin/carnie-the-carnifex.git ~/.openclaw/workspace`
- [ ] Clone ehoy: `cd ~/.openclaw/workspace && git clone https://github.com/menhguin/ehoy.git`
- [ ] Build `openclaw.json` — pull secrets from 1Password (see env var section below)
- [ ] Install supermemory plugin: `mkdir -p ~/.openclaw/extensions && cd ~/.openclaw/extensions && npm install openclaw-supermemory`
- [ ] Copy agent auth configs from VPS (`~/.openclaw/agents/main/agent/`)
- [ ] `openclaw gateway start`
- [ ] Recreate all cron jobs (27 for Carnie, 2 for Peter)

### Phase 7: TV as Secondary Display (optional, ongoing)
- [ ] Cable management
- [ ] Display arrangement in System Settings → Displays
- [ ] Decide: TV as primary or extended display

---

## Troubleshooting Notes

**Can't use MacBook as display for Mini:**
MacBooks have video OUTPUT only, not input. USB-C between two Macs = data transfer / Target Disk Mode only.

**Headless setup (no display at all):**
Possible but painful. Mac Mini needs initial macOS setup wizard completed with a display first. After Phase 3 (Screen Sharing enabled), TV is optional.

**If no HDMI cable:**
- Check if one came in the Mac Mini box
- Any USB-C to HDMI adapter/cable works with the Thunderbolt ports
- Worst case: buy one (Amazon same-day or nearby store)

---

## Progress

### 2026-02-21 11:23
**Status:** Starting physical setup
**Blocker:** Need HDMI cable connected + keyboard/mouse for first boot
**Notes:** Mac Mini visible on shelf, powered. Samsung TV above. Minh attempted USB-C MacBook→Mini but that won't work as display. TV is "hard to troubleshoot" — need to identify specific issue (remote? input? power?).

### 2026-02-21 14:56
**Status:** SSH ACCESS ACHIEVED 🦀
**Problem:** No keyboard for Mini, VNC password auth failing
**Solution:** Connected Mini to Dell monitor via HDMI, installed Cursor for terminal access, installed Tailscale + added SSH key
**Specs confirmed:** macOS 15.6 Sequoia, Apple M4, 24GB RAM, 460GB SSD (409GB free)
**Tailscale IP:** 100.67.86.52 (minhs-mac-mini)
**SSH:** `ssh minh@100.67.86.52` (key-based auth working)

### 2026-02-21 15:04–21:50 — Carnie Workspace Cleanup (pre-migration)
**Status:** CLEANUP COMPLETE ✅
**Thread:** Slack #main `1771715092.285519`

Cleaned up carnie-the-carnifex repo to ready it for migration. Summary of changes:

**Deleted (stale/dead):**
- `.clawdhub/` — old lockfile (renamed to .clawhub long ago)
- `hud-preserved/` — 2 old Python scripts, not needed
- `personal-finance/` — migrated to ehoy (see below)
- `tasks/todo.csv` — stale fork, all IDs already in ehoy (with different content due to ID collision)
- `tasks/TASK-backfill-carnie-history.md` — migrated to ehoy
- `tools/` — `api-key-resolver.sh` moved to `scripts/`
- `backup.log` — just "script not found" errors
- `.pi/` — empty directory
- `mac-openclaw-config.json` — stale Feb 10 config (gitignored, had old API keys)
- `.config/moltbook/` — dead project credentials, moved to `archive/`

**Migrated to ehoy:**
- `personal-finance/*.md` (4 files) → `ehoy/Obsidian Vault/Personal/admin/personal-finance/migrated-from-carnie/` (with dedup notes)
- `scratchpad/tasks/00000413_mac-setup-hack-session.md` → `ehoy/scratchpad/tasks/`
- `tasks/TASK-backfill-carnie-history.md` → `ehoy/scratchpad/tasks/`

**Consolidated within carnie:**
- `tools/api-key-resolver.sh` → `scripts/api-key-resolver.sh`

**Kept as-is:**
- `ehoy/`, `memory/`, `skills/`, `scripts/`, `archive/`, `deep-research/`, `scratchpad/`, `canvas/`
- `.clawhub/`, `.openclaw/`, `.learnings/`, `reminders.md`
- `hud-automations/`, `hud-resend-emails/`, `hud-rfp-liveweb/`, `peter-bot/` (work stuff)
- Core config: `AGENTS.md`, `SOUL.md`, `USER.md`, `IDENTITY.md`, `TOOLS.md`, `HEARTBEAT.md`

**New ehoy tasks created:**
- #417: Clean out `.claude/reference` directory (due Mar 1)
- #418: Mac Mini migration — sync secrets to 1Password + document config (due Feb 25)

**Reminder set:** Feb 24 10am PST — continue/finalise Mac Mini setup in Oregon

### Next steps (for Feb 24–25 in Oregon)

**Carnie VPS → Mac Mini migration:**
1. Install 1Password CLI on Mac Mini (`brew install 1password-cli`)
2. Store all Carnie VPS env vars in 1Password (many already there from task #303, need to add: ATTIO, RESEND, BRAVE, GEMINI, HUD, GOG, SIXTYFOUR, SUPERMEMORY, SLACK tokens)
3. On Mac Mini: install OpenClaw (`npm install -g openclaw`)
4. Clone carnie-the-carnifex repo as workspace
5. Configure `openclaw.json` — pull secrets from 1Password via `op read`
6. Export + recreate cron jobs (`openclaw cron list` on VPS → recreate on Mini)
7. Test: Slack connectivity, sub-agents, cron delivery, node access
8. Update documentation: bifurcate carnie docs into carnie-local (Mac Mini) vs carnie-vps references
9. Once confirmed working: shut down VPS Carnie

**Replicable for peter-bot** — same 1Password-based secret sync pattern

---

## Migration Inventory (audited 2026-02-21 22:28 PST)

### ✅ Already on Mac Mini
- Homebrew v5.0.14
- 1Password CLI v2.32.1 (desktop integration working, all vaults accessible)
- Node v25.6.1
- gog v0.11.0 (credentials + encrypted keyring copied from VPS, email access confirmed)
- git, python3, curl (macOS built-in)
- Tailscale (SSH working at 100.67.86.52)

### 🔧 Still need to install on Mac Mini
- **OpenClaw** (`npm install -g openclaw`)
- **mcporter** (`npm install -g mcporter`) — MCP bridge
- **QMD** (`npm install -g @tobilu/qmd`) — local memory embeddings
- **openclaw-supermemory** plugin (in `~/.openclaw/extensions/`)

### 📋 Config to migrate

**`openclaw.json`** — the big one. Contains:
- `env` block: 15 API keys/tokens (all now in 1Password ✅)
- `models.providers`: HUD (primary, free), Anthropic (fallback), Moonshot, HUD-OpenAI
- `agents.defaults`: model=hud/claude-opus-4-6, fallbacks, timezone, concurrency
- `channels.slack`: socket mode, bot/app/user tokens, 9 allowed channels, replyToMode=all
- `channels.telegram`: enabled, botToken, dmPolicy=allowlist, allowFrom=[505689832]
- `gateway`: local mode, bind=tailnet, TLS enabled, auth token, node config
- `plugins`: openclaw-supermemory with apiKey, autoRecall/autoCapture, custom containers
- `messages.ackReactionScope`: group-mentions

**Agent config** (`~/.openclaw/agents/main/agent/`):
- `auth-profiles.json` — Slack auth profiles
- `auth.json` — agent auth config
- `models.json` — model overrides

### ⏰ Cron jobs to recreate (27 total)
**Recurring (3):**
- `daily-review` — `0 16 * * *` UTC (8am PST) → isolated
- `weekly-update-openclaw` — `0 10 * * 0` America/Los_Angeles → isolated
- `task-301-slack-screenshot` — `0 4 1 3 *` UTC → main
- `task-302-dbs-credit-card` — `0 4 10 2 *` UTC → main

**One-shot reminders/tasks (23):**
- Various reminders (Dr. Ho ADHD, yabai SIP, Oregon move, etc.)
- Timezone switches (Rio, SFO→PDT, Singapore, Seoul, SF)
- Task deadlines (#295, #402, #403, #406, #412)

### 📂 Workspace (git repos — just clone)
- `carnie-the-carnifex` → `~/.openclaw/workspace/` (already clean)
- `ehoy` → `~/.openclaw/workspace/ehoy/` (nested repo)

### 🔑 Env vars: VPS has them in `openclaw.json` env block
On Mac Mini, can populate from 1Password:
```bash
# Example: build env block from 1Password reads
op read "op://Personal/Anthropic API/credential"        # ANTHROPIC_API_KEY
op read "op://Work/Attio API/password"                   # ATTIO_API_KEY
op read "op://Work/Resend API Key (Full Access)/password" # RESEND_API_KEY
op read "op://Personal/Brave API/password"               # BRAVE_API_KEY
op read "op://Personal/Exa API/credential"               # EXA_API_KEY
op read "op://Personal/Gemini API/password"              # GEMINI_API_KEY
op read "op://Work/HUD API Key/credential"               # HUD_API_KEY + OPENAI_API_KEY
op read "op://Personal/GOG Keyring .../password"         # GOG_KEYRING_PASSWORD
op read "op://Work/SixtyFour API/password"               # SIXTYFOUR_API_KEY
op read "op://Personal/Supermemory OpenClaw API/password" # SUPERMEMORY_OPENCLAW_API_KEY
op read "op://Personal/Carnie Slack Bot Token .../password" # SLACK_BOT_TOKEN
op read "op://Personal/Carnie Slack User Token .../password" # SLACK_USER_TOKEN
op read "op://Personal/Carnie Slack App Token .../password" # SLACK_APP_TOKEN
```

### What does NOT need migrating
- Session history (192 sessions) — starts fresh on Mac Mini
- `clawdbot.json` — legacy config from old name
- `update-check.json` — auto-generated

---

## Peter Bot Migration Checklist

**Source:** GCP VM `peter-bot` (`34.168.152.228` / `100.82.177.30`)
**Target:** Peter's Mac Mini (`Peters-Mac-mini.local` / `100.108.83.55`)
**User:** `peterbot`
**Repo:** `hud-evals/peter-bot` (Jay's org)
**Status:** ✅ MIGRATED (2026-02-23)

### Install steps — COMPLETED
- [x] Separate user `peterbot` on Peter's Mac Mini
- [x] `npm install -g openclaw` (v2026.2.22-2)
- [x] Workspace + config cloned/copied from GCP VPS
- [x] `openclaw.json` configured with all env vars (9 keys: ANTHROPIC, ATTIO, BRAVE, SIXTYFOUR, RESEND, HUD, ASHBY, FIREFLIES + _BRAVE_NOTE)
- [x] Slack channel (socket mode) connected — HUD workspace
- [x] Gateway running as LaunchAgent (auto-starts on login)
- [x] 2 cron jobs active:
  - `797d3cae` — Peter Daily Review 6am PST (`0 14 * * *` UTC)
  - `888992fa` — Peter Daily Review 6pm PST (`0 2 * * *` UTC)
  - Both using `ehoy/.claude/skills/daily-review/SKILL.md`

### Verification checklist — COMPLETED
- [x] `openclaw status` — healthy, Slack OK (449ms deep probe)
- [x] Slack connectivity — Peter responding on HUD workspace
- [x] Cron jobs fire — both ran 2026-02-23, status `ok`
- [x] `openclaw cron list` — 2 daily reviews present, no duplicates
- [x] OpenClaw updated to latest (2026.2.22-2)

---

## Always-On Mac Mini Configuration (Replicable)

**Purpose:** Prevent Mac Mini from sleeping so agents run 24/7.

### pmset Settings (run with `sudo`)
```bash
sudo pmset -a sleep 0 disksleep 0 womp 1 autorestart 1 displaysleep 0
```

**What each setting does:**
| Setting | Value | Effect |
|---------|-------|--------|
| `sleep` | `0` | Never sleep |
| `disksleep` | `0` | Disk stays awake |
| `displaysleep` | `0` | Display stays on (set to `10` for display-off-but-awake) |
| `womp` | `1` | Wake on network access (Tailscale/SSH) |
| `autorestart` | `1` | Auto-restart after power failure |
| `standby` | `0` | Don't enter deep standby (may need to set separately) |
| `tcpkeepalive` | `1` | Keep network connections alive during sleep (default on) |
| `powernap` | `1` | Allow background tasks during sleep (default on, fine to leave) |

**Verify:** `pmset -g` — check all values match above.

**Peter's Mac Mini (verified 2026-02-23):** All settings confirmed correct. `sleep 0`, `disksleep 0`, `displaysleep 0`, `womp 1`, `autorestart 1`, `standby 0`, `tcpkeepalive 1`.

---

## SSH Key Management (Agent → Mac Mini)

### The Problem
Each OpenClaw instance generates its own SSH keypair tied to the machine it runs on. When an agent migrates to a new machine, the SSH key changes.

### Current Keys

**Carnie (GCP VPS — `100.108.250.64`):**
```
ssh-rsa AAAAB3NzaC1yc2EAAAADAQAB...QhKk= carnie
```
- Location: `~/.ssh/google_compute_engine.pub` on Carnie VPS
- Added to: Peter's Mac Mini (`/Users/peterbot/.ssh/authorized_keys`)

**Carnie (future Mac Mini — `100.67.86.52`):**
- Key: TBD — will be generated when OpenClaw is installed on Carnie's Mac Mini
- Action needed: After Carnie migration, `cat ~/.ssh/id_*.pub` on new Mac Mini, then add to Peter's `authorized_keys`

### SSH Config (on Carnie's machine)
```
Host peter-mac peters-mac-mini
    HostName 100.108.83.55
    User peterbot
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new
    ConnectTimeout 10
```
**Note:** `IdentityFile` will need updating after Carnie migration (new key path).

### Adding a New Key to a Mac Mini
```bash
# On the target Mac Mini:
mkdir -p ~/.ssh && chmod 700 ~/.ssh
echo 'NEW_PUBLIC_KEY_HERE' >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

### Troubleshooting SSH
- **"Too many authentication failures"** — SSH is trying multiple keys. Fix: use `-o IdentitiesOnly=yes -i <specific_key>`
- **"Permission denied"** — Key not in `authorized_keys`, or wrong username. Check `User` in SSH config matches actual macOS username.
- **"Connection timed out"** — Tailscale not running, or Mac Mini is sleeping/offline. Check `tailscale status` and `pmset -g`.
- **PATH issues over SSH** — macOS SSH doesn't source `.zprofile` for non-login shells. Fix: add `eval "$(/opt/homebrew/bin/brew shellenv)"` to `~/.zshrc` (not just `.zprofile`).

---

## GCP VPS Fallback Architecture

### Current State (2026-02-23)

**Peter GCP VPS (`peter-gcp-vps` / `100.82.177.30` / `34.168.152.228`):**
- **VM:** Running (e2-standard-2, ~$50/month if left on)
- **OpenClaw gateway:** Stopped + systemd autostart disabled
- **Tailscale:** Running (SSH reachable from Carnie)
- **Config/workspace:** Intact — identical to Mac Mini (same `openclaw.json`, same workspace)
- **Cron jobs:** Still defined in config but won't fire (gateway stopped)

### ⚠️ Billing: VM is still running!
The GCP VM is an `e2-standard-2` (~$50/month). OpenClaw is stopped but the VM itself is still billed.

**Options:**
1. **Stop the VM** (`gcloud compute instances stop peter-bot --zone=us-west1-a`) — $0/month for compute, small cost for disk. Can restart in ~30 seconds.
2. **Keep running** — $50/month but instant fallback (just `systemctl --user enable openclaw-gateway && openclaw gateway start`).
3. **Delete the VM** — $0/month, but need to recreate from scratch if needed.

**Recommendation:** Downsize to `e2-micro` (free tier) and keep running as warm standby.

**Downsize to free tier (requires VM stop/start):**
```bash
gcloud compute instances stop peter-bot --zone=us-west1-a
gcloud compute instances set-machine-type peter-bot --zone=us-west1-a --machine-type=e2-micro
gcloud compute instances start peter-bot --zone=us-west1-a
```
- `e2-micro`: 2 shared vCPU, 1GB RAM — free tier in `us-west1` ✅
- Peter's baseline usage with gateway off: ~272MB RAM — fits in 1GB
- With gateway running: ~400-500MB — tight but viable for emergency fallback
- GCP project: `peter-bot-hud`
- **Status as of 2026-02-23:** Still `e2-standard-2` (8GB, ~$50/month) — NEEDS DOWNSIZING

### Fallback Procedure (Mac Mini → GCP VPS)

**If Peter's Mac Mini goes offline:**
1. SSH into GCP VPS: `ssh peter` (from Carnie, or `ssh minh1@100.82.177.30`)
2. Re-enable gateway: `systemctl --user enable openclaw-gateway.service`
3. Start gateway: `openclaw gateway start`
4. Verify: `openclaw status` — Slack should reconnect within seconds
5. ⚠️ May hit "device token mismatch" — if so: `openclaw gateway restart` or check `~/.openclaw/identity/`

**If GCP VM is stopped:**
1. Start VM: `gcloud compute instances start peter-bot --zone=us-west1-a` (from any machine with gcloud CLI)
2. Wait ~30 seconds for boot
3. SSH in and start OpenClaw (steps above)

### SSH Access Matrix (Tailscale)

| From → To | Peter Mac Mini | Peter GCP VPS | Carnie GCP VPS |
|-----------|---------------|---------------|----------------|
| Carnie GCP VPS | `ssh peter-mac` (peterbot@100.108.83.55) ✅ | `ssh peter` (minh1@100.82.177.30) ✅ | localhost |
| Carnie Mac Mini (future) | TBD — needs new SSH key added | TBD — needs new SSH key added | TBD |
| Peter Mac Mini | localhost | Tailscale reachable (100.82.177.30) | Tailscale reachable |

**All machines on same Tailscale tailnet** (`minh1228@`). Any-to-any SSH works as long as keys are exchanged.

---

## Mac Mini Physical Move Checklist (Replicable)

**Purpose:** Ensure Mac Mini comes back online automatically after being unplugged, moved, and plugged into a new location/network.

### Pre-Move: Verify These Are Set (all confirmed on Peter's Mini 2026-02-23)

| # | Item | How to Check | How to Fix | Peter Status |
|---|------|-------------|-----------|-------------|
| 1 | **Auto-login enabled** | `defaults read /Library/Preferences/com.apple.loginwindow autoLoginUser` | System Settings → Users & Groups → Automatic login → select user | ✅ `peterbot` |
| 2 | **FileVault OFF** | `fdesetup status` | System Settings → Privacy & Security → FileVault → Turn Off (⚠️ auto-login requires FileVault off) | ✅ Off |
| 3 | **Sleep disabled** | `pmset -g \| grep sleep` should show `0` | `sudo pmset -a sleep 0 disksleep 0` | ✅ `sleep 0`, `disksleep 0` |
| 4 | **Auto-restart after power failure** | `pmset -g \| grep autorestart` should show `1` | `sudo pmset -a autorestart 1` | ✅ |
| 5 | **Wake on network** | `pmset -g \| grep womp` should show `1` | `sudo pmset -a womp 1` | ✅ |
| 6 | **Tailscale — launch at login** | Tailscale menu bar → Settings → "Launch Tailscale at login" checked | Enable in Tailscale Settings, or System Settings → General → Login Items → add Tailscale | ✅ |
| 7 | **Tailscale — allow incoming** | Tailscale Settings → "Allow incoming connections" checked | Enable in Tailscale Settings | ✅ |
| 8 | **OpenClaw LaunchAgent installed** | `launchctl list \| grep openclaw` | `openclaw gateway start` (installs LaunchAgent automatically) | ✅ pid 2439 |
| 9 | **SSH Remote Login enabled** | System Settings → General → Sharing → Remote Login = ON | Enable in System Settings | ✅ |
| 10 | **SSH authorized_keys has agent key** | `grep -c carnie ~/.ssh/authorized_keys` | Add key per SSH Key Management section above | ✅ 1 key |

### Expected Boot Chain (after power restore)
```
Power restored
  → autorestart kicks in (pmset)
  → macOS boots
  → Auto-login as peterbot (no password prompt)
  → LaunchAgents fire:
    → Tailscale connects to tailnet (gets IP, SSH reachable)
    → OpenClaw gateway starts (Slack reconnects, crons resume)
  → Peter is online (~60-90 seconds total)
```

### Post-Move Verification
- **T+2 min:** Ping Tailscale IP (`100.108.83.55`) — should respond once WiFi connects
- **T+5 min:** `ssh peter-mac "source ~/.zshrc; openclaw status"` — gateway running, Slack OK
- **T+10 min:** Check Slack — Peter should be responsive to @mentions
- **T+2 hours:** Verify no cron errors, Slack still connected
- **If it doesn't come back:** Physically check — is it at login screen? (auto-login failed) Is Tailscale icon in menu bar? (not connecting) Check WiFi connected?

### Network Considerations
- Mac Mini will auto-connect to **known WiFi networks** — if moving to a new location, you need to connect to the new WiFi once manually (before or after move)
- Ethernet is more reliable for always-on — if available at the new location, use it (Mac Mini has no ethernet port, but USB-C to Ethernet adapters work)
- Tailscale works across any network — IP stays the same (`100.108.83.55`) regardless of WiFi/location

### VPN On Demand (Tailscale setting)
- **Not needed** for always-on Mac Mini on a stable network
- Only useful if the Mini frequently switches networks or is on unreliable WiFi
- Leave disabled unless problems arise

---

## Progress

### 2026-02-23 12:15 PST — Peter Migration to Mac Mini COMPLETE
**Migrated by:** Carnie (remote via SSH from GCP VPS)

**What happened:**
1. Peter's Mac Mini was already 90% set up from Jay's migration session (2026-02-22)
   - OpenClaw installed, config copied, workspace cloned, crons created
   - BUT: SSH PATH broken (`.zshrc` didn't source brew), SSH user was `peterbot` not `minh1`
2. Carnie fixed SSH config (`User peterbot`), fixed PATH (added brew to `.zshrc`)
3. Updated OpenClaw to 2026.2.22-2, restarted gateway
4. Verified: Slack connected, both cron jobs ran successfully today
5. Stopped + disabled OpenClaw on GCP VPS (gateway stopped, systemd disabled)
6. Always-on pmset confirmed: `sleep 0`, `autorestart 1`, `womp 1`

**Remaining for Carnie migration (future):**
- [ ] Install OpenClaw on Carnie's Mac Mini (`100.67.86.52`, user `minh`)
- [ ] Generate new SSH keypair on Carnie's Mac Mini
- [ ] Add Carnie Mac Mini's public key to Peter's Mac Mini `authorized_keys`
- [ ] Update SSH config on Carnie Mac Mini (new key path)
- [ ] Stop/disable Carnie GCP VPS
- [ ] Decide on GCP VPS billing (stop VM to save $50/month)

### Documentation reconciliation (#420)
- [ ] Standardise README/setup docs pattern between Carnie and Peter
- [ ] Peter's README.md approach (single file, operational cheat sheet) → adopt for Carnie too?
- [ ] Reconcile carnie.md in ehoy/.claude/reference/ with carnie-the-carnifex workspace docs
- [ ] Move cron-specific content from Carnie's AGENTS.md → TOOLS.md
