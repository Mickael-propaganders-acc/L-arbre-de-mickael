# Beeper Desktop API

*Last verified: 2026-04-03*

**Status:** Working as of 2026-02-25
**Access:** Via MacBook node → `http://localhost:23373` (Beeper Desktop must be running)
**Auth:** OAuth PKCE flow, client_id `GxUQUZ_byIWjfC0-iepx1`, client_name "Carnie (OpenClaw)"
**Token lifetime:** 24 hours — re-auth each session (auto-approved, no user interaction needed)
**API version:** v1 (OpenAPI spec at `/v1/spec`)
**Accounts connected:** Beeper (Matrix), LinkedIn, Telegram, Twitter/X, WhatsApp
**Requirements:** MacBook node connected (Tailscale + node running), Beeper Desktop running with API enabled, gateway `bind=lan`

> See also: `roadrunner` skill for CLI-based Beeper access.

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
