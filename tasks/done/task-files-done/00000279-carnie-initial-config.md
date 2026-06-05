# Task #00000279: Carnie Initial Config

> **Note for future agents:** This task was originally titled "Clawdbot Initial Config" (2026-01-27). The agent was later renamed to "Carnie the Carnifex" and the package from "clawdbot" to "openclaw". See `reference/carnie.md` for current details.

## Context

Carnie (then called "Clawdbot") was deployed on GCP VPS (#277) but needs troubleshooting to restore always-on status. Additionally, switching from Claude API to Kimi K2.5 to avoid ToS issues with Claude consumer accounts.

**Why K2.5:** Native multimodal (images work), 256k context, OpenAI/Anthropic-compatible API, no ToS issues for bot usage. Users were getting account restrictions with Claude.

**API Options:**
- Direct: platform.moonshot.ai (official, OpenAI-compatible)
- OpenRouter: `moonshotai/kimi-k2.5` (easier model switching later)

**Decision:** Moonshot direct — set up in config, working well.

---

## Subtasks

### 1. [Claude Code] Troubleshoot GCP VPS — restore always-on

**Owner:** Claude Code (SSH into VPS via Tailscale)

**Goal:** Get Carnie responding to Telegram messages again.

**Checks:**
- [x] SSH into `carnie-the-carnifex` via Tailscale
- [x] Check systemd service status: `systemctl status openclaw`
- [x] Check logs: `journalctl -u openclaw -n 100`
- [x] Verify process running: `ps aux | grep openclaw`
- [x] Test Telegram responsiveness

**If down:** Identify failure mode (OOM? API error? config issue?) → fix → restart service.

**Reference:** Previous setup in `.claude/scratchpad/tasks/00000277_carnie-vps-setup.md`

---

### 2. [Carnie] Switch to Kimi K2.5 via Moonshot

**Owner:** Carnie (self-modification task)

**Goal:** Replace Claude API with Kimi K2.5 through Moonshot.

**Steps:**
1. Get Moonshot API key
2. Update openclaw config:
   - Base URL: `https://api.moonshot.ai/v1`
   - Model: `kimi-k2.5`
   - API key: Moonshot key
3. Test basic text completion
4. Test image input (send image to Telegram, verify K2.5 processes it)
5. Verify tool calling still works

**Config format (OpenAI-compatible):**
```json
{
  "models": {
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.ai/v1",
        "apiKey": "sk-...",
        "api": "openai-completions",
        "models": [{"id": "kimi-k2.5", ...}]
      }
    }
  }
}
```

---

### 3. [Carnie] Security Audit

**Owner:** Carnie (self-audit)

**Goal:** Run through official security checklist before going live with new config.

**Checklist:**
- [x] API keys not hardcoded (use env vars)
- [x] No secrets in logs
- [x] Rate limiting configured (prevent abuse)
- [x] Input sanitization (no prompt injection via Telegram messages)
- [x] Error messages don't leak internal state
- [x] Systemd service runs as non-root user
- [x] File permissions on config are restricted (600 or 640)
- [x] Tailscale ACLs restrict who can SSH

**Document:** Any findings → task file

---

## Verification

- [x] `systemctl is-active openclaw` returns `active`
- [x] Send "ping" to @carnifex_ehoy_bot on Telegram → receives response
- [x] Response uses Kimi (not Claude) — confirming model switch
- [x] Send image to bot → receives vision-based response (K2.5 multimodal working)
- [x] Security audit checklist all green

---

## Progress

### 2026-01-27 15:10 — Phase 1: VPS Troubleshoot Complete ✓

**Session:** 072d9e46-14b7-46ba-afea-dff0d6249697

**Problem:** Carnie gateway was not running. No systemd service existed (was TODO from #277). The gateway had stopped after the VPS rebooted.

**Diagnosis:**
- SSH via Tailscale IP failed (permission denied) — key wasn't configured for that auth method
- Used `gcloud compute ssh` instead (works with GCP key)
- Found no clawdbot process running
- Config intact at `~/.clawdbot/clawdbot.json`
- No systemd service had been created

**Solution:**
1. Started gateway manually to verify it works:
   ```bash
   cd /usr/lib/node_modules/openclaw
   nohup node --max-old-space-size=512 dist/entry.js gateway --port 18789 &
   ```
2. Created systemd service at `/etc/systemd/system/openclaw.service`:
   ```ini
   [Unit]
   Description=OpenClaw Gateway (Carnie)
   After=network.target tailscaled.service
   Wants=tailscaled.service

   [Service]
   Type=simple
   User=minh1228_gmail_com
   WorkingDirectory=/usr/lib/node_modules/openclaw
   ExecStart=/usr/bin/node --max-old-space-size=512 /usr/lib/node_modules/openclaw/openclaw.mjs gateway
   Restart=always
   RestartSec=10
   Environment=HOME=/home/minh1228_gmail_com

   [Install]
   WantedBy=multi-user.target
   ```
3. Enabled and started service: `systemctl enable openclaw && systemctl start openclaw`

**Verification:**
- [x] `systemctl status openclaw` — active (running), PID 34086
- [x] Gateway logs show: listening on ws://127.0.0.1:18789, Telegram provider started
- [x] Tailscale serve enabled: https://carnie-the-carnifex.tailcc8211.ts.net/
- [x] **Telegram test passed** — Minh sent "ping" to @carnifex_ehoy_bot, received response

**Resource usage (stable):**
- Memory: ~320MB (33% of 958MB RAM)
- Swap: 64MB used of 2GB
- Disk: 7.3GB used of 29GB

**Next steps (Phases 2-3):**
- [x] Switch to Kimi K2.5 via Moonshot (Phase 2)
- [x] Security audit (Phase 3)

*Claude Opus 4.5 via Code — 2026-01-27 15:40 SGT*

---

### 2026-02-01 — Package Rename Complete ✓

**Migration:** `clawdbot` → `openclaw` package

**Changes:**
- Uninstalled old `clawdbot` npm package
- Running on `openclaw@2026.1.29`
- Config auto-migrated from `~/.clawdbot/` to `~/.openclaw/`
- systemd service updated to `openclaw.service`

See task #00000285 for full migration details.

---

## Status: ✅ COMPLETE

*Updated for rename: 2026-02-01*
