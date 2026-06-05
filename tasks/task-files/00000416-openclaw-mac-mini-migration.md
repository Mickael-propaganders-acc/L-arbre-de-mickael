# Task #00000416: OpenClaw Mac Mini Migration Playbook

## Context

Migrating OpenClaw instances from GCP VMs (or other hosts) to Mac Minis. First migration: Peter Bot from GCP (`34.168.152.228`) to Mac Mini (`peters-mac-mini`, `100.108.83.55`). Next: Carnie from GCP VPS to a Mac Mini (Minh's old mini, `minhs-mac-mini`).

## Final Working Procedure (Peter Migration, 2026-02-22)

### Prerequisites on Mac Mini
1. **Homebrew**: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` + add to PATH
2. **Core packages**: `brew install node tailscale git gh`
3. **Tailscale app** from Mac App Store (better than brew for VPN permissions)
4. **GitHub auth**: `gh auth login` (HTTPS + browser flow)
5. **SSH enabled**: System Settings → General → Sharing → Remote Login ON
6. **Default browser**: Chrome (for OAuth flows)

### Migration Steps
1. **Install OpenClaw**: `npm install -g openclaw && openclaw setup`
2. **Clone workspace from GitHub**: `rm -rf ~/.openclaw/workspace && git clone <repo-url> ~/.openclaw/workspace`
3. **Copy config from source** (has API keys/tokens not in git):
   - Set up SSH key: `ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519`
   - Add key to source host (from a machine that already has SSH access)
   - `scp <user>@<source>:~/.openclaw/openclaw.json ~/.openclaw/openclaw.json`
4. **Fix workspace path in config**: `sed -i '' 's|/home/<old-user>/.openclaw/workspace|/Users/<new-user>/.openclaw/workspace|g' ~/.openclaw/openclaw.json`
5. **Disable gateway auth** (loopback-only, prevents pairing hell):
   - Edit `~/.openclaw/openclaw.json` → set `gateway.auth` to `{"mode": "none"}`
   - OR: `openclaw config set gateway.auth.mode none`
6. **Clear stale identity/devices**: `rm -rf ~/.openclaw/devices ~/.openclaw/identity`
7. **Install + start gateway**: `openclaw gateway install && openclaw gateway start`
8. **Copy cron jobs**: `mkdir -p ~/.openclaw/cron && scp <user>@<source>:~/.openclaw/cron/jobs.json ~/.openclaw/cron/jobs.json`
9. **Restart gateway to load crons**: `openclaw gateway restart`
10. **Verify**: `openclaw status && openclaw cron list`
11. **Test**: Send a message to the bot in its Slack channel

### Post-Migration
- Kill the old GCP/VPS instance once confirmed working
- Update Tailscale names if needed
- Update documentation (TOOLS.md, MEMORY.md, etc.)

---

## Errors Encountered & Lessons Learned

### 1. TLS / Self-Signed Certificate Rejection
**Error:** `node host gateway connect failed: self-signed certificate`
**Context:** Tried connecting Mac Mini as a node to Carnie's VPS gateway (which has TLS enabled with self-signed cert)
**Fix:** `NODE_TLS_REJECT_UNAUTHORIZED=0` env var prefix, or `--tls-fingerprint` flag
**Lesson:** This was a red herring — Peter shouldn't be a node of Carnie, he's his own instance.

### 2. Device Token Mismatch (Node Pairing)
**Error:** `unauthorized: device token mismatch (rotate/reissue device token)`
**Context:** Tried `openclaw node run` to connect Mac Mini as a node to Carnie's gateway. Even after `rm node.json` and fresh `--node-id`, kept failing.
**Root Cause:** `openclaw setup` had already registered the Mac Mini as its own gateway instance. Its device identity was for its own gateway, not Carnie's.
**Lesson:** Don't try to make an independent OpenClaw instance into a node of another. If the bot needs its own Slack presence and agent, it should be standalone.

### 3. SSH Public Key Auth on GCP
**Error:** `Permission denied (publickey)` when trying `ssh-copy-id`
**Context:** GCP VMs only allow pubkey auth, no passwords. `ssh-copy-id` uses password auth to install the key.
**Fix:** Used Carnie's existing SSH access to add the Mac Mini's pubkey to `~/.ssh/authorized_keys` on the GCP box.
**Lesson:** When migrating between hosts, use an already-authenticated machine as a bridge to set up SSH keys.

### 4. Smart Quotes from Slack
**Error:** `dquote>` prompt in terminal
**Context:** Copy-pasting commands from Slack rendered `"` as `"` (smart quotes)
**Fix:** Use single quotes in commands shared via chat, or tell user to re-type quotes
**Lesson:** Always use single quotes when posting commands in Slack/chat apps.

### 5. Gateway Auth / Device Pairing Hell (BIGGEST ISSUE)
**Error:** `pairing required` on every CLI command after gateway restart
**Context:** Copied `openclaw.json` from GCP which had GCP's `gateway.auth.token`. Every gateway restart regenerated the device store, invalidating the CLI's cached device identity.
**Root Cause:** The gateway loads `devices/paired.json` into memory at startup. When restarting after config migration:
  - Old GCP auth token in config doesn't match new gateway's expectations
  - Deleting `devices/` + `identity/` fixes it momentarily, but next restart regenerates everything again
  - The gateway doesn't hot-reload `paired.json` from disk
  - `openclaw setup` / `openclaw onboard` don't actually re-pair the CLI device
**Fix:** Set `gateway.auth.mode` to `"none"` for loopback-only gateways. This eliminates device auth entirely. No security impact since the gateway only listens on `127.0.0.1`.
**Lesson:** For standalone loopback gateways, disable auth from the start. Only use gateway auth when the gateway is exposed via Tailscale/reverse proxy.

### 6. GitHub Password Auth Deprecated
**Error:** `fatal: Authentication failed` when cloning via HTTPS with password
**Fix:** Use `gh auth login` first, then `gh repo clone` or regular `git clone` (gh handles token injection)
**Lesson:** Always set up `gh` CLI auth before git operations on fresh machines.

---

## Checklist for Carnie's Mac Mini Migration

When migrating Carnie from GCP VPS to Mac Mini, follow the procedure above with these specifics:

- [ ] **Repo:** `git clone https://github.com/menhguin/carnie-the-carnifex.git ~/.openclaw/workspace`
- [ ] **Config:** SCP from VPS (`100.108.250.64` / `carnie-the-carnifex`)
- [ ] **Gateway auth:** Set to `"none"` BEFORE first start (loopback only)
- [ ] **Gateway bind:** Change from `"tailnet"` to `"loopback"` (Mac Mini won't serve remote nodes initially)
  - If remote node access needed later, set up TLS + auth properly
- [ ] **Cron jobs:** Copy `~/.openclaw/cron/jobs.json`
- [ ] **Node connections:** MacBook node currently connects to VPS gateway — will need reconfiguration to point at Mac Mini's gateway (with TLS + tailnet bind)
- [ ] **Slack tokens:** Same tokens, just copy config
- [ ] **Extensions:** Check if `openclaw-supermemory` extension needs migration (currently broken anyway)
- [ ] **Kill VPS** after confirmed working
- [ ] **Tailscale rename:** Update device names for clarity

---

## Backup & Fallover Protocol

### Daily Backup (Both Agents)
Add to daily review cron prompt as a final phase:
1. `cd ~/.openclaw/workspace && git add -A && git commit -m "daily backup $(date +%Y-%m-%d)" && git push`
2. SCP `openclaw.json` to GCP fallback: `scp ~/.openclaw/openclaw.json <user>@<gcp-ip>:~/.openclaw/openclaw.json`
3. SCP `cron/jobs.json` to GCP: `scp ~/.openclaw/cron/jobs.json <user>@<gcp-ip>:~/.openclaw/cron/jobs.json`

Also keep a system-level `git pull` cron on GCP as belt-and-suspenders:
```
0 6 * * * cd ~/.openclaw/workspace && git pull --quiet >> ~/.openclaw/logs/git-sync.log 2>&1
```

### Manual Failover Procedure
**Mac Mini down → activate GCP:**
```bash
ssh <user>@<gcp-ip> 'cd ~/.openclaw/workspace && git pull && openclaw gateway start'
```

**Mac Mini back → deactivate GCP:**
```bash
ssh <user>@<gcp-ip> 'openclaw gateway stop'
```

### GCP Cost Optimization
- Keep GCP VM on free tier (e2-micro) — just runs Tailscale + daily git pull
- Scale up machine type only if failover is needed for extended period
- Gateway stays stopped unless failover activated

### Peter-specific
- GCP: `peter-gcp-vps` (`100.82.177.30`), user `minh1`
- Mac Mini: `peters-mac-mini` (`100.108.83.55`), user `peterbot`
- System crontab on GCP: daily `git pull` at 6am UTC
- Gateway stopped on GCP (Slack token conflict if both run)

### Carnie-specific (TODO)
- [ ] Implement same backup phase in Carnie's daily review/heartbeat
- [ ] Set up system crontab on Carnie's future GCP fallback (or keep current VPS as fallback when migrating to Mac Mini)

---

### Key Differences from Peter Migration
- Carnie has TLS enabled + tailnet bind (for MacBook node access) — more complex than loopback
- Carnie has existing node pairings (MacBook, Windows) that need re-establishing
- Carnie has more cron jobs and extensions
- May need to keep VPS running longer as fallback during transition

---

## Progress

### 2026-02-22 13:00-14:18 PST — Peter Migration Complete ✅
- Migrated Peter Bot from GCP VM to Mac Mini
- Slack connected and responding
- Cron jobs (2x daily review + Vedansh reminder) confirmed working
- CLI pairing fixed by disabling gateway auth (loopback-only)
- GCP VM still running as fallback — shut down after 24h observation

*by Carnie the Carnifex — 2026-02-22 14:18*
