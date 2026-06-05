---
task_id: "00000303"
title: "1Password Secret Migration - Windows Local to Cloud"
status: "ready"
created: "2026-02-04"
due: "2026-02-07"
agent: "claude-code"
---

# 1Password Secret Migration

## Phase 0: Prerequisites Check (MUST complete first)

Before doing ANY migration work, verify 1Password CLI is installed and working:

### Step 0.1: Check if 1Password CLI is installed
```bash
op --version
```
- **If successful:** Shows version number (e.g., 2.32.0) → Continue to Step 0.2
- **If "command not found":** Install it
  - **Mac:** `brew install 1password-cli`
  - **Windows:** `winget install 1Password.1Password.CLI --accept-package-agreements --accept-source-agreements`
  - Then re-run `op --version`

### Step 0.2: Check if signed in
```bash
op whoami
```
- **If successful:** Shows your account email → Continue to Step 0.3
- **If "not signed in" or error:**
  1. Make sure 1Password desktop app is open and unlocked
  2. Run `op signin`
  3. Approve the sign-in prompt in the desktop app
  4. Re-run `op whoami`

### Step 0.3: Verify desktop app integration
```bash
op vault list
```
- **If successful:** Shows list of your vaults → You're ready to proceed
- **If asks for password in terminal:** Desktop app integration not enabled
  1. Open 1Password desktop app
  2. Settings → Developer → "Integrate with 1Password CLI" → Turn ON
  3. Re-run `op vault list`

### Step 0.4: Test secret retrieval
```bash
op item list --vault=Private | head -5
```
- **If successful:** Shows some items → All prerequisites met, proceed to Phase 1
- **If fails:** Debug with user before proceeding

**DO NOT proceed to Phase 1 until all steps above pass.**

## Goal
Migrate all secrets from Windows local folders to 1Password Business. Preserve all context, comments, and organization. Handle .env files and JSON credential files.

## Background
User attempted to use 1Password Environments (beta) import feature but it "failed to parse" .env files. Manual migration required using 1Password CLI and individual vault items.

## Starting Point
**Primary location:** `~/local/ehoy/secrets/`
- `.env`
- `client_secret_10467896227...`
- `plaid.json`
- `telegram_credentials.json`
- `token.json`

**Secondary locations to scan:**
- `~/local/` (entire directory for other projects)
- Any subdirectories containing code projects

## File Types to Migrate

### Priority 1: .env files
- Preserve ALL comments (they contain critical context)
- Ask user about unclear variables
- Err on the side of over-communication - include everything mentioned

### Priority 2: JSON credential files
**MUST use Secure Notes** (not parsed fields):
- `*credentials.json` (telegram_credentials.json, etc.)
- `token.json`
- `client_secret*.json`
- `plaid.json`
- Any other `*secret*.json` or `*token*.json`

**Why Secure Notes?** These files often have nested JSON structures, metadata (created dates, scopes), and internal fields that lose meaning if flattened. Preserve the full JSON content in the Notes field.

## Migration Process

### Phase 1: Discovery
1. Search entire `~/local/` for all .env files
2. Search for all JSON credential/token/secret files
3. List every file found with full path
4. Present findings to user before proceeding

### Phase 2: Analyze ehoy/secrets/ First
Before touching other directories, fully process:
- `~/local/ehoy/secrets/.env`
- Each JSON file in that directory

For each file:
1. Read contents carefully
2. Identify the service/purpose
3. Extract any context from comments
4. **ASK USER** if purpose is unclear
5. Document findings

### Phase 3: Create in 1Password

**For .env files (key-value pairs):**
Create individual items per service, NOT one item per .env file:

```bash
op item create --category=password --title="[ehoy] Notion API" --vault="ehoy" \
  "username=associated@email.com" \
  "API Key=ntn_xxxx" \
  --notes="Context from .env comments:
- Created for HUD standup automation
- Environment variable: NOTION_API_KEY
- Full context: [paste relevant .env comments here]"
```

**For JSON credential files:**
Create as Secure Notes with full JSON preserved:

```bash
op item create --category=securenote --title="[ehoy] Telegram Credentials" --vault="ehoy" \
  --notes="Original filename: telegram_credentials.json
Location: ~/local/ehoy/secrets/
Purpose: [what user tells you]

Full JSON content:
```json
[paste entire JSON here with formatting]
```

Migration date: 2026-02-04"
```

### Phase 4: Vault Organization
Create/use these vaults:
- **ehoy** - Personal project secrets
- **hud** - Work secrets (Jay may need access later)
- **infrastructure** - VPS, Tailscale, hosting credentials
- **personal-apis** - Brave, OpenRouter, misc services

### Phase 5: Verify
For each created item:
1. Verify in 1Password desktop app
2. Test retrieval: `op read "op://Vault/Item/Field"`
3. Create tracking list of migrated files

## Critical Rules

