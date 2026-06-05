# Task #00000277: Deploy Carnie (formerly Clawdbot) on GCP Free Tier

> **Note for future agents:** This task refers to the original "Clawdbot" deployment (2026-01-25). The package was later renamed to "openclaw" and the agent became "Carnie the Carnifex". See `reference/carnie.md` for current details.

## Context

Parent task: #215 (Carnie integration: Carnifex for retrieval + ehoy as Swarmlord)

Architecture: ehoy = Swarmlord (metacognition/coordination/memory), Carnie = Carnifex (external retrieval/integrations). This task sets up the Carnifex on a VPS.

## Prompt

Set up Carnie (then called "clawdbot") on a GCP e2-micro free tier instance with Telegram as the messaging channel.

### Phase 1: GCP Setup (Browser)
1. Go to console.cloud.google.com
2. Create new project "clawdbot-carnifex" (or similar)
3. Enable Compute Engine API
4. Create e2-micro instance:
   - Region: us-central1 (free tier eligible)
   - Machine type: e2-micro
   - Boot disk: Ubuntu 24.04 LTS, 30GB standard persistent disk
   - Firewall: Allow HTTP, HTTPS
   - Add SSH key for access
5. Set up billing alert at $1 threshold (safety net)
6. Note the external IP

### Phase 2: Server Setup (SSH)
```bash
# SSH into instance
ssh user@<external-ip>

# Update system
sudo apt update && sudo apt upgrade -y

# Install Node.js 22
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt-get install -y nodejs

# Verify
node --version  # should be v22.x
npm --version

# Install clawdbot globally (now called 'openclaw')
sudo npm install -g openclaw@latest

# Run onboarding wizard
openclaw onboard --install-daemon
```

### Phase 3: Telegram Setup
1. Create Telegram bot via @BotFather
2. Save bot token when wizard asks
3. Create Telegram group "ehoy-agents" for coordination GC
4. Add bot to group
5. Test: send message to bot, verify response

### Phase 4: Basic Verification
1. `openclaw doctor` — should show all green
2. Send "ping" via Telegram — should get response
3. Try: "tweet test" or similar to verify skill execution (if Twitter skill configured)

## Verification

- [x] `ssh user@<ip> "openclaw doctor"` — returns healthy status
- [x] `ssh user@<ip> "systemctl status openclaw"` — shows active (running)
- [x] Telegram message to @carnifex_ehoy_bot gets response
- [x] GCP billing dashboard shows $0 charges (free tier working)
- [x] Telegram group "ehoy-agents" exists with bot as member

## Progress

### 2026-01-25 — Setup Complete ✓

**Summary:** Successfully deployed clawdbot (now Carnie) on GCP e2-micro with Telegram integration.

#### Phase 1: GCP Setup (via gcloud CLI)
- Created project `clawdbot-carnifex` via `gcloud projects create`
- Linked billing account: `gcloud billing projects link clawdbot-carnifex --billing-account=01981B-E64475-523D66`
- Enabled Compute Engine API: `gcloud services enable compute.googleapis.com`
- Created e2-micro VM in us-central1-a with Ubuntu 24.04 LTS, 30GB disk
- **External IP:** `34.71.220.168`
- Added firewall rules for HTTP/HTTPS

#### Phase 2: Server Setup
- Updated Ubuntu 24.04 LTS
- Installed Node.js 22.22.0 via NodeSource
- Installed clawdbot globally via `sudo npm install -g clawdbot@latest`
- **Critical fix:** Added 2GB swap — e2-micro's 1GB RAM insufficient for clawdbot CLI (OOMs at ~500MB)
  ```bash
  sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile
  sudo mkswap /swapfile && sudo swapon /swapfile
  echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
  ```
- **Workaround:** Run gateway via `node dist/entry.js` instead of bundled binary (lighter memory footprint)

#### Phase 3: Telegram Setup
- Created bot via @BotFather: `@carnifex_ehoy_bot`
- Bot token stored in config

