# Environment Snapshot — 2026-03-29 (Pre-Carnie Mac Mini Migration)

*Last verified: 2026-03-29*

Full-fleet snapshot taken just before the Carnie gateway migrated from the GCP VPS to Minh's Mac Mini. Captures per-host OS/packages/OpenClaw/cron/SSH state for reproducibility and rollback.

**Trigger:** Task #557 (Carnie Mac Mini migration)
**Taken by:** Carnie (automated via SSH probes)
**Machines probed:** Carnie VPS ✅, Minh's Mac Mini ✅, Peter's Mac Mini ✅, MacBook ❌ (offline/sleeping)

## Carnie GCP VPS (`carnie-the-carnifex`) — PRIMARY GATEWAY

### System
| Property | Value |
|----------|-------|
| OS | Ubuntu 24.04.4 LTS (x86_64) |
| Kernel | 6.14.0-1021-gcp |
| GCP instance | `carnie-the-carnifex` (e2-standard-2, us-central1-a) |
| Tailscale hostname | `carnie-gcp-vps.tailcc8211.ts.net` |
| Tailscale IP | `100.108.250.64` |
| RAM | 7.8 GB |
| Disk | 29 GB total, 6.2 GB free |
| User | `minh1228_gmail_com` |

### Packages
| Package | Version |
|---------|---------|
| Node.js | v22.22.0 |
| npm | 11.12.1 |
| OpenClaw | 2026.3.28 (f9b1079) |
| Claude Code | 2.1.87 |
| mcporter | 0.8.1 |
| qmd | 1.0.6 |
| gh CLI | 2.89.0 |
| 1Password CLI | 2.33.1 |
| Tailscale | 1.96.4 |
| Git | 2.43.0 |
| Python | 3.12.3 |

### OpenClaw Config
| Property | Value |
|----------|-------|
| Gateway bind | `tailnet` (Tailscale IP) |
| Gateway auth | `token` |
| Gateway TLS | enabled (self-signed) |
| Gateway port | 18789 |
| Service manager | systemd (`openclaw.service`) |
| Channels | Slack (socket mode) + Telegram |
| Primary model | `hud/claude-opus-4-6` |
| Fallbacks | `hud-openai/kimi-k2` → `anthropic/claude-opus-4-6` → `moonshot/kimi-k2.5` |
| Auto-update | enabled (blocked — npm globals owned by root) |
| Thinking default | high |
| Max concurrent | 4 agents, 8 subagents |
| Bootstrap max chars | 500,000 |
| Slack history limit | 500 |

### Plugins & Extensions
| Plugin | Version | Status |
|--------|---------|--------|
| openclaw-honcho | 1.2.1 | ✅ Enabled (memory slot) |
| exa | bundled | ✅ Enabled (web search) |
| openclaw-supermemory | — | ❌ Disabled |
| memory-core | — | ❌ Disabled |
| memory-lancedb | — | ❌ Disabled |
| telegram | bundled | ✅ Enabled |
| slack | bundled | ✅ Enabled |

### Workspace (carnie-the-carnifex)
- **Git remote:** `https://github.com/menhguin/carnie-the-carnifex.git`
- **Skills:** 29 active
- **Submodules:** ehoy, ehoy-data, peter-bot
- **Symlinks:** TOOLS.md → ehoy/.claude/claude.md, SOUL.md → ehoy/SOUL.md, USER.md → ehoy/USER.md

### Active Skills (29)
```
agent-path-navigation-reviewer  agent-task-workflow  apple-notes
beep-boop-call-your-human  daily-review  expected-value-calculation
frontend-design-3  gifgrep  github  gog  ibkr
obsidian  oura-analytics  peekaboo  ralph-mode
remindme-custom  resend-custom  roadrunner  send-to-archive
sixtyfour-skill  skill-creator-anthropic  slack-custom
spam-nuke  spotify-player  stock-market-pro  summarize
todo-task-manager  us-stock-analysis  web-search-exa
```

### Archived Skills (in archive/skills/)
```
attio-custom  ashby-custom  brave-search  clawddocs
self-improving-agent  sixtyfour-custom  youtube-watcher
```

