# Browser Relay (Chrome Extension) — DEPRECATED

*Last verified: 2026-05-20*

**Deprecated 2026-05-20** in favor of the first-party browser plugin. See `architecture/openclaw/browser-automation.md` for the current flow. Kept here for reference until any remaining extension-based flows are migrated.

> **[CUSTOM]** This file documents a custom Chrome extension relay flow. See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

Allows agents to control Chrome tabs on Minh-Macbook-Pro-Behemoth via the extension.

> **Note:** Browser relay requires the OpenClaw node running on the MacBook. The Mac Mini gateway does not have a node service.

## Architecture

```
Chrome Extension (Mac) ←→ Local CDP Relay (port 18792) ←→ Node Host ←→ Gateway
```

## Setup

1. Install extension: `openclaw browser extension install` (on Mac)
2. Load in Chrome: `chrome://extensions` → Developer mode → Load unpacked → `~/.openclaw/browser/chrome-extension`
3. Ensure node host running: `openclaw node status`
4. Attach to tab: Click the OpenClaw Browser Relay toolbar icon → badge shows `ON`

## Agent Usage

```python
browser(action="tabs", profile="chrome", target="node", node="Minh-Macbook-Pro-Behemoth")
browser(action="snapshot", profile="chrome", target="node", node="Minh-Macbook-Pro-Behemoth")
browser(action="navigate", targetUrl="https://example.com", profile="chrome", target="node", node="Minh-Macbook-Pro-Behemoth")
```

Can also extract cookies from attached tabs via DevTools/CDP.

## Troubleshooting

| Badge | Meaning | Fix |
|-------|---------|-----|
| `ON` | Working | ✅ |
| `…` | Connecting | Wait or check node status |
| `!` | Relay unreachable | `openclaw node restart` on Mac |
