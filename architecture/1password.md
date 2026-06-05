# 1Password Reference for ehoy

*Last verified: 2026-04-05*

*Central reference for 1Password usage across all ehoy agents. Covers vault structure, service accounts, secret injection, and operational procedures.*

> **[CUSTOM]** This file documents custom credential patterns (.env.op injection, SA bootstrap). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

---

## Quick Start

**Agent startup (headless, Mac Minis):**
Secrets are injected at gateway startup via `op run` with service account tokens. No manual auth needed.

```bash
# How agents start (automated via launchd):
OP_SERVICE_ACCOUNT_TOKEN="ops_..." op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart
```

**Interactive (MacBook, Claude Code/Desktop):**
```bash
op vault list                    # Prompts for fingerprint in 1Password app
op item get "Item Name" --reveal # Read a specific secret
op read "op://Vault/Item/field"  # Read by reference
```

---

## Vault Structure

```
Global (10 items)             SA: ✅ both agents (READ-ONLY)
├── HUD API Key               Primary inference gateway
├── Anthropic API Key          Claude API (fallback provider)
├── Google Gemini API Key      Gemini API (image gen, etc)
├── Honcho API Key             Cross-session memory
├── Brave API                  Web search
├── Exa API                    Semantic search / deep research (personal acct)
├── Moonshot API Key           Kimi model fallback
├── OpenRouter API             Multi-model gateway
├── Supermemory API Key        Knowledge base connectors
└── hud-ai-agents.pem          GitHub App PEM (repo-scoped)

Work - Safe (12 items)        SA: ✅ both agents (READ-ONLY)
├── Attio API                  CRM (HUD)
├── Resend API Key             Email (HUD)
├── SixtyFour API              People intel (HUD)
├── Ashby API Key              Recruiting ATS (HUD)
├── Fireflies API Key          Meeting transcription
├── Claude Code OAuth Token    CLI auth
├── Exa Websets API Key        HUD-specific Exa
├── GitHub App - hud-ai-agents App metadata (ID, Client ID, permissions)
├── Google OAuth - minh@hud.so Peter's work Google access
├── Gauge API Key              Gauge AI SEO platform
└── Slack MCP XOXC + XOXD     HUD workspace MCP tokens

Work - Sensitive (3 items)    SA: ❌ approval only
├── Anthropic API Key          Company-provided. DO NOT leak.
├── OpenAI API Key             Company-provided. DO NOT leak.
└── Gemini API Key             Company-provided. DO NOT leak.
    Note: Not used day-to-day (HUD gateway handles inference)

Personal - Safe (8 items)     SA: ✅ carnie only (READ-ONLY)
├── Google OAuth Token         Personal Gmail Drive access
├── Google OAuth Client Secret Personal Gmail OAuth app
├── GOG Keyring                Google OAuth keyring password
├── Home Assistant Long-Lived Token  HA API bearer token (Mac Mini, expires 2036-04-03)
├── Oura OAuth Application     Client ID + Secret for Oura API
├── Telegram App Credentials   API ID, Hash, etc.
├── Telegram Credentials JSON  Same data as above (consider consolidating)
└── Crypto.com APP API Key (Agent Copy)  Trading API (copy from Personal-Sensitive for agent access)

Personal - Sensitive (6 items) SA: ❌ approval only
├── Crypto.com APP API Key     Trading API — financial access
├── Plaid Credentials          Financial data API (placeholder)
├── Nguyen Nhat Minh           Full identity record
├── Singapore Passport         Passport details
├── Emergency Contacts         Parents' phone numbers
└── MacBook Pro SSH Key         RSA (google_compute_engine) for MBP Behemoth

Carnie (10 items)             SA: ✅ carnie only (READ-ONLY)
├── Carnie Slack Bot Token     xoxb (ehoy workspace)
├── Carnie Slack App Token     xapp (Socket Mode)
├── Carnie Slack User Token    xoxp (ehoy workspace)
├── Carnie Telegram Bot Token  Bot HTTP API token
├── Gateway Auth Token         OpenClaw gateway auth (loopback)
├── Carnie VPS Key             SSH key for GCP VPS fallback [STALE: API_CREDENTIAL with hash, not actual key]
├── Carnie Mac Mini SSH Key    ed25519 key for Carnie Mac Mini
├── Carnie VPS SSH Key (ed25519)   ed25519 key for VPS
├── Carnie VPS SSH Key (GCE RSA)   GCE-generated RSA key for VPS
└── SA Token: carnie-agent     The service account token itself

Peter (5 items)               SA: ✅ peter only (READ-ONLY)
├── Peter Slack Bot Token      xoxb (HUD workspace)
├── Peter Slack App Token      xapp (Socket Mode)
├── Peter Gateway Auth Token   OpenClaw gateway auth (loopback)
├── Peter Mac Mini SSH Key     ed25519 key for Peter Mac Mini
└── SA Token: peter-agent      The service account token itself

Employee (0 items)            Built-in vault, can't delete. Empty.
```