### Env Vars (24 keys — values in 1Password)
```
ANTHROPIC_API_KEY  ATTIO_API_KEY  BRAVE_API_KEY  EXA_API_KEY
GATEWAY_AUTH_TOKEN  GEMINI_API_KEY  GOG_ACCOUNT  GOG_KEYRING_PASSWORD
HONCHO_API_KEY  HUD_API_KEY  MOONSHOT_API_KEY  OPENAI_API_KEY
OPENAI_BASE_URL  OURA_API_TOKEN  OURA_CLIENT_ID  OURA_CLIENT_SECRET
OURA_REFRESH_TOKEN  RESEND_API_KEY  SIXTYFOUR_API_KEY
SLACK_APP_TOKEN  SLACK_BOT_TOKEN  SLACK_USER_TOKEN
SUPERMEMORY_OPENCLAW_API_KEY  TELEGRAM_BOT_TOKEN
```

### Slack Channels (11)
```
C08HLS8N831  C08HLS8QML7  C0ABMV03NJF  C0ACD2BU01X
C0ADLG386VA  C0AFU06K44F  C0AJH5MFY5B  C0AJZE4JYTB
C0AKXB2LUTH  C0AL4CFQWH0  C0ANRK245EV
(all: allow=true, requireMention=false)
```

### Cron Jobs (19)
| Name | Schedule | Status |
|------|----------|--------|
| daily-review | `0 0 * * *` America/Los_Angeles | ✅ ok |
| weekly-update-openclaw-clawhub | `0 10 * * 0` America/Los_Angeles | ✅ ok |
| Monthly: Finance review | `0 18 1 * *` America/Los_Angeles | idle |
| reminder-auto-update-cron-569 | at 2026-04-05 18:00Z | idle (one-shot) |
| Reminder: File Singapore taxes | at 2026-03-30 16:00Z | idle (one-shot) |
| Reminder: Upgrade supermemory | at 2026-04-01 17:00Z | idle (one-shot) |
| Reminder: HUD reimbursement | at 2026-04-02 17:00Z | idle (one-shot) |
| Reminder: Asuka gift delivery | at 2026-04-10 18:00Z | idle (one-shot) |
| tz-switch-rio-brt | at 2026-04-20 11:15Z | idle (one-shot) |
| Reminder: Upgrade supermemory (May) | at 2026-05-01 02:00Z | idle (one-shot) |
| tz-switch-sfo-pdt-may1 | at 2026-05-01 19:18Z | idle (one-shot) |
| tz-switch-singapore-may3 | at 2026-05-02 22:45Z | idle (one-shot) |
| tz-change-seoul-jul | at 2026-07-04 11:40Z | idle (one-shot) |
| tz-change-sf-jul | at 2026-07-12 14:20Z | idle (one-shot) |
| Reminder: Dr. Ho ADHD (Aug 12) | at 2026-08-12 01:00Z | idle (one-shot) |
| tz-change-singapore-aug | at 2026-08-15 06:20Z | idle (one-shot) |
| Reminder: Dr. Ho ADHD (Aug 18) | at 2026-08-18 01:00Z | idle (one-shot) |
| Reminder: Dr. Ho ADHD (Aug 19) | at 2026-08-19 01:00Z | idle (one-shot) |
| task-302-dbs-credit-card | `0 4 10 2 *` UTC (yearly) | ok |

### SSH Config
```
Host peter peter-bot peter-gcp → 100.82.177.30 (minh1)
Host peter-mac peters-mac-mini → 100.108.83.55 (peterbot)
Host minh-macbook minh-macbook-pro-behemoth → 100.87.135.53 (minh)
```

### GitHub Bot Auth
`~/.config/github-app/`: README.md, get-token.sh, ghbot, git-as-bot, hud-ai-agents.pem

### Node Connections
- MacBook (`Minh-Macbook-Pro-Behemoth`) — connected via WSS to 100.108.250.64:18789
- Peter Mac Mini — disconnected (migrated to standalone gateway 2026-03-23)

---

## Minh's Mac Mini (`minhs-mac-mini`) — MIGRATION TARGET

