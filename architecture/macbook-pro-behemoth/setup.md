# MacBook Pro Behemoth

*Last verified: 2026-05-30*

Setup guide + quick reference for Minh's MacBook Pro (Apple Silicon, macOS 26 Tahoe). Covers dev tools, OpenClaw node pairing, ehoy repo setup, and macOS power-user settings.

*Related docs in this folder:* `mods.md` (defaults-write tweaks + tiling WM), `google-chrome.md` (Chrome perf + extension audit), `cleanup-2026-05-30.md` (most recent RAM/battery pass).

## Prerequisites

### 1. Homebrew

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
# Follow the "Next steps" output to add brew to PATH in ~/.zshrc
```

### 2. Node.js 22

```bash
brew install node@22
```

### 3. GitHub CLI

```bash
brew install gh
gh auth login  # Choose HTTPS, authenticate via browser
gh auth setup-git  # Configure git credential helper
```

### 4. 1Password 8 + CLI

- Install 1Password 8 from App Store or download
- Enable CLI integration in 1Password Settings → Developer → CLI

```bash
op vault list  # Verify CLI works
```

## OpenClaw Setup

### Install

```bash
npm install -g openclaw
openclaw setup  # Interactive wizard
```

### Configuration

Config location: `~/.openclaw/openclaw.json`

Minimal config needs:
- `env.ANTHROPIC_API_KEY` — from 1Password
- `agents.defaults.model.primary` — e.g. `anthropic/claude-opus-4-5`
- `gateway.mode` — `local`

API key from 1Password:

```bash
op read "op://Personal/Anthropic API/credential"
```

### Claude Code CLI

```bash
npm install -g @anthropic-ai/claude-code
claude  # Test interactive session
```

**⚠️ Set retention immediately after install:** Claude Code's default `cleanupPeriodDays: 30` silently deletes transcripts. Set to 36500 (~100 years, matches our HA recorder pattern) before first run:

```bash
python3 -c "import json,os; p=os.path.expanduser('~/.claude/settings.json'); d=json.load(open(p)) if os.path.exists(p) else {}; d['cleanupPeriodDays']=36500; json.dump(d, open(p,'w'), indent=2)"
```

See `architecture/data-retention-policies.md` for full rationale + the broader audit of every app that auto-deletes on this machine.

## Node Pairing (Mac → Carnie Mac Mini)

This connects the Mac as a node to Carnie's Mac Mini gateway (IP `100.67.86.52`, hostname `minhs-mac-mini`), letting Carnie run commands on the Mac.

### Prerequisites

- Tailscale installed and connected to tailnet
- OpenClaw installed on Mac

### Steps

1. **Install Tailscale:**
   ```bash
   brew install tailscale
   # Or download Tailscale app from tailscale.com
   # Sign in to your tailnet
   ```

2. **Set exec approvals** (allows Carnie to run commands):
   ```bash
   cat > ~/.openclaw/exec-approvals.json << 'EOF'
   {
     "version": 1,
     "socket": { "path": "~/.openclaw/exec-approvals.sock" },
     "defaults": { "security": "full" },
     "agents": {}
   }
   EOF
   ```

3. **Start node:**
   ```bash
   openclaw node run \\
     --host minhs-mac-mini \\
     --port 443 --tls \\
     --display-name "minh-macbook"
   ```

4. **If pairing fails** ("pairing required" error), use the token from initial pairing:
   ```bash
   openclaw node run \\
     --host minhs-mac-mini \\
     --port 443 --tls \\
     --display-name "minh-macbook" \\
     --token <pairing-token>
   ```

### Gateway Config (Carnie Mac Mini side)

Required for Tailscale Serve proxy to work:

```json
"gateway": {
  "trustedProxies": ["127.0.0.1", "10.0.0.0/8", "100.64.0.0/10", "::1"]
}
```

Exec approvals key field is `"security": "full"` under defaults (NOT `"mode": "allow"`).

## ehoy Repo

### Location

- **Proper path:** `/Users/minh/local/ehoy`
- **Migration source:** `/Users/minh/Desktop/Dell Laptop Data/User/Local/ehoy`
- **Remote:** `https://github.com/menhguin/ehoy.git`

### Initial Setup (from migration data)

```bash
mkdir -p ~/local
cp -r "~/Desktop/Dell Laptop Data/User/Local/ehoy" ~/local/ehoy
cd ~/local/ehoy
git remote set-url origin https://github.com/menhguin/ehoy.git
gh auth setup-git  # If not already done
git stash && git pull --ff-only && git stash pop
```

### Old Remote

The migration copy had remote `Entire-History-of-You.git` (old repo name, now renamed to `ehoy`).

## Installed Versions

Versions drift with updates. Run `node --version`, `npm --version`, `brew --version` for current state.

| Tool | Notes |
|------|-------|
| macOS | Darwin arm64 (Apple Silicon) |
| OpenClaw | `openclaw --version` |
| Claude Code | `claude --version` |
| 1Password | 8 + CLI |

## Device Topology (The Swarm)

| Node | Device | Config | Role |
|------|--------|--------|------|
| **Swarmlord** | MacBook Pro 14" M5 | 32GB / 4TB | Primary — HUD work, Claude Desktop, `log/daily/` |
| **Old One Eye** | Mac Mini M4 | 24GB / 512GB | Always-on daemon — Carnie runs here, background tasks |
| **Genie / Lictor** | iPhone 17 Pro Max | 12GB / 2TB | Forward station — capture, quick access, Telegram |