---

## Service Accounts

Two service accounts provide headless agent access. Vault access is *immutable after creation*.

| SA Name | Vaults | Environments | Machine |
|---------|--------|-------------|---------|
| `carnie-agent` | Global, Work - Safe, Personal - Safe, Carnie | carnie-production | Carnie Mac Mini |
| `peter-agent` | Global, Work - Safe, Peter | peter-production | Peter Mac Mini |

**All SA vault access is READ-ONLY.** Agents can read/inject secrets but cannot create, edit, or delete items. This is intentional — credential setup is rare and should have human approval. If write access becomes needed at scale, revisit.

**To add/edit items:** Use the 1Password desktop app or `op` CLI on a machine signed into the personal account (e.g., MacBook Pro). Agents should provide the exact `op item create` / `op item edit` command for the human to run.

**Neither SA can access:** Work - Sensitive, Personal - Sensitive.

The SA token is stored in each machine's launchd plist as `OP_SERVICE_ACCOUNT_TOKEN`. It's the ONE secret that lives on disk — everything else is resolved from 1Password at startup.

**[CUSTOM]** SA token bootstrap: the service account token is the single on-disk secret that bootstraps all other credential resolution. This is our custom zero-manual-intervention cold-start pattern — no human auth needed after power-on.

---

## Secret Injection Flow (2026-04-08)

**[CUSTOM]** Two complementary mechanisms handle secrets. OpenClaw's native SecretRef system handles credentials on supported config surfaces. An `op run` wrapper (or resolved plist env vars) handles env vars that skills/plugins read from the process environment.

### Architecture: Hybrid SecretRef + env var injection

```
┌─────────────────────────────────────────────────────────┐
│ openclaw.json — credential fields (SecretRef surface)   │
│                                                         │
│  models.providers.hud.apiKey:                           │
│    { source: "exec", provider: "op-hud-api", id: "value" } │
│                                                         │
│  secrets.providers.op-hud-api:                          │
│    command: /opt/homebrew/bin/op                         │
│    args: ["--cache=false", "read", "--no-newline",      │
│           "op://Global/<item-id>/credential"]            │
│    passEnv: ["OP_SERVICE_ACCOUNT_TOKEN", "HOME"]        │
│                                                         │
│  → Resolved by OpenClaw at startup via exec provider    │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ Env vars for plugins/skills (NOT on SecretRef surface)  │
│                                                         │
│  Peter: op run --env-file=.env.op resolves op:// refs   │
│  Carnie: resolved values in plist EnvironmentVariables  │
│          (op run deadlocks in Carnie's launchd context) │
└─────────────────────────────────────────────────────────┘
```

### SecretRef-eligible fields (use exec providers)

These fields are on the OpenClaw SecretRef credential surface and accept `{ source, provider, id }` objects:

| Surface | Examples |
|---------|----------|
| `models.providers.*.apiKey` | HUD, Anthropic, Moonshot |
| `channels.slack.botToken/appToken/userToken` | Slack tokens |
| `channels.telegram.botToken` | Telegram bot token |
| `gateway.auth.token` | Gateway local auth |
| `skills.entries.*.apiKey` | Skill API keys (sixtyfour, resend, attio, ashby) |
| `tools.web.search.apiKey` | Web search provider key |

Full supported surface: `openclaw/docs/reference/secretref-credential-surface.md`

### Env vars NOT on SecretRef surface (need process env injection)

