# Clawdbot (Carnifex) Reference

Quick reference for operating the clawdbot VPS. For setup history, see task #277.

---

## Architecture

```
┌─────────────────┐     Tailscale      ┌─────────────────┐
│  Windows Laptop │ <───────────────── │   GCP VPS       │
│  (minh-windows) │    HTTPS/WSS       │   (clawdbot)    │
│                 │                    │                 │
│  - ehoy files   │                    │  - Gateway      │
│  - CLI tools    │                    │  - Telegram bot │
│  - Browser      │                    │  - Anthropic    │
└─────────────────┘                    └─────────────────┘
```

**Roles:**
- **ehoy** = Swarmlord (metacognition, coordination, memory)
- **clawdbot** = Carnifex (external retrieval, integrations, always-on)

---

## Connection Details

| Property | Value |
|----------|-------|
| GCP Project | `clawdbot-carnifex` |
| Instance | `clawdbot` |
| Zone | `us-central1-a` |
| Machine | e2-micro (1GB RAM, 30GB disk) |
| External IP | `34.71.220.168` |
| Tailscale IP | `100.108.250.64` |
| Tailscale hostname | `clawdbot.tailcc8211.ts.net` |
| Gateway port | `18789` |
| Telegram bot | `@carnifex_ehoy_bot` |

---

## SSH Access

**Preferred method (uses gcloud auth):**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="<command>"
```

**Interactive session:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a
```

**Via Tailscale (requires SSH key setup):**
```bash
ssh minh1@100.108.250.64
```

---

## Config File

**Location:** `~/.clawdbot/clawdbot.json`

**Read config:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="cat ~/.clawdbot/clawdbot.json"
```

**Update config (CLI):**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="clawdbot config set <path> '<value>'"
```

### Config Structure

```json
{
  "env": {
    "ANTHROPIC_API_KEY": "sk-ant-..."
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "moonshot/kimi-k2.5",
        "fallbacks": ["anthropic/claude-opus-4-5"]
      }
    }
  },
  "channels": {
    "telegram": {
      "enabled": true,
      "botToken": "...",
      "dmPolicy": "allowlist",
      "allowFrom": [505689832]
    }
  },
  "gateway": {
    "mode": "local",
    "auth": { "token": "..." },
    "tailscale": { "mode": "serve" }
  }
}
```

### Model Configuration

**Set primary model:**
```bash
clawdbot config set agents.defaults.model.primary "anthropic/claude-opus-4-5"
```

**Set fallback model:**
```bash
clawdbot config set agents.defaults.model.fallbacks '["anthropic/claude-opus-4-5"]'
```

**Valid Anthropic model IDs:**
- `anthropic/claude-opus-4-5` (latest Opus)
- `anthropic/claude-sonnet-4-20250514`
- `anthropic/claude-3-5-sonnet-20241022`

---

## Gateway Management

**Check if running:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="pgrep -f entry.js"
```

**View logs:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="tail -50 /tmp/gateway.log"
```

**Health check:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="clawdbot doctor"
```

**Kill gateway:**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a --command="pkill -f entry.js"
```

**Start gateway (memory-constrained):**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a -- "bash -c 'cd /usr/lib/node_modules/clawdbot && setsid node --max-old-space-size=512 dist/entry.js gateway --port 18789 </dev/null >/tmp/gateway.log 2>&1 &'"
```

**Restart (kill + start):**
```bash
gcloud compute ssh clawdbot --zone=us-central1-a -- "bash -c 'pkill -f entry.js; sleep 2; cd /usr/lib/node_modules/clawdbot && setsid node --max-old-space-size=512 dist/entry.js gateway --port 18789 </dev/null >/tmp/gateway.log 2>&1 &'"
```

---

## Debugging

### Common Issues

**"Unknown model" error:**
- Model ID format wrong. Use `anthropic/claude-opus-4-5` not `claude-opus-4-5-latest`
- Check valid IDs in config section above

**Gateway OOM / won't start:**
- e2-micro only has 1GB RAM
- Always use `--max-old-space-size=512` flag
- Check swap: `free -h` (should show 2GB swap)

**SSH permission denied:**
- Use `gcloud compute ssh` instead of direct SSH
- Or set up SSH key: `gcloud compute config-ssh`

**Config not applying:**
- Config changes require gateway restart
- Use the restart command above after `clawdbot config set`

### Useful Commands

```bash
# Check memory usage
gcloud compute ssh clawdbot --zone=us-central1-a --command="free -h"

# Check disk space
gcloud compute ssh clawdbot --zone=us-central1-a --command="df -h"

# List running node processes
gcloud compute ssh clawdbot --zone=us-central1-a --command="ps aux | grep node"

# Check Tailscale status
gcloud compute ssh clawdbot --zone=us-central1-a --command="tailscale status"

# View Tailscale serve config
gcloud compute ssh clawdbot --zone=us-central1-a --command="tailscale serve status"
```

---

## Node Pairing (Windows)

The Windows laptop runs as a clawdbot node, allowing the VPS to execute commands and read files locally.

**Start node on Windows:**
```powershell
clawdbot node run --host clawdbot.tailcc8211.ts.net --port 443 --tls --display-name "minh-windows"
```

**Node capabilities:** browser, system (shell execution, file access)

**Exec approvals:** `~/.clawdbot/exec-approvals.json`

---

## Key Learnings

1. **e2-micro is marginal** — clawdbot CLI OOMs without swap; gateway runs but tight
2. **Config format underdocumented** — API key via `env` block works; `auth-profiles.json` doesn't
3. **Node.js direct execution lighter** — `node dist/entry.js` uses less memory than pkg binary
4. **Backgrounding via SSH is tricky** — use `setsid` with redirects, not plain `nohup`

---

*Last updated: 2026-01-29*
