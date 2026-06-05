# Task #557: Migrate Carnie from GCP VPS to Mac Mini

**Status:** ✅ Complete (2026-03-30)
**Priority:** High
**Based on:** Task #416 (Peter Mac Mini Migration Playbook)
**Related:** #418 (secrets → 1Password), #419 (memory file sync), #413 (bump subagent limit post-migration), #269 (machine reproducibility), #537 (birdclaw — blocked on this)

---

## Context

Carnie currently runs on a GCP `e2-standard-2` VPS (`carnie-the-carnifex`, `100.108.250.64`). Migrating to Minh's Mac Mini (`minhs-mac-mini`, `100.67.86.52`) for:

1. **Auto-update unblocked** — VPS has npm global dir owned by root, blocking auto-update. Mac Mini uses Homebrew (user-owned) so auto-update works natively.
2. **Better hardware** — Mac Mini M4 (24GB RAM, 460GB disk) vs VPS (7.8GB RAM, 30GB disk).
3. **Unified infrastructure** — Both agents on Mac Minis, GCP VPS becomes cold fallback.
4. **Unblocks downstream** — #537 (birdclaw), #413 (bump subagent limit), #401 (steipete tools) all depend on this.

---

## Current State (2026-03-29)

### Source: Carnie GCP VPS
| Property | Value |
|----------|-------|
| OpenClaw version | 2026.3.28 (current, auto-update working via pnpm) |
| OS | Linux 6.14.0-1021-gcp (x64) |
| Gateway bind | tailnet (`100.108.250.64:18789`) |
| Gateway auth | token |
| Channels | Slack (ehoy workspace) + Telegram (`@carnifex_ehoy_bot`) |
| Node connections | MacBook (`minh-macbook-pro-behemoth`) via WSS |
| Service manager | systemd (`openclaw.service`) |
| Plugins | Honcho memory |
| Memory | MEMORY.md, daily notes, architecture docs |
| Extensions | `openclaw-honcho` |

### Target: Minh's Mac Mini
| Property | Value |
|----------|-------|
| Tailscale hostname | `minhs-mac-mini` |
| Tailscale IP | `100.67.86.52` |
| Local hostname | `Minhs-Mac-mini.local` |
| User | `minh` |
| OS | macOS 15.6 (arm64) |
| RAM | 24GB |
| Disk | 460GB (375GB free) |
| SSH access | ✅ `minh@100.67.86.52` with `id_ed25519` key |
| Installed | Git 2.39.5 (Apple built-in), Tailscale (app) |
| NOT installed | Homebrew, Node.js, OpenClaw, gh CLI, 1Password CLI |

---

## Key Differences from Peter's Migration

| Factor | Peter | Carnie |
|--------|-------|--------|
| Gateway bind | Loopback only (no remote nodes) | Needs **tailnet** bind (MacBook node connects remotely) |
| TLS | Enabled but loopback only | Needs proper TLS for tailnet-exposed gateway |
| Node connections | None (standalone) | MacBook node must reconnect to new gateway IP |
| Channels | Slack only (HUD workspace) | Slack (ehoy) + Telegram |
| Gateway auth | `none` (loopback, safe) | Needs `token` auth (tailnet-exposed) |
| Plugins | None | Honcho memory plugin |
| Extensions | None | `openclaw-honcho` |
| Cron jobs | Few | Many (daily review, weekly updates, etc.) |
| Workspace repo | `hud-evals/peter-bot` | `menhguin/carnie-the-carnifex` |

---

## Migration Checklist

### Phase 0: Pre-Migration (on VPS, before touching Mac Mini)

- [ ] **0.1** Backup workspace to GitHub
  ```bash
  cd ~/.openclaw/workspace && git add -A && git commit -m "pre-migration backup $(date +%Y-%m-%d)" && git push
  ```
- [ ] **0.2** Export current config (sanitized snapshot)
  ```bash
  cat ~/.openclaw/openclaw.json | jq 'del(.env)' > /tmp/carnie-config-structure.json
  ```
- [ ] **0.3** List all cron jobs and save
  ```bash
  openclaw cron list > /tmp/carnie-crons-snapshot.txt
  cat ~/.openclaw/cron/jobs.json
  ```
- [ ] **0.4** List all extensions/plugins
  ```bash
  ls ~/.openclaw/extensions/
  openclaw status --deep
  ```
