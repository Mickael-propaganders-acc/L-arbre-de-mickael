
### 2026-02-06 22:00 — 23:20 (Session with Carnie)

**Infrastructure Complete:**
- ✅ Peter VPS created: `peter-bot-hud` project, `34.168.152.228`, `us-west1-a`
- ✅ OpenClaw v2026.2.3-1 installed and configured
- ✅ Tailscale installed: `100.82.177.30`
- ✅ Slack integration working (Socket Mode)
- ✅ Gateway running as systemd service

**SSH Access Debugged:**
- Initial `Permission denied` errors from Carnie
- Root cause: Carnie's key was `google_compute_engine`, not standard `id_ed25519`
- Fixed with SSH config: `~/.ssh/config` on Carnie pointing to correct key
- Carnie now has `ssh peter` alias working

**Skills Installed on Peter (11 ready):**
- ClawHub/bundled: 1password, clawhub, github, healthcheck, skill-creator, slack, tmux, weather
- Custom (copied from Carnie): gog, slack-custom, remindme-custom

**Workspace Files Created:**
- `AGENTS.md` — Operating instructions (simplified from Carnie)
- `SOUL.md` — Peter's personality (practical, efficient)
- `USER.md` — Jay's profile (HUD CEO, SF, PST)
- `TOOLS.md` — Local notes template
- `IDENTITY.md` — Peter's identity + Slack user ID

**Identity Bug Fixed:**
- Peter was receiving messages but replying `NO_REPLY` to everything
- Root cause: Peter didn't know his own Slack user ID (`U0ADNFJRMRS`)
- He thought mentions of himself were for Carnie
- Fixed by adding Slack user ID to IDENTITY.md

**GitHub Bot Setup:**
- Created GitHub App: `hud-ai-agents` (App ID: 2811860)
- Installation ID: 108494799 (all repos on menhguin)
- Both Carnie and Peter authenticated as `hud-ai-agents[bot]`
- Created wrapper scripts: `ghbot` and `git-as-bot`
- Tokens auto-refresh (cached 50 min, refresh when stale)
- Files at `~/.config/github-app/` on both bots

**1Password (added by Minh via Claude Code):**
- `GitHub App - hud-ai-agents` (API Credential) — App ID, Client ID
- `GitHub App - hud-ai-agents Private Key` (Secure Note) — PEM key
- Tagged: `hud, github, api, infra`
- Carnie can retrieve:
  ```
  op read "op://Work/GitHub App - hud-ai-agents/credential"
  op read "op://Work/GitHub App - hud-ai-agents Private Key/notesPlain"
  ```

**Incidental Wins:**
- Skills cleanup: Merged slack-local + slack-tools → slack-custom
- Renamed remind-me → remindme-custom
- Removed broken skills: exa, slack-context-memory, attio-mcp
- Documented custom vs ClawHub skills in TOOLS.md

**Still TODO:**
- [ ] Peter responding to @mentions (identity fix deployed, needs test)
- [ ] Restore/document default onboarding for Jay
- [ ] Attio CRM integration
- [ ] Gmail/Calendar (gog) setup for Jay's account

**Key Learnings:**
1. Slack bots need their user ID in workspace context to recognize mentions
2. GitHub Apps are overkill for personal bot use but we made it elegant
3. SSH key naming matters — check actual key path, not assumed defaults
4. `requireMention: false` means bot sees ALL messages — needs good identity awareness
