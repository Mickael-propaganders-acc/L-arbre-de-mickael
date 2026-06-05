# Browser Automation

*Last verified: 2026-05-20*

Supersedes the older `browser-relay.md` Chrome-extension flow, which is no longer the recommended path. OpenClaw 2026.5.18+ ships a first-party browser tool via the `@openclaw/browser-plugin`.

> **[CUSTOM]** Browser plugin enablement requires a non-default `plugins.allow` + `plugins.entries.browser.enabled` patch in `~/.openclaw/openclaw.json` (browser is bundled but disabled by default). See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

Two profiles:

| Profile | Driver | Transport | Setup | When to use |
|---------|--------|-----------|-------|-------------|
| **`openclaw`** *(default)* | OpenClaw-managed | raw CDP (port 18800) | Zero — `openclaw browser start` launches a dedicated Chrome with its own persistent `userDataDir` | **Default for everything.** Log in once per site → cookies persist forever in `~/.openclaw/browser/openclaw/user-data`. Safe, isolated, agent-only. |
| **`user`** | existing-session attach | Chrome DevTools MCP (port 9222) | Manual one-time `chrome://inspect/#remote-debugging` toggle + consent prompt | Only when you specifically need the live signed-in Chrome session — saved bookmarks, extensions, or cookies you don't want to re-create. Not the default. |

**TL;DR:** Use the `openclaw` profile. The "log in once forever" model handles every site (Amazon, Gmail, IBKR, etc.) without password juggling. The `user` profile is the exception, not the rule.

---

## Configuration

### Enabling the Browser Plugin

Browser is a bundled plugin but **disabled by default**, and `openclaw plugins enable browser` will refuse with `"not in allowlist"` unless the plugin id is also in `plugins.allow`. Both fields are required.

Patch `~/.openclaw/openclaw.json`:

```json5
{
  plugins: {
    allow: [..., "browser"],
    entries: {
      browser: { enabled: true },
    },
  },
}
```

Then `openclaw gateway restart`.

### Node Host Setup

If using a node host (e.g. Minh-Macbook-Pro-Behemoth), repeat the same edit on that host's `openclaw.json` and `launchctl kickstart -k gui/$UID/ai.openclaw.node` to refresh its capability set. The node only re-registers `browser` as a capability after restart — `openclaw gateway call node.list --json` shows `caps: ["browser", "system"]` once it's live.

---

## Operations

### Default Path: `openclaw` Profile

Recommended for ~all browser automation.

```bash
openclaw browser start                                   # local
openclaw browser start --node Minh-Macbook-Pro-Behemoth  # on a paired node
```

Then drive it through the `browser` agent tool:

```python
browser(action="open", url="https://www.amazon.com/...", label="amazon")
browser(action="snapshot", targetId="amazon", refs="aria")
browser(action="act", request={"kind": "click", "ref": "e12"}, targetId="amazon")
```

**Persistent sessions.** The managed Chrome's `userDataDir` (`~/.openclaw/browser/openclaw/user-data` by default) survives restarts. Log into a site once via the visible window; the next agent task sees the same cookies. Closing/reopening the openclaw browser does *not* clear that profile.

**Isolation.** The managed Chrome runs in a separate user data dir from your daily-driver Chrome. It can't see your personal Chrome cookies, extensions, or bookmarks, and vice versa. This is the whole point — a safe lane.

---

### Exception Path: `user` Profile (Chrome MCP attach)