These are read by plugins/skills from `process.env` and don't have SecretRef-eligible config paths:

| Env var | Why no SecretRef | Injection method |
|---------|-----------------|------------------|
| `HONCHO_API_KEY` | Plugin config rejects SecretRef objects (`must be string`). OpenClaw issue #33541 tracks generic plugin config SecretRef support. | Plist env var (resolved via `op read`) |
| `EXA_API_KEY` | Web search tool reads from env | Plist env var (resolved via `op read`) |
| `BRAVE_API_KEY` | Plugin webSearch surface exists but not configured | .env.op (Peter) / plist (Carnie) |
| `ATTIO/ASHBY/FIREFLIES/...` | Skill env vars without metadata declarations | .env.op (Peter) / plist (Carnie) |
| `OURA_*`, `CDC_*`, `GOG_*` | Domain-specific env vars | .env.op (Peter) / plist (Carnie) |

### Machine-specific patterns

**Peter (Mac Mini):** `op run --env-file=.env.op` wrapper works. Plist calls `openclaw-launch.sh` which wraps `op run`.

**Carnie (Mac Mini):** `op run` deadlocks inside launchd Mach bootstrap namespace (see `carnie/troubleshooting.md`). Env vars are resolved at plist-write time via `op read` and stored directly in the plist `EnvironmentVariables`. To update: re-run `op read` and update the plist, then `launchctl kickstart -k gui/501/ai.openclaw.gateway`.

### .env.op file format

```
# op:// references — safe to keep on disk (no actual secrets)
HUD_API_KEY=op://Global/ttqtnr7xiwnva42ezmpckwwgei/credential
HONCHO_API_KEY=op://Global/b54fesn6l7bb4myvifb2txhvlu/credential
SLACK_BOT_TOKEN=op://Carnie/hpg6tisjyfv5amkdsruu7h3vuq/credential
```

Uses item IDs (not names) to avoid issues with special characters in titles.

**Locations:**
- Carnie: `/Users/minh/.openclaw/.env.op` (25 refs — canonical reference, not used at runtime due to op run deadlock)
- Peter: `/Users/peterbot/.openclaw/.env.op` (12 refs — actively used by op run)

### Self-restart safety

**Always use:** `launchctl kickstart -k gui/501/ai.openclaw.gateway`
**Never use:** `launchctl unload` + `launchctl load` — this orphans the service when the agent does it to itself. See `carnie/troubleshooting.md`.

---

## Key Rotation

When rotating a secret:
1. Update the item value in 1Password (vault item)
2. Restart the agent:
   - **Peter:** `launchctl kickstart -k gui/501/ai.openclaw.gateway` (op run re-resolves .env.op automatically)
   - **Carnie:** Re-resolve the env var via `op read`, update plist, then `launchctl kickstart -k gui/501/ai.openclaw.gateway`
   - **SecretRef fields:** Just restart — exec providers re-resolve from 1Password automatically

**No Environments duplication needed.** The previous `.env.op` + Environments dual-update pattern is superseded by the SecretRef + op run hybrid.

---

## Naming Conventions

- **Titles:** Descriptive, no brackets (brackets break `op://` URIs)
- **Tags:** Do NOT use tags on items by default. Tags cannot be programmatically removed via `op` CLI — `--tags ""` throws "invalid JSON" (bug in v2.33.1, confirmed 2026-04-05). Tags can only be cleared via the desktop app UI manually, which doesn't scale. If you need to categorize items, use vault placement + title conventions + notes fields instead. Tags are acceptable only for manual one-off items where you're certain the tag is permanent.
- **Categories:** Use `API_CREDENTIAL` for all API keys. `SECURE_NOTE` for JSON blobs. `IDENTITY`/`PASSPORT` for PII.
- **Date fields on API_CREDENTIAL items:**
  - `valid from` and `expires` are DATE type fields — set them with `YYYY-MM-DD` in `op item create`/`op item edit` (e.g., `"valid from=2026-04-01" "expires=2036-04-03"`).
  - If omitted, they default to `0` (epoch zero), which displays incorrectly in the 1Password UI.
  - Most SaaS API keys don't expire — set `valid from` to creation date and leave `expires` at 0 (or set to a far-future date if you want a review reminder).
  - For JWTs or time-limited tokens, decode `iat`/`exp` claims and set both fields.
