# Task #00000308: Set Up Peter (OpenClaw for Jay)

## Prompt

Set up "Peter" — an OpenClaw instance for Jay (HUD CEO) to automate his work:
- Finding/sourcing leads
- Monitoring inboxes  
- Adding to CRM (Attio)
- Reminders and follow-ups
- Eventually: email automation

**Slack Channel:** #work-peter-setup (C0ADLG386VA)

### Phase 1: Cleanup & Documentation
- General best practices cleanup in Carnie's workspace
- Document the VPS setup/debugging flow more clearly
- Make workspace files more modular for easy cloning
- Identify what to migrate vs what's ehoy-specific

### Phase 2: Decide Migration Scope
- USER.md → Jay's version (standard onboarding)
- AGENTS.md → Simplified version (remove ehoy-specific)
- SOUL.md → Keep core, maybe adjust vibe
- Skills → CRM, email, search likely needed
- Config → Fresh OpenClaw config for peter

### Phase 3: Infrastructure Setup
- Set up new GCP VPS (same setup as Carnie)
- Configure for #work-peter-setup channel
- New Slack bot registration for peter
- Set up GitHub account for peter

### Phase 4: Core Integrations
- Attio CRM access (Carnie already has this integrated)
- Notion (workspace/docs)
- Ashby (recruiting) access
- Resend (email sending)
- Brave web search
- Gmail + Calendar (via gog skill)

### Phase 5: Security & Email
- 1Password setup for secure credential management
- Gmail access (requires tighter security first)

### Phase 6: Advanced Tools (Later)
- Deep research: Parallel, Sixtyfour integration
- Mac Mini setup at HUD office

**Technical Notes:**
- Model: `anthropic/claude-opus-4-5` primary, `moonshot/kimi-k2.5` fallback
- GCP VPS (same region as Carnie)
- Slack as primary interface

**Reference — Carnie's Current Integrations:**
- Attio: `ATTIO_API_KEY`
- Resend: `RESEND_API_KEY`
- Brave: `BRAVE_API_KEY`
- Exa: `EXA_API_KEY`
- OpenAI: `OPENAI_API_KEY`

## Verification

- [ ] Peter VPS responds to `openclaw status`
- [ ] Peter Slack bot responds in channel
- [ ] Attio integration working (`curl` test to API)
- [ ] USER.md contains Jay's info
- [ ] AGENTS.md is ehoy-free / simplified

## Progress

### 2026-02-06 17:30
**Started:** Task file created. Carnie monitoring #work-peter-setup with `requireMention: false`.

### 2026-02-06 19:30
**Skills cleanup complete.** Consolidated slack skills, documented custom vs ClawHub skills.

**GCP Setup - Needs Local Agent (Carnie lacks project creation permissions)**

Create GCP project and VM for Peter:

```bash
# 1. Create project
gcloud projects create peter-bot --name="Peter Bot"

# 2. Link billing (get billing account ID with: gcloud billing accounts list)
gcloud billing projects link peter-bot --billing-account=<BILLING_ACCOUNT_ID>

# 3. Enable Compute Engine
gcloud services enable compute.googleapis.com --project=peter-bot

# 4. Create VM (same specs as Carnie)
gcloud compute instances create peter-bot \
  --project=peter-bot \
  --zone=us-west1-a \
  --machine-type=e2-standard-2 \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --boot-disk-size=30GB \
  --tags=http-server,https-server

# 5. SSH in and install OpenClaw
gcloud compute ssh peter-bot --project=peter-bot --zone=us-west1-a

# On VM:
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo npm install -g openclaw
openclaw onboard
```

**After VM is up, Carnie will:**
- Configure OpenClaw (model, Slack token, API keys)
- Create workspace files (AGENTS.md, SOUL.md, USER.md for Jay)
- Test Slack integration

**Slack Setup (Minh doing manually):**
- Create app at api.slack.com
- Bot name: Peter
- Scopes: app_mentions:read, channels:history, channels:read, chat:write, chat:write.public, groups:history, groups:read, im:history, im:read, im:write, users:read, reactions:read, reactions:write, pins:read, pins:write, files:read, files:write, channels:join
- Get bot token (xoxb-...)

### 2026-02-07 03:50 (SGT)
**GCP Setup Complete (Claude Code agent)**

**Project:** `peter-bot-hud` (note: `peter-bot` was taken globally, used `peter-bot-hud` instead)
**Billing:** Linked to `01981B-E64475-523D66` (My Billing Account)
**VM:** `peter-bot` in `us-west1-a`, `e2-standard-2`, Ubuntu 22.04, 30GB disk
**External IP:** `34.168.152.228`
**Internal IP:** `10.138.0.2`

**Installed:**
- Node.js v22.22.0
- OpenClaw v2026.2.3-1

**`openclaw status` output:** Healthy. Gateway/systemd services not yet installed (expected — needs `openclaw onboard` interactive setup). Default model set to `claude-opus-4-5` (200k ctx). No channels configured yet. No sessions active.

**Security notes from status:**
- CRITICAL: Gateway auth missing on loopback (expected pre-config)
- WARN: State dir group-writable (fix: `chmod 700 /home/minh1/.openclaw`)

**Errors:** None. All steps completed cleanly.

**Next steps (for Carnie/Minh):**
- Run `openclaw onboard` interactively on VM (requires Slack bot token + Anthropic API key)
- Configure gateway auth
- Fix state dir permissions: `chmod 700 /home/minh1/.openclaw`
- Set up Slack channel integration for #work-peter-setup
- SSH command: `gcloud compute ssh peter-bot --project=peter-bot-hud --zone=us-west1-a`

### 2026-02-07 04:10 (SGT)
**Full Configuration Complete (Claude Code agent)**

**Tailscale:** Connected as `peter-bot` — IP `100.82.177.30`
- Tailscale SSH enabled (`tailscale set --ssh`)
- Sees carnie-the-carnifex (100.108.250.64) and minhlaptop (100.85.121.35)

**OpenClaw configured:**
- API key: Set (ANTHROPIC_API_KEY)
- Model: `anthropic/claude-opus-4-5` primary, `moonshot/kimi-k2.5` fallback
- Gateway: local mode, auth token, systemd installed + enabled + running
- Workspace: `~/.openclaw/workspace`
- Sessions: `~/.openclaw/agents/main/sessions`
- Linger enabled (service survives SSH disconnect)
- Permissions fixed: `chmod 700 ~/.openclaw`

**Security audit:** 0 critical, 1 warn (reverse proxy headers — not applicable for local-only)

**Status:** Gateway running (systemd, pid active), 0 sessions, no channels configured yet

**Remaining for Carnie/Minh:**
- [ ] Create Slack bot app for Peter, get xoxb- token
- [ ] Configure Slack channel: `openclaw config set channels.slack.botToken '...'` + restart
- [ ] Carnie SSH test: `ssh minh1@100.82.177.30` via Tailscale
- [ ] Create workspace files (AGENTS.md, SOUL.md, USER.md for Jay)
- [ ] Test end-to-end: message in #work-peter-setup → Peter responds