Use only when you specifically need to operate inside the daily-driver Chrome (e.g. an extension or one-off cookie that can't be recreated in the managed profile).

**One-time setup per Chrome instance:**

On the host where Chrome runs (carnie's Mac mini, or behemoth's MacBook Pro — must be local to the OpenClaw node that drives it):

1. Open Chrome.
2. Navigate to `chrome://inspect/#remote-debugging`.
3. Toggle on "Allow remote debugging for this browser instance".
4. Chrome starts listening on `127.0.0.1:9222`.
5. The first OpenClaw attach will trigger a Chrome consent prompt (system notification or in-browser banner). Click Allow. The consent persists for that browser profile.

**Known issue (2026-05-20):**

Even with remote debugging toggled on and consent clicked, the chrome-devtools-mcp attach has been flaky:

- `chrome-devtools-mcp` accepts the TCP connection on `9222` but `/json/version` hangs (empty body).
- `openclaw browser doctor --browser-profile user` may pass ("Chrome MCP target is reachable") while actual `browser` tool calls time out (`Chrome MCP "list_pages" timed out after 300ms`).
- Likely cause: chrome-devtools-mcp@latest waits for some additional handshake or a hidden consent prompt that wasn't surfaced clearly in the UI.

**Workaround:** stick with the `openclaw` profile until this stabilizes. See *Mechanism / Obsolescence signal* below.

### Chrome MCP existing-session attach hangs on /json/version (2026-05-20)

**Status:** active
**Symptom:** `browser` tool calls with `profile=user` time out (~300ms). `openclaw browser doctor --browser-profile user` reports `attach-target: pass`, but `tabs`, `open`, `snapshot` all fail with `Chrome MCP "list_pages" timed out after 300ms` or `node invoke timed out`.
**Error:** `Chrome MCP existing-session attach for profile "user" timed out after 5000ms.` (variants).
**Affects:** openclaw 2026.5.18, Chrome 148.0.7778.168 on macOS 25.5 (Tahoe), both Mac mini host and behemoth node.

**Mechanism:** `chrome://inspect/#remote-debugging` toggled on; Chrome listens on `127.0.0.1:9222` (verified via `lsof -i :9222`). TCP accepts connections but `curl http://127.0.0.1:9222/json/version` hangs with empty response — Chrome's debug endpoint is in a partial state. `chrome-devtools-mcp@latest` (spawned by OpenClaw with `--autoConnect`) appears to wait for a handshake that never completes. The Chrome consent prompt ("Allow OpenClaw to control this browser") was reportedly clicked multiple times but the attach never succeeded.

**Workaround:** use the `openclaw` managed profile instead. Its persistent userDataDir (`~/.openclaw/browser/openclaw/user-data`) means "log in once per site, ever" handles 99% of cases. Reserve `user` profile for one-off cookie/extension scenarios.

**Obsolescence signal:** from the host with Chrome's remote debugging enabled, run `curl -sS --max-time 3 http://127.0.0.1:9222/json/version`. If it returns JSON with `Browser` and `webSocketDebuggerUrl` fields within 1-2s, the endpoint is healthy and the attach should work. If it still hangs, this bug is still active. If a Chrome or chrome-devtools-mcp update shipped since 2026-05-20, check release notes for `--autoConnect` / `DevToolsActivePort` fixes.

---

## Operational Notes

- **Capability discovery:** `openclaw gateway call node.list --json` shows each connected node's `caps`. The browser plugin must be enabled *on that node* (not just the gateway) for `caps` to include `"browser"`. Then `browser(action=..., node=<node-name>)` calls route through Tailscale to the node-local browser.
- **Image inspection of screenshots:** the `image` tool requires `agents.defaults.imageModel.primary` to be set. As of 2026-05-20: `hud/claude-opus-4-7` (free via HUD inference gateway). Without this, screenshots save to disk but agents can't analyze them visually.
- **Default profile selection:** `browser.defaultProfile: "openclaw"` is the default; no need to set explicitly. Use `defaultProfile: "user"` only if you want existing-session attach as the implicit default (not recommended).
- **Skill:** the bundled `browser-automation` skill at `~/.openclaw/plugin-skills/browser-automation/SKILL.md` documents the snapshot → act → re-snapshot loop, stale-ref recovery, and tab hygiene. Load it for multi-step flows.

---

## Hermes Migration Note

If switching to Hermes (or any other agent surface) for browser automation, the recommended flow may differ. Re-evaluate this doc against whatever Hermes ships natively before assuming the OpenClaw-managed `openclaw` profile is still the right default. Tracked under task #693 (OpenClaw → Hermes Agent migration) Phase 5.5 — the architecture/ regression sweep specifically tests every doc's executable instructions on Hermes.
