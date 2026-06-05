# Custom Scripts, Crons & Non-Default Configurations

*Last verified: 2026-04-10*

Central registry of everything custom in the ehoy ecosystem. When creating a new custom script, cron, LaunchAgent, or non-default configuration: document it here with name, location, purpose, dependencies, and risk notes.

**Why this exists:** An agent with zero context should be able to read this one file and know every non-default script, service, config, and cron we maintain. Cross-referenced from other architecture docs via `[CUSTOM]` tags.

---

## Table of Contents

1. [Active Scripts](#active-scripts)
2. [LaunchAgents & Services](#launchagents--services)
3. [Cron Prompts (OpenClaw)](#cron-prompts-openclaw)
4. [OS-Level Configurations](#os-level-configurations)
5. [GitHub Auth Stack](#github-auth-stack)
6. [1Password Integration](#1password-integration)
7. [Honcho Plugin & Patches](#honcho-plugin--patches)
8. [Bin Utilities](#bin-utilities)
9. [Archived](#archived)

---

## Active Scripts

All scripts live in `ehoy/scripts/`. Dependencies noted per-script.

### `daily-usage-export.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/daily-usage-export.sh` |
| **Purpose** | Exports yesterday's app usage (knowledgeC.db) + Chrome browsing history to `ehoy-data/raw/` |
| **Data sources** | knowledgeC.db `/app/usage` (app focus timeline), `/display/isBacklit` (screen on/off), Chrome History SQLite |
| **Output** | `~/local/ehoy-data/raw/{app-usage,screen-state,google-chrome}/daily/` |
| **Schedule** | Midnight daily via launchd (`com.ehoy.daily-usage-export`) |
| **Dependencies** | `knowledgec-export` Swift binary (Full Disk Access required), Chrome installed |
| **Risk** | If macOS upgrades knowledgeC.db schema, the Swift binary may break. Chrome DB lock contention if Chrome is writing. |
| **Created** | 2026-03-14 (task #403) |
| **Last verified** | 2026-03-30 |

### `hourly-usage-export.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/hourly-usage-export.sh` |
| **Purpose** | Incremental export of today's Chrome history + app usage (overwrites daily file with current-day data so far) |
| **Output** | `~/local/ehoy-data/raw/{google-chrome,app-usage,screen-state}/daily/` |
| **Schedule** | Every hour at :55 via launchd (`com.ehoy.hourly-usage-export`) |
| **Dependencies** | Same as daily-usage-export.sh |
| **Risk** | Same as daily-usage-export.sh. Overwrites daily file — no append-only guarantees. |
| **Created** | 2026-03-31 (ehoy-autonomy-and-understanding) |
| **Last verified** | 2026-04-03 |

### `knowledgec-export` / `knowledgec-export.swift`

| Field | Value |
|-------|-------|
| **Location** | `scripts/knowledgec-export` (compiled binary), `scripts/knowledgec-export.swift` (source) |
| **Purpose** | Swift binary that queries macOS `knowledgeC.db` for app usage and screen state data |
| **Dependencies** | **Full Disk Access** granted to the compiled binary in System Settings → Privacy → Full Disk Access |
| **Risk** | If Node.js is upgraded via Homebrew, new binary path may need re-granting FDA. macOS version upgrades may change knowledgeC.db schema. |
| **Created** | 2026-03-29 (replaced raw sqlite3 approach which couldn't access knowledgeC.db without FDA) |
| **Last verified** | 2026-03-30 |

### `skill-audit.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/skill-audit.sh` |
| **Purpose** | Post-install security audit for OpenClaw skills. Scans for prompt injection, data exfiltration, hardcoded secrets, obfuscated payloads, hidden files/hooks, network listeners, and filesystem abuse. |
| **Usage** | `skill-audit.sh <dir>` (single skill), `skill-audit.sh --all` (all non-bundled), `--verbose` for matched lines |
| **Exit codes** | 0 = clean, 1 = warnings (likely benign), 2 = critical (review before using) |
| **Dependencies** | `grep`, `find` (standard Unix) |
| **Risk** | Read-only — no writes, no network calls. False positive rate tuned against our 35-skill corpus. |
| **Created** | 2026-04-10 (post ClawHub malicious skills PSA) |
| **Last verified** | 2026-04-10 |

**Recommended usage:** Run after `openclaw skills install <slug>` or `clawhub install <slug>`. Shell alias:
```bash
alias skill-install='f() { openclaw skills install "$1" && ~/ehoy/scripts/skill-audit.sh ~/.openclaw/workspace/skills/"$1"; }; f'
```

### `portfolio_snapshot.py`

| Field | Value |
|-------|-------|
| **Location** | `scripts/portfolio_snapshot.py` |
| **Purpose** | Fetches IBKR portfolio positions and generates a markdown report |
| **Dependencies** | TWS or IB Gateway running with API enabled, `ib_insync` Python package |
| **Risk** | Requires active TWS/Gateway connection. Paper port 7497, live port 7496. |
| **Created** | 2026-01-20 |
| **Last verified** | 2026-01-20 |

---

## LaunchAgents & Services

### Carnie Mac Mini (`minhs-mac-mini`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.gateway.plist` | `ai.openclaw.gateway` | OpenClaw gateway (Carnie) | ✅ | ✅ | Primary agent. Restart: `openclaw gateway restart` or `launchctl kickstart -k gui/501/ai.openclaw.gateway` |
| `org.homeassistant.core.plist` | `org.homeassistant.core` | Home Assistant native Core | ✅ | ✅ | Runs `~/homeassistant/bin/hass -c ~/.homeassistant`. Migrated from Docker/Colima 2026-04-04. Logs: `~/.homeassistant/hass-{stdout,stderr}.log` |
| `com.carnie.ha-location-webhook.plist` | `com.carnie.ha-location-webhook` | HA location webhook receiver | ✅ | ✅ | Runs `~/homeassistant/location-webhook.py` on port 18080. Receives HA automation POSTs, writes to `ehoy-data/raw/home-assistant/location-logs/`. |
| `com.ehoy.daily-usage-export` *(planned)* | `com.ehoy.daily-usage-export` | Daily usage data export | — | — | Referenced in `daily-usage-export.sh` header but plist not yet installed on Mac Mini. Originally created for MacBook. |
| `com.ehoy.hourly-usage-export` *(planned)* | `com.ehoy.hourly-usage-export` | Hourly incremental usage export | — | — | Referenced in `hourly-usage-export.sh` header but plist not yet installed on Mac Mini. |
| `com.carnie.colima.plist` | `com.carnie.colima` | **STALE** — Colima VM starter | — | ✅ | Orphaned plist from pre-native HA migration. Colima fully deleted. Safe to remove. Currently status `-1` (not running). |

### Peter Mac Mini (`peters-mac-mini`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.gateway.plist` | `ai.openclaw.gateway` | OpenClaw gateway (Peter) | ✅ | ✅ | Independent standalone gateway since 2026-03-23. |
| `ai.openclaw.node.plist.disabled` | — | **DISABLED** — old node plist | — | — | Pre-gateway migration artifact. Renamed to `.disabled`. |

### MacBook Pro (`minh-macbook-pro-behemoth`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.node.plist` | `ai.openclaw.node` | OpenClaw node connecting to Carnie gateway | — | ✅ | `node run --host 100.67.86.52 --port 18789 --tls` |
| `com.ehoy.daily-usage-export` *(expected)* | `com.ehoy.daily-usage-export` | Daily usage export (primary host for usage tracking) | — | — | MacBook is the primary target for usage export scripts — has Chrome + knowledgeC data |
| `com.ehoy.hourly-usage-export` *(expected)* | `com.ehoy.hourly-usage-export` | Hourly usage export | — | — | Same as above |

---

## Cron Prompts (OpenClaw)

All cron prompt files live in `ehoy/crons/`. The OpenClaw cron entry is a short message like `Read the cron prompt at ehoy/crons/<file>.md and execute it.` — actual logic is in the `.md` file.

**Naming convention:** Prefix cron files with their cadence — `daily-`, `weekly-`, `monthly-`. This prevents orphans and makes it obvious when scanning `crons/` what runs when. One-off reminders use `openclaw cron add` directly without a prompt file.

**To change what a cron does:** edit the `.md` file, commit, push. Next run picks up changes.
**To change when a cron fires:** `openclaw cron edit <id> --schedule "..."`.

### Active Crons

| File | Schedule | Delivery | Description |
|------|----------|----------|-------------|
| `daily-review.md` | `0 0 * * *` (midnight daily) | `#automations` (C0ACD2BU01X) | **Nightly daily review.** Discovers all Slack channels, collects threads via sub-agents, cross-references git/tasks/calendar/Oura/HA location, writes daily note to `log/daily/YYYY-MM-DD.md`, archives completed tasks, runs dependency sweep, posts summary. The most complex cron — ~600 lines of prompt with 10 phases. |
| `weekly-claudesday.md` | `0 10 * * 0` (Sun 10:00 AM) | `#automations` (C0ACD2BU01X) | **Claudesday update + maintenance.** Phase 1: Maintenance (kill daemons, clear caches, verify Chrome blocklist, RAM/disk baseline). Phase 2: Updates (Homebrew, OpenClaw, npm globals, ClawHub skills, Honcho plugin, Python). Phase 3: Verify services + final report. Runs on both Carnie and Peter. Merged from `weekly-update.md` + `weekly-mac-mini-maintenance.md` (2026-04-08). |
| `monthly-finance-oura.md` | `0 18 1 * *` (1st of month, 6 PM) | `#automations` (C0ACD2BU01X) | **Monthly finance reminders.** Reminds Minh to: log into Chase, export DBS transactions, scan subscriptions, check IBKR balance, review investment plan, check reimbursements. Reminder-only — does NOT execute financial actions. |

### Experimental / Disabled Crons

| File | Schedule | Status | Description |
|------|----------|--------|-------------|
| `daily-autonomy-trial.md` | `0 12 * * *` (noon daily) | **DISABLED** | Autonomous task-finding experiment. Reads goals, daily reviews, todo.csv, uses Honcho for context, picks 2-3 non-pressing tasks to work on. Posts reasoning to `#automations`. Does NOT execute — only picks and reports. |
| `monthly-clawhub-browse.md` | `0 18 1 * *` (1st of month, 6 PM) | **DISABLED** (2026-04-08) | Monthly ClawHub skill discovery. Browses ClawHub for new/updated skills. Disabled — re-enable when needed. |

### Adding a New Cron

1. Create `crons/your-cron.md` with the full prompt
2. Run: `openclaw cron add --name "your-cron" --schedule "cron 0 9 * * 1" --message "Read the cron prompt at ehoy/crons/your-cron.md and execute it."`
3. Add to the Active Crons table above
4. Commit and push

---

## OS-Level Configurations

### Mac Minis (Headless Servers) — Both Carnie & Peter

These configurations apply to both Mac Minis unless otherwise noted.

#### Power Management (`pmset`)

```bash
sleep 0          # Never sleep
disksleep 0      # Disk stays awake
displaysleep 0   # Display stays on
autorestart 1    # Auto-restart after power failure
standby 0        # No deep standby
```
**Why:** Always-on headless servers. Must survive power outages without human intervention.

#### Disabled macOS Daemons (29 services)

Via `sudo launchctl disable gui/$(id -u)/com.apple.<service>`. Persists across reboots.

Disabled: mediaanalysisd, photoanalysisd, photolibraryd, knowledgeconstructiond (Apple Intelligence), siriinferenced, siriknowledged, suggestd, assistantd, assistant_cdmd, Siri.agent, nbagent, avatarsd, askpermissiond, appstoreagent, betaenrollmentagent, SafariBookmarksSyncAgent, Safari.PasswordBreachAgent, SafariNotificationAgent, Safari.History, appplaceholdersyncd, GameController.gamecontrolleragentd, CloudPhotosConfiguration, ap.promotedcontentd, amsengagementd, amsondevicestoraged, businessservicesd, accessibility.heard, accessibility.AccessibilityVisualsAgent, MobileAccessoryUpdater.fudHelperAgent.

**Kept running:** Screen Time (iCloud sync), Maps syncd (favourites sync), Apple Music agents, Call History sync.
**Savings:** ~1.6-2 GB RAM.
**Risk:** Must re-enable if desktop use is ever needed on these machines. Weekly maintenance cron kills respawned processes.

#### Chrome Extensions Blocked

```bash
defaults write com.google.Chrome ExtensionInstallBlocklist -array "*"
```
Device-local managed preference. Prevents all Chrome extension installs. Chrome stays running only for `bird` CLI cookie access (Carnie) and as default browser.
**To undo:** `defaults delete com.google.Chrome ExtensionInstallBlocklist`

#### Spotlight Disabled

```bash
sudo mdutil -a -i off
```
Headless servers use `grep`/`find`. Saves ~600 MB RAM + CPU.

#### Finder Quit Enabled

```bash
defaults write com.apple.finder QuitMenuItem -bool true
```
CLI-only file access on headless servers. Saves ~70 MB.

#### Auto Software Updates Disabled

```bash
sudo softwareupdate --schedule off
```
Prevents surprise reboots. Critical for remote/headless operation during travel.

#### Auto-login Enabled

Both machines have auto-login for their respective users (`minh` on Carnie, `peterbot` on Peter). FileVault OFF. Required for unattended boot chain.

### MacBook Pro (Workstation) — `minh-macbook-pro-behemoth`

Full details in `architecture/macbook-pro-behemoth/mods.md`. Summary of custom configurations:

#### Tiling Window Manager Stack

- **yabai** — BSP tiling, 8px gaps. Config: `~/.config/yabai/yabairc`
- **skhd** — Vim-style hotkeys (alt+hjkl focus, shift+alt swap, ctrl+alt resize). Config: `~/.skhdrc`
- **JankyBorders** — Catppuccin Mocha lavender active window border. Config: `~/.config/borders/bordersrc`
- **SketchyBar** — Custom top bar with spaces, app icons, clock. Config: `~/.config/sketchybar/`

All Homebrew-managed services. From Zac hack session 2026-02-20.

#### SIP Partially Disabled

```bash
csrutil enable --without fs --without debug --without nvram
sudo nvram boot-args=-arm64e_preview_abi
```
Required for yabai scripting addition (space management, cross-display window moves). **Significant security tradeoff.** Passwordless sudo for yabai SA load via hash-pinned sudoers entry at `/private/etc/sudoers.d/yabai` — **hash breaks on yabai updates**.

#### `defaults write` Overrides (~15 settings)

- **Input:** Tap-to-click, three-finger drag, turbo key repeat (2/15), faster trackpad (2.5x)
- **UI Speed:** Kill window animations, no launch bounce, instant resize, instant Mission Control, reduce transparency, reduce motion, fast spring loading
- **Dock:** Autohide, instant reveal, no space rearrangement, no reopen-on-restart
- **Finder:** Path bar, status bar, POSIX title bar paths, show all extensions

All transfer via Migration Assistant. Reversible by `defaults delete`.

#### Terminal Setup

- Font: Hack Nerd Font Mono 11pt
- Oh My Posh: `lambdageneration` theme
- Blinking cursor enabled
- Night Shift: Custom 10 PM – 8 AM
- "More Space" display resolution

---

## GitHub Auth Stack

Full details in `architecture/github.md`. Summary of custom components:

### GitHub App: `hud-ai-agents` (App ID: 2811860)

Custom GitHub App for bot identity and scoped repo access with 1-hour expiring tokens.

**Installations:**
- `menhguin` (personal): Installation ID `108494799`
- `hud-evals` (org): Installation ID `121051907`

### Scripts at `~/.config/github-app/`

| Script | Purpose | Machines |
|--------|---------|----------|
| `get-token.sh` | Generates installation access tokens (JWT → GitHub API). Accepts optional installation ID for multi-org. | Carnie, Peter |
| `ghbot` | `gh` CLI wrapper — auto-detects org from `git remote`, picks correct installation, refreshes expired tokens | Carnie, Peter |
| `git-as-bot` | `git` wrapper — sets bot identity env vars for commits | Carnie, Peter |
| `hud-ai-agents.pem` | GitHub App private key (also in 1Password: Work vault) | Carnie, Peter |
| `.token-cache` | Auto-generated cached token (1-hour TTL) | Carnie, Peter |

### `git-credential-ghapp` (Peter only)

Custom credential helper on Peter that auto-detects org from repo URL and generates the correct installation token. Required for multi-org push (menhguin + hud-evals).

**Dependency:** `credential.useHttpPath = true` in global git config.

### Co-authored-by Hook (global)

```
~/.config/git/hooks/prepare-commit-msg
```
Auto-appends `Co-authored-by: Minh Nguyen <menhguin@users.noreply.github.com>` to all commits. Set via `git config --global core.hooksPath ~/.config/git/hooks`. Ensures Minh's GitHub contribution graph stays green from bot commits.

---

## 1Password Integration

Full details in `architecture/1password.md`. Summary of custom patterns:

### `.env.op` Injection Pattern

**The core custom pattern:** `op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart` resolves `op://` references via service account and injects as env vars at gateway boot. Not a 1Password default — our custom zero-manual-intervention cold-start pattern.

| Machine | `.env.op` location | Secret refs | SA Name |
|---------|--------------------|-------------|---------|
| Carnie Mac Mini | `/Users/minh/.openclaw/.env.op` | 18 secret refs + 1 static | `carnie-agent` |
| Peter Mac Mini | `/Users/peterbot/.openclaw/.env.op` | 9 secret refs | `peter-agent` |

### SA Token Bootstrap

The service account token is the **single on-disk secret** per machine. Stored in the launchd plist as `OP_SERVICE_ACCOUNT_TOKEN`. Everything else is resolved from 1Password at startup.

**Boot chain:** Power on → auto-login → launchd reads plist → `OP_SERVICE_ACCOUNT_TOKEN` set → `op run` resolves all `op://` refs → gateway starts with full env.

### Service Account Vault Access

Both SAs are **READ-ONLY**. Cannot create, edit, or delete items.

- `carnie-agent`: Global, Work - Safe, Personal - Safe, Carnie
- `peter-agent`: Global, Work - Safe, Peter

Neither can access: Work - Sensitive, Personal - Sensitive.

---

## Honcho Plugin & Patches

Full details in `architecture/honcho.md` and `architecture/openclaw/plugins.md`.

### Plugin

- **Package:** `@honcho-ai/openclaw-honcho` v1.2.1
- **Location:** `~/.openclaw/extensions/openclaw-honcho/`
- **What it does:** Cross-session memory via dual-peer architecture (owner + agent). Deriver extracts facts, Dialectic answers queries, Dreamer consolidates.
- **Auto-injected:** User Memory Context block (~2000 tokens) added to every agent turn.

### Reasoning Level Patch (2026-04-01)

**Location:** `~/.openclaw/extensions/openclaw-honcho/dist/tools/ask.js`
**What:** Maps `quick` → Honcho `medium` reasoning and `thorough` → `max`. Without the patch, both default to minimal reasoning.
**Risk:** Overwritten on plugin update. Must re-apply after `openclaw plugins install @honcho-ai/openclaw-honcho`.

### Multi-Peer Limitation

Only 2 peers per session (owner + agent). Multi-peer support needs upstream PR (#560). Currently functional — limitation only matters if a third peer were needed per session.

### Bulk Upload Scripts (one-time, now archived)

Initial data ingestion scripts at `scripts/archived/honcho-bulk-upload.*`. Used to seed Honcho with ehoy repo content, chat logs, and workspace files. ~2.9M tokens uploaded. No automated recurring sync exists yet.

---

## Bin Utilities

### `bin/peekaboo-gui`

| Field | Value |
|-------|-------|
| **Location** | `ehoy/bin/peekaboo-gui` |
| **Purpose** | Wrapper to run Peekaboo in GUI context via temporary LaunchAgent (needed for Screen Recording permission on macOS Sequoia) |
| **Mechanism** | Creates a temporary `com.peekaboo.gui` plist, loads it, runs command, captures output, unloads |
| **Dependencies** | Peekaboo installed (`/opt/homebrew/bin/peekaboo`), Screen Recording + Accessibility permissions granted |
| **Risk** | Leaves temporary plist at `~/Library/LaunchAgents/com.peekaboo.gui.plist` (cleaned up on each run) |

---

## Archived

### Honcho Bulk Upload Scripts (archived 2026-04-05)

| Script | Location | Purpose | Archive reason |
|--------|----------|---------|----------------|
| `honcho-bulk-upload.py` | `scripts/archived/` | Python bulk upload to Honcho (initial seeding) | One-time operation complete |
| `honcho-bulk-upload.mjs` | `scripts/archived/` | Node.js bulk upload (alternative implementation) | One-time operation complete |
| `honcho-upload-batch.cjs` | `scripts/archived/` | Batch upload helper for chat sessions | One-time operation complete |
| `honcho-upload-resume.cjs` | `scripts/archived/` | Resume script for interrupted uploads | One-time operation complete |

### Twitter DM Processing Scripts (archived 2026-04-05)

| Script | Location | Purpose | Archive reason |
|--------|----------|---------|----------------|
| `twitter_analyze_dms.py` | `scripts/archived/twitter/` | List all DM contacts with stats from Twitter export | Twitter export processing complete; data in ehoy-data |
| `twitter_search_dms.py` | `scripts/archived/twitter/` | Search DMs for keywords | Same |
| `twitter_resolve_handles.py` | `scripts/archived/twitter/` | Map handles/names → User IDs (TODO, incomplete) | Same |

### Colima LaunchAgent (stale, safe to remove)

- **Plist:** `com.carnie.colima.plist` on Carnie Mac Mini
- **Status:** Orphaned. Colima fully deleted during HA native migration (2026-04-04).
- **Action:** Safe to `rm ~/Library/LaunchAgents/com.carnie.colima.plist`.

### `daily-usage-export.sh.bak`

- **Location:** `scripts/daily-usage-export.sh.bak`
- **Purpose:** Previous version of daily-usage-export before knowledgeC Swift binary fix (2026-03-29)
- **Status:** Superseded by current `daily-usage-export.sh`

---

## Home Assistant Custom Integrations

Detailed in `architecture/home-assistant.md`. Summary of custom components:

### Oura REST Sensors (18 sensors)

Custom REST sensor configuration in `~/.homeassistant/configuration.yaml` polling Oura Cloud API via PAT. Not a standard HA add-on.

**Risk:** PAT hardcoded in 7 places in the config file. Oura announced PAT deprecation (originally end-2025, still working as of April 2026). OAuth migration may be needed.

### Location Change Automation

Custom HA automation → webhook receiver (`location-webhook.py` on port 18080) → JSONL location logs at `ehoy-data/raw/home-assistant/location-logs/YYYY-MM-DD.jsonl`.

### Pocket AI Webhook Receiver (2026-04-12)

**[CUSTOM]** Dedicated webhook server for Pocket AI (heypocketai.com) meeting recording device.

| Component | Details |
|-----------|--------|
| Server | `~/.openclaw/services/pocket-webhook/server.js` (Node.js, port 3100) |
| LaunchAgent | `ai.openclaw.pocket-webhook` (`~/Library/LaunchAgents/ai.openclaw.pocket-webhook.plist`) |
| Funnel | Tailscale Funnel → `https://minhs-mac-mini.tailcc8211.ts.net/pocket/webhook` |
| Event storage | `~/.openclaw/pocket-webhooks/received/` → `processed/` |
| Cron | `pocket-webhook-processor` (every 2 min, isolated Sonnet session) |
| Logs | `~/.openclaw/services/pocket-webhook/stdout.log` / `stderr.log` |
| API key | `op://Personal - Safe/ajcq4p4f5737otw2d46uagvrue/credential` |
| Skill | `ehoy/.claude/skills/pocket-ai/` |

**Dependencies:** Node.js, Tailscale Funnel, 1Password SA (carnie-agent for API key).
**Risk:** Tailscale Funnel exposes a public HTTPS endpoint. No HMAC verification configured yet — relies on URL obscurity. Add `POCKET_WEBHOOK_SECRET` env var to enable signature validation when Pocket supports configuring a secret.

---

## Quick Audit Checklist

When reviewing the health of custom infrastructure:

- [ ] All LaunchAgents running? `launchctl list | grep -E "openclaw|homeassistant|carnie|ehoy"`
- [ ] Stale plists? (colima, disabled node)
- [ ] Chrome extensions still blocked? `defaults read com.google.Chrome ExtensionInstallBlocklist`
- [ ] GitHub App token refreshing? `~/.config/github-app/ghbot status`
- [ ] Honcho reasoning patch intact? Check `ask.js` for mapping
- [ ] Usage export scripts running? Check `~/local/ehoy-data/raw/app-usage/daily/` for recent dates
- [ ] HA webhook receiver alive? `curl -s http://localhost:18080/health` or `pgrep -fl location-webhook`
- [ ] Pocket webhook receiver alive? `curl -s http://127.0.0.1:3100/health`
- [ ] Tailscale Funnel active? `tailscale serve status`
