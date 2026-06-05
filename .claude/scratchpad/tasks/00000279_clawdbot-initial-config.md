# Task #00000279: Clawdbot Initial Config

## Context

Clawdbot (Carnifex) was deployed on GCP VPS (#277) but needs troubleshooting to restore always-on status. Additionally, switching from Claude API to Kimi K2.5 to avoid ToS issues with Claude consumer accounts.

**Why K2.5:** Native multimodal (images work), 256k context, OpenAI/Anthropic-compatible API, no ToS issues for bot usage. Users were getting account restrictions with Claude.

**API Options:**
- Direct: platform.moonshot.ai (official, OpenAI-compatible)
- OpenRouter: `moonshotai/kimi-k2.5` (easier model switching later)

**Decision:** OpenRouter — fewer moving parts, model-agnostic routing if we need to swap again.

---

## Subtasks

### 1. [Claude Code] Troubleshoot GCP VPS — restore always-on

**Owner:** Claude Code (SSH into VPS via Tailscale)

**Goal:** Get clawdbot responding to Telegram messages again.

**Checks:**
- [ ] SSH into `clawdbot-vps` via Tailscale
- [ ] Check systemd service status: `systemctl status clawdbot`
- [ ] Check logs: `journalctl -u clawdbot -n 100`
- [ ] Verify process running: `ps aux | grep clawdbot`
- [ ] Test Telegram responsiveness

**If down:** Identify failure mode (OOM? API error? config issue?) → fix → restart service.

**Reference:** Previous setup in `.claude/scratchpad/tasks/00000277_clawdbot-vps-setup.md`

---

### 2. [Clawdbot] Switch to Kimi K2.5 via OpenRouter

**Owner:** Clawdbot (self-modification task)

**Goal:** Replace Claude API with Kimi K2.5 through OpenRouter.

**Steps:**
1. Get OpenRouter API key (Minh provides or clawdbot has access)
2. Update clawdbot config:
   - Base URL: `https://openrouter.ai/api/v1`
   - Model: `moonshotai/kimi-k2.5`
   - API key: OpenRouter key
3. Test basic text completion
4. Test image input (send image to Telegram, verify K2.5 processes it)
5. Verify tool calling still works (if clawdbot uses it)

**Config format (OpenAI-compatible):**
```python
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

response = client.chat.completions.create(
    model="moonshotai/kimi-k2.5",
    messages=[...],
    # For thinking mode: extra_body={"chat_template_kwargs": {"thinking": True}}
    # For instant mode: extra_body={"chat_template_kwargs": {"thinking": False}}
)
```

**Temperature:** 0.6 for instant mode, 1.0 for thinking mode.

---

### 3. [Clawdbot] Security Audit

**Owner:** Clawdbot (self-audit)

**Goal:** Run through official security checklist before going live with new config.

**Checklist:**
- [ ] API keys not hardcoded (use env vars)
- [ ] No secrets in logs
- [ ] Rate limiting configured (prevent abuse)
- [ ] Input sanitization (no prompt injection via Telegram messages)
- [ ] Error messages don't leak internal state
- [ ] Systemd service runs as non-root user
- [ ] File permissions on config are restricted (600 or 640)
- [ ] Tailscale ACLs restrict who can SSH

**Document:** Any findings → `.claude/scratchpad/tasks/00000279_clawdbot-initial-config.md` Progress section

---

## Verification

- [ ] `systemctl is-active clawdbot` returns `active`
- [ ] Send "ping" to @carnifex_ehoy_bot on Telegram → receives response
- [ ] Response mentions Kimi (or doesn't mention Claude) — confirming model switch
- [ ] Send image to bot → receives vision-based response (K2.5 multimodal working)
- [ ] Security audit checklist all green

---

## Progress

### 2026-01-27 15:10 — Phase 1: VPS Troubleshoot Complete ✓

**Session:** 072d9e46-14b7-46ba-afea-dff0d6249697

**Problem:** Clawdbot gateway was not running. No systemd service existed (was TODO from #277). The gateway had stopped after the VPS rebooted.

**Diagnosis:**
- SSH via Tailscale IP failed (permission denied) — key wasn't configured for that auth method
- Used `gcloud compute ssh` instead (works with GCP key)
- Found no clawdbot process running
- Config intact at `~/.clawdbot/clawdbot.json`
- No systemd service had been created

**Solution:**
1. Started gateway manually to verify it works:
   ```bash
   cd /usr/lib/node_modules/clawdbot
   nohup node --max-old-space-size=512 dist/entry.js gateway --port 18789 &
   ```
2. Created systemd service at `/etc/systemd/system/clawdbot.service`:
   ```ini
   [Unit]
   Description=Clawdbot Gateway
   After=network.target tailscaled.service
   Wants=tailscaled.service

   [Service]
   Type=simple
   User=minh1228_gmail_com
   WorkingDirectory=/usr/lib/node_modules/clawdbot
   ExecStart=/usr/bin/node --max-old-space-size=512 /usr/lib/node_modules/clawdbot/dist/entry.js gateway --port 18789
   Restart=always
   RestartSec=10
   Environment=HOME=/home/minh1228_gmail_com

   [Install]
   WantedBy=multi-user.target
   ```
3. Enabled and started service: `systemctl enable clawdbot && systemctl start clawdbot`

**Verification:**
- [x] `systemctl status clawdbot` — active (running), PID 34086
- [x] Gateway logs show: listening on ws://127.0.0.1:18789, Telegram provider started
- [x] Tailscale serve enabled: https://clawdbot.tailcc8211.ts.net/
- [ ] **Telegram test pending** — Minh needs to send "ping" to @carnifex_ehoy_bot

**Resource usage (stable):**
- Memory: ~320MB (33% of 958MB RAM)
- Swap: 64MB used of 2GB
- Disk: 7.3GB used of 29GB

**Next steps (Phases 2-3 for Clawdbot):**
- [ ] Switch to Kimi K2.5 via OpenRouter (Phase 2)
- [ ] Security audit (Phase 3)

*Claude Opus 4.5 via Code — 2026-01-27 15:40 SGT*

