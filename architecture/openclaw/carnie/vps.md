# Carnie VPS (GCP) — Cold Fallback

*Last verified: 2026-04-03*

**Status: COLD FALLBACK** (since 2026-03-29). Primary host is now Mac Mini — see `mac-mini.md` (this directory).

GCP e2-micro retained as emergency fallback if Mac Mini is unreachable.

For shared infrastructure, see `../shared-infra.md`. For troubleshooting, see `troubleshooting.md` (this directory).

---

## Fallback Activation Protocol

**When to activate:** Mac Mini gateway is down AND cannot be fixed via SSH (power outage, hardware failure, network down).

**Steps:**

1. **Pull latest workspace** (VPS workspace may be stale):
   ```bash
   cd ~/.openclaw/workspace && git pull origin main
   cd ehoy && git pull origin main
   cd ../ehoy-data && git pull origin main
   ```

2. **Start gateway:**
   ```bash
   sudo systemctl enable openclaw
   sudo systemctl start openclaw
   ```

3. **Verify channels:**
   ```bash
   tail -20 /tmp/openclaw/openclaw.log  # Check Slack + Telegram connected
   ```

4. **⚠️ Ensure Mac Mini gateway is STOPPED** — Slack token conflict if both run.

**Deactivation** (when Mac Mini is back):
1. Stop VPS: `sudo systemctl stop openclaw && sudo systemctl disable openclaw`
2. Start Mac Mini: `ssh minh@100.67.86.52 '/opt/homebrew/bin/openclaw gateway start'`

**Known stale items on VPS:**
- npm globals owned by root (auto-update blocked)
- Workspace/ehoy repos drift behind Mac Mini — always `git pull` before activating
- Cron jobs may be stale — SCP fresh `jobs.json` from Mac Mini if needed:
  `scp minh@100.67.86.52:~/.openclaw/cron/jobs.json ~/.openclaw/cron/jobs.json`

---

## Connection Details

| Property | Value |
|----------|-------|
| GCP Project | `clawdbot-carnifex` (display: "Carnie the Carnifex") |
| Instance | `carnie-the-carnifex` |
| Zone | `us-central1-a` |
| Machine | e2-micro (1GB RAM, 30GB disk) — downsized from e2-standard-2 on 2026-03-29 (free tier) |
| External IP | `104.154.236.93` (ephemeral — changes on stop/start) |
| Tailscale IP | `100.108.250.64` |
| Tailscale hostname | `carnie-gcp-vps.tailcc8211.ts.net` |
| Gateway port | `18789` (WSS, TLS with self-signed cert) |
| Gateway bind | `tailnet` (Tailscale IP, not loopback) |
| Telegram bot | `@carnifex_ehoy_bot` |
| Slack workspace | ehoy (menhguin) — see `../../slack.md` for channel IDs |
| Systemd service | `openclaw.service` |
| Node connections | MacBook (minh-macbook) — active. Peter Mac Mini disconnected (migrated to standalone gateway 2026-03-23) |
| Auto-update status | ❌ Blocked — npm global dir owned by root, user process can't write. Needs `sudo npm i -g openclaw@latest` or `chown` fix |

*Note: GCP project ID is immutable (`clawdbot-carnifex`), but display name and VM instance were renamed (2026-01-30).*

---

## SSH Access

**Preferred method (uses gcloud auth):**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="<command>"
```

**Interactive session:**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a
```

**Via Tailscale (requires SSH key setup):**
```bash
ssh minh1228_gmail_com@100.108.250.64
```

---

## Config File

**Location:** `~/.openclaw/openclaw.json`

**Read config:**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="cat ~/.openclaw/openclaw.json"
```

**Update config (CLI):**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="openclaw config set <path> '<value>'"
```

### Config & Model Configuration

**Query live:**
```bash
openclaw config get agents.defaults.model
openclaw config get channels
cat ~/.openclaw/openclaw.json | jq '.models'
```

**Set model:**
```bash
openclaw config set agents.defaults.model.primary "hud/claude-opus-4-6"
openclaw config set agents.defaults.model.fallbacks '["anthropic/claude-opus-4-6"]'
```

