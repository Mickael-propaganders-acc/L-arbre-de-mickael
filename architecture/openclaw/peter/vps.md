# Peter VPS (GCP) — FALLBACK ONLY

*Last verified: 2026-04-03*

⚠️ **This is NOT Peter's primary host.** The VPS gateway is stopped. Peter runs on the Mac Mini.
→ For Peter debugging/operations, start at `mac-mini.md` (this directory).

This VPS exists as a cold fallback — only activate it when the Mac Mini is down.

For shared infrastructure, see `../shared-infra.md`. For troubleshooting, see `troubleshooting.md` (this directory).

---

## Connection Details

| Property | Value |
|----------|-------|
| GCP Project | `peter-bot-hud` |
| Instance | `peter-bot` |
| Zone | `us-west1-a` |
| Machine | e2-standard-2 (Ubuntu 22.04, 8GB RAM, 30GB disk) |
| External IP | `35.230.22.40` (was 34.168.152.228 before stop/start) |
| Tailscale IP | `100.82.177.30` |
| Tailscale name | `peter-gcp-vps` |
| User | `minh1` |
| OS | Linux 6.8.0 (x64) |
| Service manager | systemd |
| OpenClaw | v2026.2.9 |
| Model | `anthropic/claude-opus-4-6` |
| GitHub repo | `hud-evals/peter-bot` (private) |

**Status:** ⛔ Gateway stopped + systemd disabled — cold fallback only. Slack token conflict if both this and Mac Mini are running.

---

## SSH Access

**From Carnie:**
```bash
ssh peter  # Uses ~/.ssh/config alias (100.82.177.30, user minh1)
```

> **Note:** SSH alias `peter` is not configured on Carnie Mac Mini. Use direct: `ssh minh1@100.82.177.30`

**Via gcloud:**
```bash
gcloud compute ssh peter-bot --project=peter-bot-hud --zone=us-west1-a --command="<command>"
```

**Adding SSH keys to GCP VPS:**
```bash
# Via gcloud (easiest)
gcloud compute os-login ssh-keys add --key-file=~/.ssh/id_ed25519.pub --project=peter-bot-hud

# Or manually
echo "your-public-key" >> /home/minh1/.ssh/authorized_keys
```

**SSH Config (`~/.ssh/config` on Carnie):**
```
Host peter peter-bot 100.82.177.30
    HostName 100.82.177.30
    User minh1
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new
```

> **Gotcha:** SSH defaults to trying `id_rsa`, `id_ed25519`, etc. Peter's key is `google_compute_engine` — must specify with `-i` flag or via SSH config `IdentityFile`. Without this, you get `Permission denied (publickey)`.

---

## Slack Configuration

| Workspace | User ID |
|-----------|---------|
| HUD | `U0AEAGB58R5` |
| menhguin (old) | `U0ADNFJRMRS` |

**Slack App ID (HUD):** `A0ADWAEJT8W`

**Slack channels (HUD workspace):**

| Channel | ID | requireMention |
|---------|-----|----------------|
| `#peter-chat` | `C0ADW3R47LN` | ❌ No |
| `#recruiting-admin` | `C08LETZ1C93` | ✅ Yes |

---

## Failover Protocol

**⚠️ Only ONE instance should have the gateway running at a time** — running both causes Slack token conflicts (two bots competing for the same websocket).

### Activate VPS fallback (Mac Mini down)

> **⚠️ Pre-activation checks:**
> - SSH alias `peter` is not configured on Carnie Mac Mini. Use direct: `ssh minh1@100.82.177.30`
> - VPS config may have fewer Slack channels than Mac Mini. SCP config from Mac Mini before activating.
> - VPS uses `anthropic/claude-opus-4-6`, Mac Mini uses `hud/claude-opus-4-6`. Update `openclaw.json` after SCP.

```bash
ssh minh1@100.82.177.30 'cd ~/.openclaw/workspace && git pull'
ssh minh1@100.82.177.30 'openclaw update'  # VPS is at v2026.2.9, very stale — update first
ssh minh1@100.82.177.30 'systemctl --user enable openclaw-gateway.service'
ssh minh1@100.82.177.30 'openclaw gateway start'
ssh minh1@100.82.177.30 'openclaw status'  # Verify — Slack should reconnect
```

If you see "device token mismatch": `ssh peter 'openclaw gateway restart'`

### Deactivate VPS (Mac Mini back)

```bash
ssh minh1@100.82.177.30 'openclaw gateway stop'
ssh minh1@100.82.177.30 'systemctl --user disable openclaw-gateway.service'
```

### Scale up VPS if needed for extended fallback

```bash
gcloud compute instances stop peter-bot --zone=us-west1-a --project=peter-bot-hud
gcloud compute instances set-machine-type peter-bot --zone=us-west1-a --project=peter-bot-hud --machine-type=e2-standard-2
gcloud compute instances start peter-bot --zone=us-west1-a --project=peter-bot-hud
```

**Note:** Should be downsized to e2-micro (free tier) when only used as standby.

### Daily backup cron (runs on GCP even when gateway is stopped)

- System-level `git pull` at 6am UTC keeps workspace synced
- Config + cron jobs should be periodically SCP'd from Mac Mini

---

## Key Differences from Mac Mini

- Simplified: no node connections, no TLS complexity
- Gateway auth has a token configured (for when it was the primary)
- Loopback-only when running as fallback — no remote node access needed
- Workspace is git-synced daily but may lag behind Mac Mini by hours