- [ ] **0.5** List env vars in config (for 1Password cross-ref — task #418)
  ```bash
  cat ~/.openclaw/openclaw.json | jq '.env | keys'
  ```
- [ ] **0.6** Snapshot MacBook node config (will need updating)
  ```bash
  ssh minh-macbook 'cat ~/.openclaw/node.json' 2>/dev/null
  ```

### Phase 1: Prerequisites on Mac Mini

- [ ] **1.1** Install Homebrew
  ```bash
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  ```
  Then add to PATH (follow Homebrew output).
  
- [ ] **1.2** Fix SSH PATH for non-interactive sessions (critical — learned from Peter)
  ```bash
  echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zshenv
  ```

- [ ] **1.3** Install core packages
  ```bash
  brew install node tailscale git gh
  ```
  *(Tailscale app already installed via Mac App Store — brew version adds CLI to PATH)*

- [ ] **1.4** Authenticate GitHub
  ```bash
  gh auth login  # HTTPS + browser flow
  gh auth setup-git
  ```

- [ ] **1.5** Enable SSH (should already be on — verify)
  System Settings → General → Sharing → Remote Login ON

- [ ] **1.6** Set Chrome as default browser (for OAuth flows)

### Phase 2: Install OpenClaw + Clone Workspace

- [ ] **2.1** Install OpenClaw
  ```bash
  npm install -g openclaw
  openclaw setup  # Interactive wizard
  ```

- [ ] **2.2** Clone workspace from GitHub
  ```bash
  rm -rf ~/.openclaw/workspace
  git clone https://github.com/menhguin/carnie-the-carnifex.git ~/.openclaw/workspace
  ```

- [ ] **2.3** Copy config from VPS (has API keys/tokens not in git)
  ```bash
  # From Mac Mini:
  scp minh1228_gmail_com@100.108.250.64:~/.openclaw/openclaw.json ~/.openclaw/openclaw.json
  ```
  *(May need to add Mac Mini's SSH key to VPS authorized_keys first — use Carnie VPS as bridge)*

- [ ] **2.4** Fix workspace path in config
  ```bash
  sed -i '' 's|/home/minh1228_gmail_com/.openclaw/workspace|/Users/minh/.openclaw/workspace|g' ~/.openclaw/openclaw.json
  ```

- [ ] **2.5** Copy cron jobs
  ```bash
  mkdir -p ~/.openclaw/cron
  scp minh1228_gmail_com@100.108.250.64:~/.openclaw/cron/jobs.json ~/.openclaw/cron/jobs.json
  ```

- [ ] **2.6** Install extensions
  ```bash
  openclaw plugins install @honcho-ai/openclaw-honcho
  ```

### Phase 3: Configure Gateway (⚠️ This is where Carnie differs from Peter)

- [ ] **3.1** Set gateway bind to **tailnet** (NOT loopback — MacBook node needs remote access)
  ```bash
  openclaw config set gateway.bind tailnet
  ```

- [ ] **3.2** Set gateway auth mode to `token` (tailnet-exposed, needs auth)
  ```bash
  openclaw config set gateway.auth.mode token
  # Note: token value should carry over from VPS config copy
  ```

- [ ] **3.3** Enable TLS (required for non-loopback)
  ```bash
  openclaw config set gateway.tls.enabled true
  # Self-signed cert will auto-generate
  ```

- [ ] **3.4** Set `dangerouslyAllowHostHeaderOriginFallback` if needed (non-loopback bind)
  ```bash
  openclaw config set gateway.controlUi.dangerouslyAllowHostHeaderOriginFallback true
  ```

- [ ] **3.5** Clear stale identity/devices (prevents pairing hell — lesson from Peter)
  ```bash
  rm -rf ~/.openclaw/devices ~/.openclaw/identity
  ```

- [ ] **3.6** Set exec-approvals (for Carnie's own headless execution)
  ```bash
  cat > ~/.openclaw/exec-approvals.json << 'EOF'
  {
    "version": 1,
    "defaults": { "security": "full", "ask": "off" }
  }
  EOF
  ```

### Phase 4: Start Gateway + Verify

- [ ] **4.1** Install LaunchAgent
  ```bash
  openclaw gateway install
  ```

- [ ] **4.2** Start gateway
  ```bash
  openclaw gateway start
  ```

- [ ] **4.3** Verify gateway
  ```bash
  openclaw status
  openclaw gateway status
  launchctl list | grep openclaw
  ```

- [ ] **4.4** Verify Slack connection (send test message in #carnie-the-carnifex)

- [ ] **4.5** Verify Telegram connection (send test message to @carnifex_ehoy_bot)

- [ ] **4.6** Verify cron jobs
  ```bash
  openclaw cron list
  ```

- [ ] **4.7** Verify Honcho memory plugin loaded
  ```bash
  openclaw status  # Should show "Memory: enabled (plugin openclaw-honcho)"
  ```

### Phase 5: Reconnect MacBook Node

- [ ] **5.1** Get Mac Mini's new gateway TLS fingerprint
  ```bash
  # On Mac Mini:
  openclaw gateway fingerprint  # or check cert
  ```

- [ ] **5.2** Update MacBook node config to point at Mac Mini
  ```bash
  # On MacBook (via SSH from Mac Mini or in person):
  # Edit ~/.openclaw/node.json — change gateway host from 100.108.250.64 → 100.67.86.52
  ```
  New `node.json`:
  ```json
  {
    "version": 1,
    "nodeId": "ce3aeb1d-8997-4c43-8a37-b7dbcd3c31fe",
    "displayName": "Minh-Macbook-Pro-Behemoth",
    "gateway": {
      "host": "100.67.86.52",
      "port": 18789,
      "tls": true
    }
  }
  ```

- [ ] **5.3** Ensure MacBook LaunchAgent has `NODE_TLS_REJECT_UNAUTHORIZED=0` (self-signed cert)
  Check plist `EnvironmentVariables` block.

- [ ] **5.4** Restart MacBook node
  ```bash
  openclaw node restart  # on MacBook
  ```

- [ ] **5.5** Verify node connection from Mac Mini
  ```bash
  openclaw nodes status
  openclaw nodes run --node 'Minh-Macbook-Pro-Behemoth' --raw 'echo hello'
  ```

### Phase 6: Always-On Configuration

- [ ] **6.1** Configure pmset (same as Peter)
  ```bash
  sudo pmset -a sleep 0 disksleep 0 displaysleep 0 womp 1 autorestart 1 standby 0 tcpkeepalive 1
  ```

- [ ] **6.2** Enable auto-login
  System Settings → Users & Groups → Automatic Login → `minh`

- [ ] **6.3** Verify FileVault is OFF (required for auto-login)

- [ ] **6.4** Verify auto-update is enabled in openclaw.json
  ```bash
  openclaw config get update.auto
  ```

### Phase 7: Cutover + Decommission VPS

- [ ] **7.1** ⚠️ **STOP VPS gateway** (Slack token conflict if both run)
  ```bash
  # On VPS:
  sudo systemctl stop openclaw
  sudo systemctl disable openclaw
  ```

- [ ] **7.2** Update SSH config on Mac Mini to replace VPS aliases
  Add to `~/.ssh/config`:
  ```
  Host peter-mac peters-mac-mini
      HostName 100.108.83.55
      User peterbot
      IdentityFile ~/.ssh/id_ed25519
      StrictHostKeyChecking accept-new
      ConnectTimeout 10

  Host minh-macbook minh-macbook-pro-behemoth
      HostName 100.87.135.53
      User minh
      IdentityFile ~/.ssh/id_ed25519
      StrictHostKeyChecking accept-new
      ConnectTimeout 10
  ```

- [ ] **7.3** Monitor for 24h before fully decommissioning VPS

- [ ] **7.4** Keep VPS as cold fallback (downsize to e2-micro if not already)

### Phase 8: Post-Migration Cleanup

- [ ] **8.1** Update architecture docs
  - Create `architecture/openclaw/carnie-mac-mini.md` (new primary host doc)
  - Update `architecture/openclaw/carnie-vps.md` → mark as cold fallback
  - Update `shared-infra.md` → update architecture diagram + IP/hostname table

- [ ] **8.2** Update MEMORY.md / daily notes with new host info

- [ ] **8.3** Bump `maxChildrenPerAgent` from 5 → 8-10 (task #413)
  ```bash
  openclaw config set agents.defaults.subagents.maxChildrenPerAgent 10
  ```

- [ ] **8.4** Set up GitHub bot auth (`hud-ai-agents` app)
  Copy `~/.config/github-app/` from VPS or regenerate from 1Password.

- [ ] **8.5** Set up daily backup cron (workspace git push + config SCP to VPS fallback)

- [ ] **8.6** Install steipete tools (task #401) — now unblocked
  ```bash
  brew install steipete/tap/remindctl steipete/tap/summarize steipete/tap/peekaboo
  ```

- [ ] **8.7** Set up birdclaw (task #537) — now unblocked

- [ ] **8.8** Claude Code debugging access from MacBook
  - Add MacBook SSH key to Mac Mini `~/.ssh/authorized_keys`
  - Add Mac Mini to MacBook `~/.ssh/config` (both Tailscale IP + `.local` LAN fallback)
  - Test: `ssh minhs-mac-mini 'openclaw status'` from MacBook
  - Test: Claude Code can SSH in and restart gateway if needed

- [ ] **8.9** Browser cookie auth setup on Mac Mini
  - Install Chrome, sign into Google account
  - Log into Spotify web (for `spogo auth import --browser chrome`)
  - Log into GOG (for gogcli)
  - Log into any other cookie-dependent services
  - Test each integration works
  - Consider monthly cron to probe auth freshness

  **Auth types (all permanent unless explicitly revoked):**
  - GOG: OAuth2 refresh token → macOS Keychain (unlocked by `GOG_KEYRING_PASSWORD`). One-time `gog auth add` browser flow. Never expires.
  - Spotify (spogo): Refresh token via `spogo auth import --browser chrome`. Permanent unless password change.
  - 1Password CLI: Service account token in env. Never expires.
  - GitHub (gh): OAuth token. Never expires.
  - Google Chrome sync: Indefinite while Chrome signed in.
  
  Only recurring re-auth: Spotify (rare, only on password change).

---

## Rollback Plan

If migration fails:
1. Stop Mac Mini gateway: `openclaw gateway stop`
2. Re-enable VPS: `sudo systemctl enable openclaw && sudo systemctl start openclaw`
3. Revert MacBook node.json gateway host back to `100.108.250.64`
4. Restart MacBook node

VPS workspace is untouched — clean rollback.

---

## Boot Chain (Target State)

```
Power on → auto-login (minh) → Tailscale connects
→ OpenClaw gateway starts (LaunchAgent ai.openclaw.gateway)
→ Slack socket mode connects + Telegram bot connects
→ MacBook node reconnects via WSS (100.67.86.52:18789)
→ Carnie online (~60-90 sec)
```

---

## Explore: Post-Migration Opportunities

### iCloud Drive Access
Mac Mini signed into Minh's Apple ID gets bidirectional iCloud Drive access at `~/Library/Mobile Documents/com~apple~CloudDocs/`. With "Optimize Mac Storage" ON (default), macOS keeps cloud stubs for unused files — `cat`/`open` triggers on-demand download. Fine for individual file reads/writes, not for bulk operations. Apple Notes sync via CloudKit — `apple-notes` skill works locally via AppleScript/Shortcuts.

### Local SSH to MacBook
Same Tailscale path as VPS, but gains:
- **LAN fallback** — if both on same WiFi, SSH goes direct over LAN (`Minh-Macbook-Pro-Behemoth.local`) instead of Tailscale relay. Lower latency, works during Tailscale blips.
- **Shared Keychain/1Password** — native 1Password app integration instead of CLI service account.
- **Same timezone/locale** — no UTC↔PDT conversion issues in crons.

### macOS-Native Skills Now Run Locally
On VPS, macOS skills (apple-notes, peekaboo, spotify-player, summarize) required relaying through MacBook node. On Mac Mini, they run directly on the gateway host. Fewer failure modes, lower latency, no MacBook-awake dependency.

### Cookie/Browser Sharing
If Chrome is installed on Mac Mini with Minh's login, cookie-based auth (`spogo auth import --browser chrome`, etc.) works locally instead of being MacBook-node-only.

### Full Package Auto-Update (Task #569)
After 1-week stabilisation, expand the weekly update cron to cover: `brew upgrade`, npm globals (openclaw, claude-code, mcporter), `clawhub update --all --force`, Honcho plugin update. Reminder set for Sun Apr 5 11:00 AM PDT.

---

## Progress Log

### 2026-03-29 — Migration Started
- Audited Mac Mini: clean slate, macOS 15.6, 24GB RAM, 375GB free
- SSH verified: `minh@100.67.86.52` via `id_ed25519`
- Tailscale online at `100.67.86.52`
- Created this task file from Peter migration playbook (#416) + Carnie-specific requirements
- Ready for Phase 1 (prerequisites install)

### 2026-03-29 — Phase 1-6 Complete (earlier thread)
- Installed Homebrew, Node.js, gh CLI on Mac Mini
- Installed OpenClaw, cloned workspace, copied config from VPS
- Set gateway bind to tailnet, TLS enabled, token auth
- Cleared stale identity/devices to avoid pairing issues
- Started gateway, verified Slack + Telegram connections
- Reconnected MacBook node to new gateway IP (100.67.86.52)
- Configured pmset: never sleep, auto-restart on power loss, WOL
- VPS gateway stopped and disabled (systemd)
- SSH config on Mac Mini for Behemoth + Peter
- Installed Peekaboo + summarize + remindctl (steipete tools)
- Set up Mac Mini permissions: Calendar, Reminders, Notes, Finder, System Events, Full Disk Access, Contacts, Screen Recording, Accessibility
- Subagents verified working on Mac Mini
- CLI management (cron list, status) verified working
- Fixed pairing chicken-and-egg issue (manually moved pending → paired)

### 2026-03-29 Late — Behemoth Setup + Data Pipeline Fixes (this thread)

**MacBook RAM audit & Chrome cleanup:**
- Audited Behemoth RAM usage (24GB, ~57% free)
- Chrome: 17.7GB → 4.1GB after tab cleanup (10 tabs + 6 extension processes + 7 infra processes)
- Identified 21 Chrome extensions, recommended 10 single-use ones for disable
- Full process ranking by RAM for Behemoth (Chrome 4.1GB, Cursor 1.3GB, Slack 530MB, etc.)

**Daily usage export pipeline fixed:**
- Root cause: `daily-usage-export.sh` launchd cron failing because `set -e` + knowledgeC.db TCC permission denied killed script before Chrome export
- App-usage (knowledgeC) was working only because Claude Code manually committed the files
- Screen-state and Chrome daily exports were broken since Mar 14 (when combined script was created)
- Backfilled all 3 streams (app-usage, screen-state, chrome/daily) for Mar 15-28
- Built Swift binary `~/local/ehoy/scripts/knowledgec-export` (57KB) to query knowledgeC.db with dedicated FDA grant (instead of giving FDA to /bin/bash)
- Updated script to be crash-resilient: knowledgeC failures don't kill Chrome export
- Temp file pattern prevents clobbering existing backfilled data on re-runs
- Granted FDA to the Swift binary on Behemoth — all 3 streams now export under launchd ✅
- Tested via `launchctl kickstart` — 0 errors

**Git push auth fixed on Behemoth:**
- `gh auth` token was expired/invalid — keychain entry stale from Mar 10
- Browser flow succeeded but token wasn't persisting (keychain locked for non-interactive sessions)
- Fix: `gh auth login --insecure-storage` stores token in `~/.config/gh/hosts.yml` instead of keychain
- Git push from Behemoth now works — daily export auto-pushes to GitHub

**Peekaboo installed on Behemoth:**
- Installed via Homebrew, granted Screen Recording + Accessibility permissions
- Screen Recording only works via launchd `gui/` domain (not direct SSH) — macOS Sequoia security model
- Built `~/local/ehoy/bin/peekaboo-gui` wrapper for running peekaboo commands in GUI context via launchd kickstart
- Successfully captured annotated screenshots of Behemoth remotely from Mac Mini
- GUI automation partially works (single clicks, app launch, typing) but multi-step sequences (double-click timing) unreliable via one-shot launchd jobs
- Created task for building persistent Peekaboo daemon for reliable remote GUI automation (due 2026-04-05)

**Mac Mini sharing features enabled:**
- File Sharing (SMB) ✅
- Remote Management (VNC) ✅ 
- AirPlay Receiver ✅ (no password, Current User only)
- Remote Login (SSH) ✅ (already was on)
- Content Caching ✅ (already was on)

**Mac Mini always-on configuration:**
- Auto-login set for user `minh`
- Auto-restart after power loss ✅
- Never sleep (sleep=0, displaysleep=0) ✅
- Wake on LAN ✅
- Password changed to avoid Apple Account / local login conflict

**New tasks created:**
- iPhone → Mac Mini data pipeline (location, health, browsing) — due 2026-04-05
- Remote GUI automation via Peekaboo persistent daemon — due 2026-04-05

### Remaining Post-Migration Items (Phase 8)
- [ ] 8.1 Architecture docs update (carnie-mac-mini.md, update carnie-vps.md as fallback)
- [ ] 8.3 Bump maxChildrenPerAgent (task #413)
- [ ] 8.4 GitHub bot auth setup (hud-ai-agents app)
- [ ] 8.5 Daily backup cron
- [ ] 8.7 Birdclaw setup (task #537)
- [ ] 8.9 Browser cookie auth (Chrome, Spotify, GOG on Mac Mini)
- [ ] Monitor VPS for 24h then downsize to e2-micro