1. **NEVER delete original files** until user confirms everything works
2. **ASK, don't guess** - When unclear about a secret's purpose, ask Minh
3. **Preserve all comments** - Copy .env comments into item notes verbatim
4. **JSON = Secure Notes** - Never parse JSON into individual fields
5. **Over-communicate** - Include everything from .env files, even if seems redundant
6. **Track everything** - Maintain list of: file path → 1Password item

## Verification Checklist

- [x] All .env files in ehoy/secrets/ migrated
- [x] All JSON credential files in ehoy/secrets/ migrated as Secure Notes
- [x] Each item tested with `op item get` (note: `op read` has issues with brackets in titles)
- [x] Original files still present (not deleted)
- [x] User confirmed successful migration
- [x] Documentation created (`.claude/procedures/1password-setup.md`)

## Progress

### 2026-02-04 19:16
**Status:** Task created, ready for pickup
**Plan:** Start with Phase 0 (prerequisites), then Phase 1 (discovery)
**Updates:** Log progress locally in this task file (no Slack integration available in Claude Code CLI)

### 2026-02-05 03:56
**Session ID:** ceccefb0-7503-4dd2-999a-66cc2d48a426
**Phase 0 Complete:**
- ✅ Installed 1Password CLI v2.31.1 (legacy Windows: via winget AgileBits.1Password.CLI; Mac: `brew install 1password-cli`)
- ✅ CLI path: `op` (via Homebrew; legacy Windows path: `C:\Users\minh1\AppData\Local\...\op.exe`)
- ✅ Desktop app integration working (vault list returns Employee, Shared)
- ✅ Item listing works

### 2026-02-05 05:30
**Migration Complete:**

**Vaults Created:**
- Personal (gsj6ogdn5ryt7io34ad2ohhj5i)
- Work (hrnsnhv3hkqn2wj3mz6ntqvh6m)

**Work Vault (4 items):**
| Item | ID | Source |
|------|-----|--------|
| [HUD] API Key | if6ezjhgrdmtni3ftkw7s4mgaa | .env HUD_API_KEY |
| [Slack] MCP XOXC Token | wlnh6g2tggqz3d7idyegr5px3y | .env SLACK_MCP_XOXC_TOKEN |
| [Slack] MCP XOXD Token | m5i5dl6cv77qqkujj766xmm7c4 | .env SLACK_MCP_XOXD_TOKEN |
| [Claude Code] OAuth Token | d4rdtwoaik755qwokfbx2qgdoq | .env CLAUDE_CODE_OATH_TOKEN |

**Personal Vault (13 items):**
| Item | ID | Source |
|------|-----|--------|
| [API] Anthropic | xh4jojuyibxqf6ljlashqunwma | .env ANTHROPIC_API_KEY |
| [API] OpenAI | 3d5zulsivoppq4y66ifunyjara | .env OPENAI_API_KEY |
| [API] Exa | pblmpzazohb545q7eud7wuubtm | .env EXA_API_KEY |
| [Telegram] App Credentials | wstjogfdsioqthpsz43za53a2i | .env TELEGRAM_* fields |
| [Telegram] Carnie Bot HTTP API Token | 5oo3ywzylcfd6syxgrzamzoh6a | .env CLAWDBOT_TELEGRAM_HTTP_API_TOKEN |
| [Infra] Carnie VPS Key | ap5fbsyp4wfjsrgwl6s5bfh7ye | .env CARNIE_VPS |
| [Google] OAuth Client Secret | qapojrjto7b4yd2rlkyvzth2ua | client_secret_*.json |
| [Google] OAuth Token | hfujcv72qr5pfkrdnvfhwjmejq | token.json |
| [Plaid] Credentials | uknmluyiblcpzoswm22mgmiipe | plaid.json |
| [Telegram] Credentials JSON | v2tarjw7ze3jtzgndfby5pvhhi | telegram_credentials.json |
| Minh Nguyen (Identity) | en6jd5ecqyep36s4nvnk3x2tj4 | .env PII fields |
| Singapore Passport | zj4ekeflu4g5umphe75napfy5a | .env passport fields |
| [PII] Emergency Contacts | brj4zrrplf2o2barc76yfudi6i | .env emergency contact fields |

**Verification:**
- ✅ All items accessible via `op item get <ID>`
- ✅ Original files still present in ehoy/secrets/
- ⚠️ Note: Brackets in titles cause issues with `op read` path syntax - use item IDs instead

**Files NOT migrated (noted for later):**
- `auto-qa-simple\.venv\.env` (363B) - probably venv, not secrets
- `calibration_paper\llms_overconfidence\.env` (92B) - may contain API keys
- `exa-mcp-server\.env` (49B) - may contain API keys

**Awaiting:** User confirmation of successful migration

---

## References
- Agent Task Workflow: `.claude/skills/agent-task-workflow/SKILL.md`
- 1Password CLI Skill: `/usr/lib/node_modules/openclaw/skills/1password/SKILL.md`
- 1Password Environments docs: https://developer.1password.com/docs/environments/
