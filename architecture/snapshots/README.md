# Environment Snapshots

*Last verified: 2026-03-29*

Full-stack documentation of every machine in the ehoy ecosystem. Used for machine reproducibility, migration planning, and disaster recovery.

**Task origin:** #269 (Document full ehoy setup for machine reproducibility)

## Snapshot Checklist

When taking a new snapshot, capture these categories per machine:

### 1. System
- OS, version, arch, chip
- Hostname (local + Tailscale)
- Tailscale IP
- RAM, disk total/free
- User account

### 2. Package Managers
- Homebrew version + `brew list`
- npm version + `npm list -g --depth=0`
- pip/uv packages (if any)
- apt packages (Linux only)

### 3. OpenClaw
- Version
- Gateway config (bind, auth mode, TLS)
- Channels (Slack, Telegram)
- Service manager (systemd / LaunchAgent)
- Plugins/extensions + versions
- Workspace skills count + list
- Cron jobs (name, schedule, status)

### 4. Credentials / Env Vars
- List of env var keys in `openclaw.json` (NOT values — those live in 1Password)
- 1Password vault cross-reference
- GitHub bot auth (`hud-ai-agents` app)

### 5. SSH & Networking
- SSH config hosts
- Tailscale hostname / IP
- Authorized keys (which machines can SSH in)

### 6. Node Connections
- Connected nodes (for gateways)
- Gateway target (for nodes)
- `node.json` config
- exec-approvals.json config

### 7. LaunchAgents / Services
- `launchctl list | grep openclaw`
- systemd services (Linux)
- Auto-login, FileVault, pmset settings

### 8. Browser & Extensions
- Default browser
- Chrome extensions (if relevant)
- OpenClaw browser relay status

### 9. Slack Channels
- Channel IDs + requireMention settings
- Workspace info

### 10. Cron Jobs
- Full list with schedules, delivery targets, enabled/disabled

### 11. Workspace Structure
- Git remote
- Skill count + list
- Key symlinks (TOOLS.md, SOUL.md, USER.md)
- Submodules (ehoy, ehoy-data, peter-bot)

### 12. Non-Default Configs
- pmset overrides
- `.zshenv` / `.zshrc` customizations
- SSH config
- Any custom LaunchAgent plists

## Snapshot Files

| Date | File | Trigger |
|------|------|---------|
| 2026-03-29 | `2026-03-29-pre-mac-mini-migration.md` | Pre-migration baseline for Carnie Mac Mini migration (#557) |
| 2026-06-02 | `2026-06-02-token-cost-audit-w0.md` | W-0 token/cost audit — model rollout impact, top-20 cost threads, context-tier breakdown |

---

## When to Take a Snapshot

- Before/after any machine migration
- After major environment changes (new machine, OS upgrade, OpenClaw major version)
- Quarterly audit (fold into Claudesday if desired)
- After disaster recovery

## How

Run from any agent with SSH access to the target machines:
```bash
# Gather per-machine
ssh <host> 'sw_vers; brew list; node --version; npm list -g --depth=0; openclaw --version; openclaw cron list'
# Or on Linux:
cat /etc/os-release; apt list --installed 2>/dev/null; node --version; npm list -g --depth=0; openclaw --version
```
Then format into the snapshot template and save as `YYYY-MM-DD-<description>.md`.