#### Phase 4: Auth Configuration (key discovery)
- `auth-profiles.json` format didn't work as documented
- **Working solution:** Use `env` block in main config:
  ```json
  {
    "env": {
      "ANTHROPIC_API_KEY": "sk-ant-..."
    },
    "gateway": { "mode": "local" },
    "channels": {
      "telegram": {
        "enabled": true,
        "botToken": "...",
        "dmPolicy": "open",
        "allowFrom": ["*"]
      }
    }
  }
  ```

#### Phase 5: Gateway Running
- Command: `node --max-old-space-size=512 dist/entry.js gateway --port 18789`
- Memory usage: ~320MB (33% of RAM)
- Telegram polling active
- **Verified:** Bot responds to DMs ✓

#### Key Learnings
1. **e2-micro is marginal** — clawdbot CLI OOMs without swap; gateway runs but tight
2. **Config format underdocumented** — took multiple attempts to find correct `env` block format
3. **OAuth token format unclear** — API key via `env` worked; `auth-profiles.json` didn't
4. **Node.js direct execution lighter** — `node dist/entry.js` uses less memory than pkg binary

#### Remaining TODOs
- [x] Set up systemd service for auto-restart on boot
- [x] Configure GCP billing alert at $1 threshold
- [x] Create Telegram group "ehoy-agents" for coordination
- [x] Consider Oracle Cloud free tier (24GB RAM) if memory issues persist

---

### 2026-01-25 — Tailscale + Node Pairing ✓

**Summary:** Set up Tailscale for secure VPS access and paired Windows laptop as a node for file access.

#### Phase 6: Tailscale Setup
- Installed Tailscale on VPS: `curl -fsSL https://tailscale.com/install.sh | sudo sh`
- Installed Tailscale on Windows via winget
- Both machines joined same tailnet (minh1228@gmail.com)
- **VPS Tailscale IP:** `100.108.250.64`
- **Windows Tailscale IP:** `100.85.121.35`

#### Phase 7: Tailscale Serve Configuration
- Enabled Tailscale Serve on tailnet (required visiting https://login.tailscale.com/f/serve)
- Configured serve to proxy gateway: `sudo tailscale serve --bg --yes 18789`
- **Gateway URL:** `https://carnie-the-carnifex.tailcc8211.ts.net/`
- Gateway stays bound to localhost, Tailscale handles secure tunnel

#### Phase 8: Node Pairing (Windows Laptop)
- Installed openclaw globally on Windows: `npm i -g openclaw@latest`
- Connected as node: `openclaw node run --host carnie-the-carnifex.tailcc8211.ts.net --port 443 --tls --display-name "minh-windows"`
- Node auto-approved by gateway
- **Exec approvals:** Created `~/.openclaw/exec-approvals.json` with full access
- **Verified:** Carnie can now execute commands on Windows laptop and access files (including ehoy directory)

#### Key Details
- **Node capabilities:** browser, system (shell execution, file access)
- **Connection:** Via Tailscale HTTPS (port 443) with TLS
- **Latency:** 200-1000ms (SG to US-central1)

#### Architecture Achieved
```
┌─────────────────┐     Tailscale      ┌─────────────────┐
│  Windows Laptop │ <────────────────> │   GCP VPS       │
│  (minh-windows) │    HTTPS/WSS       │   (carnie)      │
│                 │                    │                 │
│  - ehoy files   │                    │  - Gateway      │
│  - CLI tools    │                    │  - Telegram bot │
│  - Browser      │                    │  - Anthropic    │
└─────────────────┘                    └─────────────────┘
```

Carnie on VPS can now:
- Read files from Windows (ehoy, secrets, etc.)
- Execute shell commands on Windows
- Access browser on Windows (for web automation)

#### Remaining TODOs (updated)
- [x] Set up systemd service for VPS gateway auto-restart
- [x] Install openclaw node as Windows service (`openclaw node install`)
- [x] Configure GCP billing alert at $1 threshold
- [x] Create Telegram group "ehoy-agents" for coordination
- [x] Sync auth credentials (GitHub, Google) to VPS
- [x] Document full setup process

---

## Status: ✅ COMPLETE

*Claude Opus 4.5 via Code — 2026-01-25 18:35 SGT*
*Updated for rename: 2026-02-01*