### System
| Property | Value |
|----------|-------|
| OS | macOS 15.6 (arm64) |
| Chip | Apple M4 |
| Tailscale hostname | `minhs-mac-mini` |
| Tailscale IP | `100.67.86.52` |
| RAM | 24 GB |
| Disk | 460 GB total, 375 GB free |
| User | `minh` |

### Packages
| Package | Version |
|---------|---------|
| Homebrew | 5.1.1 |
| Node.js | v25.6.1 |
| npm | 11.9.0 |
| 1Password CLI | installed (via brew) |
| gogcli | installed (via brew) |

### Brew Packages (full)
```
ada-url brotli c-ares ca-certificates fmt gogcli hdrhistogram_c
icu4c@78 libnghttp2 libnghttp3 libngtcp2 libuv llhttp lz4 node
openssl@3 readline simdjson sqlite uvwasi xz zstd 1password-cli
```

### npm Globals
```
npm@11.9.0  (only)
```

### NOT Installed Yet
- OpenClaw
- gh CLI
- Git (only Apple built-in 2.39.5)
- Claude Code
- mcporter
- Any OpenClaw plugins/extensions

### System Settings (verified 2026-03-29)
| Setting | Value |
|---------|-------|
| FileVault | OFF ✅ |
| Sleep | 0 (never) |
| Auto-restart after power failure | ON ✅ |
| Wake on network | ON (womp=1) |
| TCP keepalive | ON |
| Disk sleep | 10 (should be 0) |
| Display sleep | 10 (should be 0) |
| Remote Login (SSH) | ON ✅ |
| Auto-login | configured (minh) |

---

## Peter's Mac Mini (`peters-mac-mini`) — REFERENCE

### System
| Property | Value |
|----------|-------|
| OS | macOS 15.5 |
| Tailscale hostname | `peters-mac-mini` |
| Tailscale IP | `100.108.83.55` |
| User | `peterbot` |

### Packages
| Package | Version |
|---------|---------|
| Node.js | v25.6.1 |
| npm | 11.9.0 |
| OpenClaw | 2026.3.28 |
| Homebrew | (installed) |

### Brew Packages
```
ada-url brotli bun c-ares ca-certificates fmt gettext gh git
gogcli hdrhistogram_c icu4c@78 libiconv libnghttp2 libnghttp3
libngtcp2 libunistring libuv llhttp lz4 node openssl@3 pcre2
readline simdjson sqlite summarize tailscale uvwasi xz zstd
```

### OpenClaw Config
- Gateway: standalone, loopback bind, token auth
- LaunchAgent: `ai.openclaw.gateway.plist` (active), `ai.openclaw.node.plist.disabled`
- Channel: Slack only (HUD workspace)

---

## MacBook Pro (`minh-macbook-pro-behemoth`) — NODE HOST

### System (from prior snapshots)
| Property | Value |
|----------|-------|
| Tailscale hostname | `minh-macbook-pro-behemoth` |
| Tailscale IP | `100.87.135.53` |
| User | `minh` |
| Status at snapshot time | ❌ Offline (lid closed / sleeping) |

### Role
- OpenClaw node connecting to Carnie's gateway via WSS
- Browser relay host (Chrome extension)
- exec/shell execution target for Carnie
- Primary development machine (Claude Code, Claude Desktop)

### Node Config (`~/.openclaw/node.json`)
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
*Note: gateway.host must be updated to `100.67.86.52` (Mac Mini) after migration.*

---

## Tailscale Network Summary

| Host | Tailscale IP | Hostname | Role |
|------|-------------|----------|------|
| Carnie VPS | `100.108.250.64` | `carnie-gcp-vps` | Gateway (current) → cold fallback |
| Minh's Mac Mini | `100.67.86.52` | `minhs-mac-mini` | Gateway (target) |
| Peter's Mac Mini | `100.108.83.55` | `peters-mac-mini` | Standalone gateway |
| MacBook Pro | `100.87.135.53` | `minh-macbook-pro-behemoth` | Node host |
| Peter VPS | `100.82.177.30` | `peter-bot` | Cold fallback |