**Adding models not in OpenClaw's built-in catalog:**
If OpenClaw doesn't recognize a new model (error: "Unknown model"), add it as a custom model in `models.providers` in `openclaw.json`, then restart: `sudo systemctl restart openclaw`

---

## Gateway Management

Gateway runs as systemd service `openclaw.service` with auto-restart.

```bash
# Check status
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="systemctl status openclaw"

# View logs
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="tail -50 /tmp/openclaw/openclaw.log"

# Health check
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="openclaw doctor"

# Stop / Start / Restart
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="sudo systemctl stop openclaw"
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="sudo systemctl start openclaw"
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="sudo systemctl restart openclaw"
```

---

## Node Pairing

### MacBook (Minh-Macbook-Pro-Behemoth) — Active

**Status:** ✅ Connected via TLS WebSocket (wss://)

**Config:** `~/.openclaw/node.json`
```json
{
  "version": 1,
  "nodeId": "ce3aeb1d-8997-4c43-8a37-b7dbcd3c31fe",
  "displayName": "Minh-Macbook-Pro-Behemoth",
  "gateway": {
    "host": "100.108.250.64",
    "port": 18789,
    "tls": true
  }
}
```

**Self-signed cert workaround:** Gateway auto-generates a self-signed TLS cert. The Mac LaunchAgent plist includes `NODE_TLS_REJECT_UNAUTHORIZED=0` in `EnvironmentVariables`. Acceptable because traffic is encrypted + authenticated via Tailscale.

**Exec approval config:** `~/.openclaw/exec-approvals.json` on the Mac has `security: "full"`, `ask: "off"` so commands run headlessly. Carnie also needs `exec-approvals.json` with `ask: "off"` (at `~/.openclaw/exec-approvals.json` on Carnie) so it sends `ask: "off"` in system.run requests — otherwise `maxAsk` resolves to "on-miss" → approval required → "approval expired". See **v2026.3.13 changes** below.

**Capabilities:** browser, system (shell execution, file access)

**Verify from Carnie:**
```bash
openclaw nodes status
openclaw nodes run --node 'Minh-Macbook-Pro-Behemoth' --raw 'echo hello'
```

### Windows Laptop (minh-windows) — Legacy

**Status:** ⚠️ Disconnected (retired — migrated to Mac)

---

## Tailscale Configuration

**Current setup:** Direct WebSocket connections on port 18789 (no Tailscale Serve)

### Gateway Binding

```json
{
  "gateway": {
    "mode": "local",
    "bind": "tailnet",
    "auth": { "token": "..." }
  }
}
```

**Valid bind values:**
- `"tailnet"` — Bind to Tailscale IP (100.108.250.64) ✅ Current
- `"loopback"` — Bind to 127.0.0.1 (localhost only)
- `"lan"` — Bind to LAN IP (10.128.0.2)
- Omit field — Default to loopback

**Check current binding:**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="ss -tlnp | grep 18789"
# Should show: LISTEN ... 100.108.250.64:18789
```

### Tailscale Serve (Disabled)

Tailscale Serve was disabled because it proxies HTTPS → localhost with HTTP/2, which breaks WebSocket upgrade for node connections.

**Disable command (if accidentally re-enabled):**
```bash
gcloud compute ssh carnie-the-carnifex --project=clawdbot-carnifex --zone=us-central1-a --command="sudo tailscale serve reset"
```

**Current architecture:** Nodes connect directly via `wss://100.108.250.64:18789` (TLS with self-signed cert, no Tailscale Serve proxy)

---

## Workspace

**Location:** `~/.openclaw/workspace/` (absolute: `/home/minh1228_gmail_com/.openclaw/workspace/`)
**Backup repo:** `github.com/menhguin/carnie-the-carnifex`

**TOOLS.md symlink:** Points to `ehoy/.claude/claude.md` — the universal entrypoint.
```bash
cd ~/.openclaw/workspace && ln -sf ehoy/.claude/claude.md TOOLS.md
```

---

## Skills

**Query live:**
```bash
openclaw skills                           # all skills (bundled + workspace)
ls ~/.openclaw/workspace/skills/          # workspace skills
npx clawhub update --all                  # update ClawHub skills
```

Weekly auto-update cron job: `weekly-update-openclaw-clawhub` (Sundays, posts to #automations).

**ClawHub update command:** `cd ~/.openclaw/workspace && npx clawhub update --all` (no login needed).

---

## Cron Jobs

**Query live:**
```bash
openclaw cron list
```

Convention: all recurring crons should use `America/Los_Angeles` timezone (auto-handles DST).
For delivery format and best practices, see `shared-infra.md` → Cron Best Practices.

---

## Key Learnings

1. **Downsized to e2-micro (free tier)** — 1GB RAM, sufficient for cold fallback. Previously e2-standard-2.
2. **Config format underdocumented** — API key via `env` block works; `auth-profiles.json` doesn't
3. **Systemd is the way** — auto-restart, proper logging, no SSH backgrounding hacks
4. **openclaw doctor auto-migrates** — config and state dirs migrated automatically
5. **Carnie's service account has limited GCP scopes** — Can't create projects/VMs. Use local Claude Code for infrastructure tasks (gcloud project create, billing, VM creation). Carnie can SSH into existing VMs.

---

## Known Issues

### npm global dir EACCES — auto-update blocked (2026-03-22)

**Status:** active  
**Symptom:** OpenClaw auto-update silently fails; VPS stays on stale version  
**Error:** `EACCES: permission denied` on `/usr/lib/node_modules/openclaw`  
**Affects:** Carnie VPS (GCP)  

**Mechanism:** OpenClaw is installed globally via `sudo npm i -g`, so `/usr/lib/node_modules/openclaw` is owned by root. The gateway process runs as `minh1228_gmail_com` and can't write to the root-owned npm dir. `update-check.json` shows it detected v2026.3.22 and attempted install at 14:05 PDT on 2026-03-23, but silently failed. Peter (Homebrew install, user-owned) auto-updated successfully because Homebrew dirs are user-owned.

**Workaround:** `sudo chown -R minh1228_gmail_com:minh1228_gmail_com /usr/lib/node_modules/openclaw` or `sudo npm i -g openclaw@latest`.

**Obsolescence signal:** Run `openclaw --version` on VPS after a known release. If it matches latest, auto-update is working.

---

### v2026.3.13 breaking changes — TLS, plist env, exec approval (2026-03-17)

**Status:** resolved  
**Symptom:** Node connections fail with TLS errors; exec commands fail with "approval expired"  
**Error:** `self-signed certificate` / `approval expired` / `ws:// rejected for non-loopback`  
**Affects:** Carnie VPS + MacBook node (v2026.3.13)  

**Mechanism:** Three simultaneous regressions in v2026.3.13:
- Rejects plain `ws://` for non-loopback URLs — must use `wss://` in `openclaw.json` gateway.remote.url
- Plist no longer includes `NODE_TLS_REJECT_UNAUTHORIZED=0` — uses `NODE_EXTRA_CA_CERTS`/`NODE_USE_SYSTEM_CA` instead; Carnie's self-signed cert requires manually re-adding `NODE_TLS_REJECT_UNAUTHORIZED=0` to the plist EnvironmentVariables block
- Exec approval flow changed: `DEFAULT_ASK_FALLBACK = "deny"`, requires approval socket; headless fix is `defaults.askFallback: "full"` in exec-approvals.json (but this alone isn't enough)
- **Root cause of "approval expired":** Both Carnie AND Mac must have `exec-approvals.json` with `defaults.ask: "off"`. The gateway uses `maxAsk(carnie_ask, mac_ask)` — if Carnie has no exec-approvals.json, it defaults to "on-miss", overriding Mac's "off"
- `node.json` gets overwritten on service restart — if it has stale `tls: false`, delete it and let service recreate it from plist `--tls` arg

**Workaround:** All three issues are fixed on Mac Mini (primary host). VPS retains the fixes in config. See `troubleshooting.md` for step-by-step.

**Obsolescence signal:** If OpenClaw versions past v2026.3.13 restore backward-compatible defaults for TLS and exec approval, these workarounds can be removed. Test: fresh node pairing without manual `NODE_TLS_REJECT_UNAUTHORIZED` or `exec-approvals.json` edits.
