# Shared OpenClaw Infrastructure

*Last verified: 2026-04-03*

Overview and navigation for all OpenClaw agents.

---

## Architecture

```
┌─────────────────┐     Tailscale      ┌─────────────────┐
│  MacBook Pro    │ ←───────────────── │  Mac Mini       │
│  (minh-macbook- │   WSS (TLS)        │  (minhs-mac-    │  Carnie's PRIMARY host
│   pro-behemoth) │   Port 18789       │   mini)         │  (since 2026-03-29)
│  - ehoy files   │                    │                 │
│  - openclaw node│                    │  - Gateway      │
│  - Browser      │                    │  - Telegram bot │
└─────────────────┘                    │  - Slack bot    │
                                       └─────────────────┘

┌─────────────────┐                    ┌─────────────────┐
│  GCP e2-micro   │  Carnie FALLBACK   │  Mac Mini       │  Peter's PRIMARY host
│  (carnie-gcp-   │  Gateway stopped   │  (peters-mac-   │  STANDALONE GATEWAY
│   vps)          │  $0/mo free tier   │   mini)         │  (since 2026-03-23)
└─────────────────┘                    └─────────────────┘

┌─────────────────┐
│  GCP e2-micro   │     Peter's cold fallback
│  (peter-bot)    │     Gateway stopped, $0/mo free tier
└─────────────────┘
```

## Agent Roles

- **ehoy/Desktop** = Swarmlord (metacognition, coordination, memory)
- **Carnie** = Carnifex (external retrieval, integrations, always-on messaging) — primary on Mac Mini
- **Peter** = HUD automation bot (hiring, CRM, Slack-only) — standalone gateway on Mac Mini
- **MacBook** = Node host for Carnie (command execution, file access, browser)

## Key Architecture Changes

- **(2026-03-23):** Peter migrated to independent standalone gateway. Eliminates single-point-of-failure.
- **(2026-03-29):** Carnie migrated from GCP VPS to Mac Mini. VPS is cold fallback (free tier).

## Reference Map

| Topic | File |
|-------|------|
| Tailscale IPs, hostnames | `tailscale.md` |
| SSH configs between agents | `ssh.md` |
| GitHub App auth, bot identities | `github.md` |
| HUD inference gateway | `hud-inference.md` |
| Cron delivery, best practices | `openclaw/cron.md` |
| Browser relay (Chrome) | `openclaw/browser-relay.md` |
| Migration history, version fixes | `openclaw/migration-history.md` |
| Plugins (Honcho, Exa, etc.) | `openclaw/plugins.md` |
| Carnie config + troubleshooting | `openclaw/carnie/` |
| Peter config + troubleshooting | `openclaw/peter/` |
