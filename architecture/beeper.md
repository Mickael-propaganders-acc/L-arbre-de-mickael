# Beeper Desktop API

*Last verified: 2026-05-30*

Beeper Desktop OAuth-protected local API for cross-platform messaging (Matrix, LinkedIn, Telegram, Twitter/X, WhatsApp, Discord, Signal, Instagram, Slack, Bluesky — all bridged networks Beeper supports).

**Status:** Working as of 2026-05-30 (Beeper Desktop 4.2.876, smoke-tested with read-only key 2026-05-30)
**Access:** Via MacBook node → `http://127.0.0.1:23373` (loopback only; Beeper Desktop must be running). SSH-into-behemoth-then-localhost is the only headless path.
**Auth options:**
1. Long-lived bearer API key (stored in 1Password: `op://Personal - Safe/Beeper API key/credential`, ID `62x6m2qlckobhpnt66n675e4de`) — preferred for headless agent use. **Scope: READ-ONLY** as of 2026-05-30.
2. OAuth PKCE flow (24h tokens, see below) — used historically; not the default since the long-lived key landed.
**API version:** v1 (OpenAPI spec at `/v1/spec`), MCP server at `/v0/mcp` (built-in, OAuth-protected, bypassed when bearer token is presented).
**Accounts connected:** Beeper (Matrix), Discord, plus other bridges per Beeper Settings → Networks.
**Requirements:** MacBook node connected (Tailscale + node running), Beeper Desktop running with API enabled (Settings → Advanced → Desktop API enabled), gateway `bind=lan`.

**Remote Access toggle:** Settings → Advanced → "Remote Access". Default OFF binds API to loopback only; ON binds to `0.0.0.0` (all interfaces — LAN, Tailscale, and potentially the public internet depending on router/firewall posture).

*Current setting:* OFF (2026-05-30). SSH-into-behemoth-then-loopback covers all current use cases.

*Roadmap (KIV):* enable Remote Access when async agent traffic grows enough that the SSH hop becomes the bottleneck. The async use case is: multiple cron-driven jobs all hitting Beeper API simultaneously from Carnie / Peter / VPS without serialising through behemoth's ssh forwarder. Prerequisites before flipping ON:
1. Bind to Tailscale interface only (not `0.0.0.0`) — confirm Beeper Desktop supports specifying a bind address, not just on/off. If only on/off, use macOS pf firewall to drop non-Tailscale CGNAT traffic to port 23373.
2. Re-verify the API key scope is still READ-ONLY at the moment of the flip — Remote Access + write-scoped key = huge blast radius.
3. Document the flip event in this file and `data-retention-policies.md` (because failure-mode posture changes).

> See also: `roadrunner` skill for CLI-based Beeper access; `architecture/data-retention-policies.md` for the local-history retention setting (now 120 days).

---

## Endpoints

> **Routing note:** From Mac Mini (Carnie), all Beeper API calls require routing through the MacBook node since the Beeper Desktop API runs on localhost:23373 on the MacBook only.

- `GET /v1/accounts` — list connected accounts
- `GET /v1/chats?limit=N` — list recent chats
- `GET /v1/chats/search?query=X` — search chats by name
- `GET /v1/chats/{chatID}/messages` — list messages in chat
- `POST /v1/chats/{chatID}/messages` — send message (`{"text":"..."}`)
- `GET /v1/messages/search?query=X` — search messages across all chats
- `GET /v1/search?query=X` — unified search (chats + messages)

---

## Local data retention

*Default:* 30 days of local message cache. Older messages still exist in the Beeper cloud (Matrix homeserver `beeper.com`) and stream in on demand when you scroll back, but local search / offline access is capped at the retention window.

*Current (set 2026-05-30):* **120 days** (the UI slider maximum). Adjust in Settings → Advanced → Local data retention.

*Storage:* `~/Library/Application Support/BeeperTexts/` on behemoth, ~441 MB at time of audit. Backed primarily by the SQLite `index.db` and the LevelDB at `Local Storage/leveldb/`. Settings values are inside the LevelDB blob — not human-readable without opening the Beeper app.

*Notification settings (set 2026-05-30):* Group chat notifications disabled — Beeper is configured as a *DM-focused* inbox. GC pings come from the original-network app (Discord, Slack, etc.) so you don't get double-pinged. This is the canonical Beeper-as-DM-hub pattern; pair with phone-side Do-Not-Disturb on Beeper if needed.

## Token Refresh

Token is ephemeral (24h). Re-auth each session. Run via node exec on minh-macbook:

```bash
CODE_VERIFIER=$(openssl rand -base64 32 | tr -d '=+/' | cut -c1-43)
CODE_CHALLENGE=$(echo -n $CODE_VERIFIER | openssl dgst -sha256 -binary | openssl base64 -A | tr '+/' '-_' | tr -d '=')
AUTH_CODE=$(curl -s -X POST 'http://localhost:23373/oauth/authorize/callback' \
  -H 'Content-Type: application/json' \
  -d '{"mode":"oauth2","clientInfo":{"name":"Carnie (OpenClaw)","clientID":"GxUQUZ_byIWjfC0-iepx1"},"scopes":["read","write"],"codeChallenge":"'$CODE_CHALLENGE'","codeChallengeMethod":"S256"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin).get('code',''))")
TOKEN=$(curl -s -X POST 'http://localhost:23373/oauth/token' \
  -H 'Content-Type: application/json' \
  -d '{"grant_type":"authorization_code","code":"'$AUTH_CODE'","redirect_uri":"urn:ietf:wg:oauth:2.0:oob","client_id":"GxUQUZ_byIWjfC0-iepx1","code_verifier":"'$CODE_VERIFIER'"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin).get('access_token',''))")
```

**Note:** Don't store tokens in files. The connection approval persists in Beeper settings.
