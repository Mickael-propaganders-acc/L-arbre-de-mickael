# OpenClaw Migration History

*Last verified: 2026-04-14*

Package evolution (clawdbot → moltbot → openclaw), major version-upgrade fixes, and host migrations. Reference for post-mortems and "why did we change X" lookups.

| Era | CLI | npm | Config | Docs |
|-----|-----|-----|--------|------|
| v1 | `clawdbot` | `clawdbot` | `~/.clawdbot/` | docs.clawd.bot |
| v2 | `moltbot` | `moltbot` | `~/.moltbot/` | docs.molt.bot |
| v3 | `openclaw` | `openclaw` | `~/.openclaw/` | docs.openclaw.ai |

**Migration status:** ✅ Complete (2026-01-30). Config auto-migrated. Old `clawdbot` package may still be installed.

---

## Daily Review Cron Issues (v4.7→v4.8, 2026-02-13 to 2026-02-16)

1. **Context overflow (v4.7):** Raw Slack JSON blew 200K limit → Fixed by spawning sub-agents per thread
2. **Announce queue infinite retry:** Failed delivery to wrong-case channel ID → retried forever → gateway restart + never using `announce` for recurring crons
3. **EACCES cascade:** npm permissions bug caused 34-hour outage → destroyed cron registry

## TLS Migration (2026-02-20, openclaw 2026.2.19-2)

OpenClaw `2026.2.19-2` blocks plaintext `ws://` to non-loopback. All node connections must use `wss://`.

Changes: VPS gateway TLS enabled → re-approved device pairing → Mac node.json `tls: true` → Mac LaunchAgent reinstalled with `NODE_TLS_REJECT_UNAUTHORIZED=0`.

## Gateway Bind Fix (2026-02-25, v2026.2.22-2 → 2026.2.24)

Carnie crashed when `gateway.bind` was set to `"0.0.0.0"` (not a valid schema value). Fixed by upgrading to v2026.2.24 which restored `"tailnet"` bind support.

Key lesson: `gateway.bind` values are schema-validated and version-dependent — always use `openclaw config set`.

## v2026.3.13 Upgrade — Node Won't Connect

**Symptoms:** Node service running but Carnie sees 0 connection attempts. `node.json` keeps reverting to `tls: false`. TLS error: `self-signed certificate`.

| Issue | Fix |
|-------|-----|
| `openclaw.json` has `ws://` URL | Change `gateway.remote.url` to `wss://` |
| `node.json` has `tls: false` | Delete `~/.openclaw/node.json` — recreates with `--tls` |
| Plist missing `NODE_TLS_REJECT_UNAUTHORIZED=0` | Add to plist EnvironmentVariables |

## ClawHub Skills Update Fix (2026-03-22)

Weekly cron step 4 said `clawhub sync` — command doesn't exist. Fixed to `npx clawhub update --all` (no login required for pulling updates). Removed dead skills (`remind-me`, `bird`) from lockfile that were causing update errors.

## Peter Mac Mini Node LaunchAgent + PATH Fix (2026-03-22)

- Node LaunchAgent (`ai.openclaw.node`) was missing — installed via `openclaw node install`. Now running alongside gateway LaunchAgent.
- Both Mac machines had Homebrew not in default SSH PATH. Fixed by creating `~/.zshenv` with `eval "$(/opt/homebrew/bin/brew shellenv)"`.

## Peter Mac Mini: Node → Standalone Gateway Migration (2026-03-23)

Peter was running as `openclaw-node` connecting to Carnie's VPS gateway over TLS. After auto-update to v2026.3.22, TLS validation tightened — node could no longer connect due to Carnie's self-signed cert.

**Fix:** Converted Peter to a standalone gateway. Old node plist disabled, gateway installed via `openclaw gateway install`. Peter now runs independently.

## v2026.3.28 Node Pairing (approvedScopes Breaking Change)

**Symptom:** Node starts but gateway rejects with `pairing-required, reason: not-paired`. Device IS in `paired.json`.

**Root cause:** v2026.3.28 requires `approvedScopes` in paired.json. Old entries don't have it.

**Fix:** Remove stale device via REPL → restart node → approve fresh request → update `device-auth.json`.

See per-agent troubleshooting for the exact REPL commands.

## MCPorter (MCP Client)

**Installed:** v0.7.3 (global via npm)

(Not yet installed on Mac Mini primary host — pending installation)

```bash
mcporter list                     # list configured servers
mcporter list <server> --schema   # inspect server tools
mcporter call <server.tool> key=value  # call a tool
```

Exa MCP configured (see plugins.md). MCPorter installed on Mac Mini (`/opt/homebrew/bin/mcporter`, verified 2026-04-14).

---

## Deep Research Convention

*Note: This is a convention/workflow entry, not a migration.*

**Output location:** `ehoy-data/processed/deep-research/<topic>/YYYY-MM-DD-<description>.md`

*Moved from workspace `deep-research/` → `ehoy-data/processed/deep-research/` on 2026-03-29.*