- **Notes format:**
  ```
  Env var: HONCHO_API_KEY
  Used by: carnie, peter
  Purpose: Honcho cross-session memory and user modeling API
  Dashboard: https://app.honcho.dev
  ```

---

## Adding a New Secret

1. Create item in the correct vault with correct category + tag + notes format
2. Add `op://` reference to the agent's `.env.op` file (use item ID, not name)
3. Add the variable to the Environment in 1P app (Developer → Environments → edit)
4. Restart agent: `op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart`
5. Verify: `launchctl print gui/$(id -u)/ai.openclaw.gateway | grep NEW_VAR`

---

## CLI Reference

```bash
# List vaults (SA or desktop app)
op vault list

# List items in a vault
op item list --vault "Work - Safe"

# Read a secret by reference
op read "op://Global/HUD API Key/credential"
op read "op://Global/<item-id>/credential"    # safer — avoids title issues

# Get full item details
op item get <id> --reveal --vault Global

# Create an item
op item create --category=apiCredential --title="New API" --vault="Global" \
  "credential=sk-xxx" \
  "notesPlain=Env var: NEW_API_KEY\nUsed by: carnie\nPurpose: ..." < /dev/null

# Edit (IMPORTANT: redirect stdin to avoid JSON parse error)
op item edit <id> --tags "newtag" < /dev/null
op item edit <id> --title "New Title" < /dev/null

# Move between vaults (creates copy in destination, deletes from source — gets new ID)
op item move <id> --current-vault "Old" --destination-vault "New"

# Delete
op item delete <id> --vault "Vault Name"

# Run command with secrets injected
op run --env-file=.env.op -- <command>
op run --no-masking --env-file=.env.op -- <command>  # don't mask in stdout
```

### CLI Gotchas

- **Always `< /dev/null`** for `op item edit` and `op item create` when running via SSH or scripts. Without it, `op` reads stdin as a JSON template and throws "invalid JSON provided."
- **Parentheses in titles** break `op://` URIs. Use item IDs instead of names in `.env.op` files.
- **`--tags ""` to clear tags** throws "invalid JSON" despite docs saying it should clear. Known CLI bug (v2.33.1). Clear tags via the desktop app UI instead. *Because of this bug, do not use tags on items created by agents — they become permanent unless manually removed from the GUI.*
- **Service accounts are read-only.** Can read and list items. Cannot create, edit, delete, or move.
- **Vault access is immutable** on service accounts. Plan vault scoping carefully at creation time.

---

## Desktop App Integration

Required for interactive `op` use (MacBook, Claude Desktop, Claude Code).

1. Open 1Password desktop app
2. Settings → Developer → **"Integrate with 1Password CLI"** → ON
3. Verify: `op vault list` (prompts for fingerprint)

**Note:** CLI operations require the app to be unlocked. Parallel `op` commands queue and timeout (single-threaded IPC). Run sequentially.

---

## 1Password Environments (Beta — KIV)

Environments are a UI-managed alternative to `.env.op` files. Variables are stored in 1P and injected via `op run --environment <id>`. Two Environments exist:

- `carnie-production` (scoped to carnie-agent SA)
- `peter-production` (scoped to peter-agent SA)

**Status:** The `--environment` flag requires beta CLI (v2.33.0-beta.02+). Our stable CLI (v2.33.1) only supports `--env-file`. When the flag ships to stable, migrate from `.env.op` files to native Environments to eliminate the vault↔environment duplication.

---

## Official Resources

| Resource | URL |
|----------|-----|
| Agentic AI Security | https://1password.com/solutions/agentic-ai |
| AI Agent Tutorial | https://developer.1password.com/docs/sdks/ai-agent/ |
| Service Accounts | https://developer.1password.com/docs/service-accounts/get-started/ |
| CLI Docs | https://developer.1password.com/docs/cli/get-started/ |
| Environments (beta) | https://developer.1password.com/docs/environments/ |
| Secret References | https://developer.1password.com/docs/cli/secret-references/ |
| SSH Agent | https://developer.1password.com/docs/ssh/agent/ |