**Hive roles:** Swarmlord = coordination, Carnie/Carnifex = external retrieval + integrations, iPhone = forward capture

**Storage hierarchy:**
- Hot: iPhone (active 3 months)
- Warm: MacBook 4TB (past 2-3 years, "never delete")
- Cold: iCloud + external SSD (archives)
- Frozen: Google Drive (original source docs)

## Known Issues

- **Node pairing TTL:** Pending pairing requests expire after 5 minutes in gateway memory. If approval is slow, may need to manually write to `~/.openclaw/devices/paired.json` on the VPS and restart gateway.
- **Tailscale proxy trust:** Without `gateway.trustedProxies` including the CGNAT range (`100.64.0.0/10`), node connections are rejected before reaching the pairing step.
- **Exec approvals format:** Must use `"security": "full"` (not `"mode": "allow"` or `"mode": "full"`).

## macOS Quick Reference

*Detailed mods, tweaks, and shortcuts are in `mods.md` (same folder).*

### Finder Navigation

| Shortcut | What it does |
|----------|-------------|
| `⌥⌘C` | Copy full file path to clipboard |
| `⌘⇧G` | Go to Folder dialog (supports `~`, tab completion) |
| `⌘⇧.` | Toggle hidden files (`.git`, `.env`, dotfiles) |
| `Space` | Quick Look — preview any file without opening |
| Right-click path bar | Open any parent folder directly |
| Drag file → Terminal | Auto-pastes full path |

### Window Management

| Shortcut | What it does |
|----------|-------------|
| `` ⌘` `` | Cycle windows of the *same* app (not Cmd+Tab) |
| `⌘⇧5` | Screenshot/screen recording tool with options |
| `⌘⌥D` | Toggle dock visibility |

### Applied Settings (2026-04-03)

Applied via `defaults write` — all transfer via Migration Assistant.

| Setting | Command | Notes |
|---------|---------|-------|
| Tap to click | `com.apple.AppleMultitouchTrackpad Clicking -bool true` | Tap instead of press |
| Dock autohide | `com.apple.dock autohide -bool true` | +70px screen space, 0ms delay |
| Fast animations | `NSAutomaticWindowAnimationsEnabled -bool false` | Kill open/resize/launch anims |
| No launch bounce | `com.apple.dock launchanim -bool false` | No bouncing icons |
| Finder path bar | `com.apple.finder ShowPathbar -bool true` | Full path at bottom of Finder |
| Finder status bar | `com.apple.finder ShowStatusBar -bool true` | Item count + disk space |
| POSIX title bar | `com.apple.finder _FXShowPosixPathInTitle -bool true` | Full path in Finder window title |
| Show all extensions | `AppleShowAllExtensions -bool true` | No hidden `.txt`, `.pdf` etc |
| No reopen on restart | `com.apple.loginwindow TALLogoutSavesState -bool false` | Chrome keeps its own tabs |

### Dock Layout (2026-04-03)

Sorted right-to-left by usage (right-handed optimization).

`Apps · App Store · Settings · Calendar · WhatsApp · Telegram · Beeper · Claude · Spotify · Terminal · Cursor · Chrome · Slack · Tailscale`

### Login Items

Raycast, Beeper Desktop. (Google Drive removed 2026-05-30 — on-demand only. Beeper Desktop kept so its loopback API stays available for headless read-only agent access; see `google-chrome.md` and `cleanup-2026-05-30.md`.)

### Borders config (2026-05-30 update)

`~/.config/borders/bordersrc` set to `hidpi=off` (was `hidpi=on`). Rationale: paired with our bright-lavender (`0xffb4befe`) active border color, the visual difference is imperceptible; RAM cost drops ~75% (99.7 MB → 39 MB at restart). Restart borders to apply: `brew services restart borders`. Backup of old config at `bordersrc.bak-2026-05-30`.

## Migration Log

### 2026-03-09: User rename minh1 → minh + hostname change

**What happened:** macOS update on 2026-03-07 bricked password access. Recovery process created new user `minh` (UID 501) while orphaning old user record `minh1`. This left home dir at `/Users/minh1` with 345GB of real data, and a new empty `/Users/minh` (14GB, mostly auto-generated Library).

**Fix applied (by Carnie via SSH from tempadmin):**
1. Renamed `/Users/minh` → `/Users/minh-old` (backup)
2. Renamed `/Users/minh1` → `/Users/minh` (real data now at correct path)
3. User record `minh` (UID 501) already pointed to `/Users/minh` — no dscl changes needed
4. Updated OpenClaw node LaunchAgent plist: replaced all `/Users/minh1` → `/Users/minh`
5. Hostname changed: `Macbook-Pro-Hive-Fleet-Behemoth` → `Minh-Macbook-Pro-Behemoth`
6. Updated ehoy reference docs (mac-setup.md, claude-desktop.md)

**Cleanup (completed 2026-04-03):**
- [x] Delete `/Users/minh-old` (14GB, empty backup) ✅
- [x] Delete `/Users/minh11`, `/Users/minh12` (0B, orphan accounts from earlier failed attempts) ✅
- [x] Remove `tempadmin` NOPASSWD sudo: `sudo rm /etc/sudoers.d/tempadmin` ✅
- [x] Optionally remove `tempadmin` account entirely ✅
- [x] Verify Tailscale hostname updated ✅

**Post-migration gap found (2026-03-14):** `~/.ssh/authorized_keys` was not carried over — SSH auth to Mac was broken for all agents. Fixed by re-adding Carnie's public key. If other agents need SSH access, re-add their keys too.
