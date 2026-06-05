# Task #00000709 — 1Password notes-format sweep (Draft A application + scope-probing automation)

*Created:* 2026-05-31 ~02:15 SGT
*Originating Slack thread:* https://menhguin.slack.com/archives/C0ABMV03NJF/p1780088162663429
*Status:* done (2026-05-31; 46/49 items Draft A applied via CLI + the 3 SSH_KEY items rolled into #689 followup)
*Probe script:* `1p-scope-probe.py` archived to `ehoy-data/raw/misc/1p-scope-probe-task709-2026-05.py` (2026-06-01)
*Owner:* human+agent (carnie or successor)
*Estimated session length:* one focused 30-90 min session (with API probing) or two shorter ones (probe + apply)
*Why a separate task file:* the original Slack thread became dense (RAM cleanup → retention audit → Slack MCP → architecture-docs deep research → 1P refactor). Splitting this off keeps the new session's context budget clean — no need to load all that prior reasoning to apply a settled format.

---

## tl;dr for the next session

1. Read `architecture/1password.md` (it has the Draft A notes-format spec embedded) + the §"Worked example" below in this task file
2. Probe each provider's actual live scope by hitting their API (`/me`, `/auth/test`, dashboard scope-introspection endpoints, etc.) — don't trust the existing notes text
3. Apply the Draft A format to all 49 API_CREDENTIAL items across `Personal - Safe`, `Global`, `Work - Safe`, `Carnie` vaults — running on **behemoth** with interactive `op` (SA on Carnie can't write the SSH-key category)
4. Where the API probe contradicts the existing notes (Beeper, X Developer are known cases), update to live truth
5. Apply the Phase 3.5 defense-in-depth scope sweep at the same time (IBKR / Crypto.com / Beeper / bridged-social / gog — see §"Defense-in-depth scope items" below)

---

## Context that's already settled (don't re-derive)

These were the load-bearing decisions from the originating thread. Don't relitigate; the new session inherits them.

| Decision | Why | Source |
|---|---|---|
| Draft A is the agreed format | Stripe / Vault / AWS / GCP / OWASP / NIST converge; Anthropic agentic-AI position aligns | 2026-05-30 deep research, see Slack thread |
| Free-form prose in `notesPlain` only, no custom 1P fields | (a) `op item edit` doesn't support SSH_KEY category, (b) prose is grokkable by any framework / human / fresh agent without parser tooling, (c) Minh's preference is text-first | Minh in thread + the SSH_KEY block we hit live |
| YAML frontmatter is NOT adopted | Adds parser complexity for marginal gain on a fresh-agent surface; `*Last verified:*` text marker is enough | Minh's pushback in thread |
| 8 structured "header" fields at top of notes + 5 prose sections | Industry-converged minimum (purpose / scope / risk / rotation / owner / verified) | 2026-05-30 deep research |
| Run on behemoth (not Carnie) | SA on Carnie is read-only on `Personal - Safe`. `op item edit` for SSH_KEY category isn't supported via CLI at all (2026-05-30 finding). Some edits need the desktop-app `op` integration. | hit live this session |
| Beeper API key + X Developer API Key have **stale "scope" text** that contradicts the actual live toggle | Minh toggled both READ-ONLY 2026-05-30; notes still say old scope | Slack thread + live 1P inspection |
| All four SA-readable vaults in scope; `Work - Sensitive` / `Personal - Sensitive` are out of scope (SA can't see them, do separately) | Vault permissions | `architecture/1password.md` vault structure section |

---

## The Draft A format

Stored as plain prose in `notesPlain` (`---` separator between header fields and prose sections, no YAML).

```
Env var(s):        <SCREAMING_SNAKE one per line or comma-list; include op:// refs if useful>
Used by:           <which agents/scripts consume this — Carnie, Peter, Lily, ehoy/scripts/X, etc>
Owner:             <Minh (personal) | HUD | Carnie (agent identity) | etc>
Dashboard URL:     <https://... — where the provider's key-management page lives>
Token type:        <PAT | OAuth-app | OAuth-user / OAuth 2.0 PKCE | service-account | bridge-config | etc. — free-form description, not enum>
Last rotated:      YYYY-MM-DD (creation date or last regenerate)
Last verified:    YYYY-MM-DD (date the scope text below was confirmed accurate against the live provider — DIFFERENT from Last rotated)
Rotation cadence:  <On-leak only / Quarterly / 90 days / On-compromise / etc — free-form>

---

Purpose:
<One-paragraph what-this-key-exists-for. Why it was created, what it backs in our stack.>

Scope / permissions:
<2-6 lines of free-form prose. Describe what the key CAN do, what it CAN'T. Be specific. Quote the provider's own scope language where it has any. Note any IP/region restrictions, rate limits, scope-vs-token semantics (e.g. "toggle is app-level not token-level"). If you toggled the scope recently, note the date and the old scope for audit history.>

Risk if leaked:
<1-3 lines. What an attacker could do with this in <5 minutes. What they could NOT do. Bound the blast radius. Quantify if possible ("annoying scraping bill" / "send-as-Minh on Slack" / "real-money trade authority capped at $X" etc).>

Rotation procedure:
<Step-by-step. Include URL to the create-new-key page, the env-var consumers to update, the verification command (curl that hits /me or equivalent), and a note to update Last rotated + Last verified after.>

Agent guardrails (if any):
<One-line behavioral hint for agents using this key. e.g. "Read-only — if agent attempts POST it'll get 403, that's the toggle not a bug." Defense-in-depth note: this is NOT enforcement; the toggle at the provider dashboard is enforcement. Notes are documentation.>

Free-form notes:
<Anything else — quirks, why it's two keys not one, historical context, callback URL, tier/pricing, initial use case, etc.>
```

---

## Worked example (Minh approved this format end of 2026-05-30 session)

### Before (current state, X Developer API Key, item id `deau452bv43l5ctswa7g52ff3u` in `Personal - Safe`)

```
Env vars:
  X_CLIENT_ID (op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/client_id)
  X_CLIENT_SECRET (op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/credential)

Used by: carnie (DM export scripts; planned monthly Twitter archive cron)
Purpose: OAuth 2.0 user-context auth for reading X (Twitter) DMs via v2 API
Dashboard: https://developer.x.com/en/portal/projects/32910955
App permissions: Read and write and Direct message    ← WRONG (toggled read-only 2026-05-30)
Callback URL: http://localhost:8080/callback
Tier: Pay Per Use (v2) — micropricing per call
Created: 2026-05-11

Initial use case: DM export with Asuka...
```

### After (Draft A applied)

```
Env vars:         X_CLIENT_ID, X_CLIENT_SECRET (op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/{client_id,credential})
Used by:          carnie (DM export scripts; planned monthly Twitter archive cron)
Owner:            Minh (personal)
Dashboard URL:    https://developer.x.com/en/portal/projects/32910955
Token type:       OAuth 2.0 user-context (PKCE flow) — client credentials + per-user access token
Last rotated:     2026-05-11 (creation)
Last verified:    2026-05-30
Rotation cadence: On-leak only; X portal supports one-click regenerate

---

Purpose:
OAuth 2.0 user-context auth for reading X (Twitter) tweets and DMs via the v2 API. Backs ehoy's Twitter archive pipeline and per-user DM cross-references for financial-ledger reconstruction.

Scope / permissions:
App permissions toggled to READ-ONLY in the X Developer Portal on 2026-05-30 (was previously "Read and write and Direct message" — the old scope is documented here as the historical state). With the current setting, the bearer token can call GET endpoints on the v2 API (tweets, users, timelines, search/recent, DMs) but POST/DELETE endpoints (POST /2/tweets, DELETE /2/tweets/:id, /2/users/:id/following, DM send) return 403. The toggle is at the app level, not the token level — rotating the token does not reset the toggle, but recreating the app would.

Risk if leaked:
Attacker can read public + Minh-accessible tweet data + DM history at Minh's rate-limit allowance. Cannot post, DM-send, follow/unfollow, or change account settings. Blast radius is "annoying scraping bill + DM-archive read" not "posts as Minh." If POST permissions are ever re-enabled, blast radius escalates to "posts as Minh."

Rotation procedure:
1. https://developer.x.com/en/portal/projects-and-apps → select app → Keys and tokens → Bearer Token → Regenerate.
2. Paste new value into this 1Password item's `credential` field.
3. Update env-var refs wherever consumed: `rg X_CLIENT_SECRET ~/local/ehoy`
4. Verify: `curl -H "Authorization: Bearer $TOKEN" https://api.x.com/2/users/me` → expect 200 with Minh's user object.
5. Update `Last rotated:` and `Last verified:` fields above.

Agent guardrails:
Read-only. Any agent attempting POST /2/tweets via this token will get 403 — that's the dashboard toggle, not a bug. If you NEED to post, mint a separate write-scoped key (does not currently exist; document if added).

Free-form notes:
Callback URL: http://localhost:8080/callback
Tier: Pay Per Use (v2) — micropricing per call
Initial use case (2026-05-11): DM export with Asuka (participant ID 2758050649 / @VoidAsuka) to cross-reference Apr-May 2026 financial ledger reconstruction.
```

---

## Sweep results (state as of 2026-05-31 02:00 SGT)

**49 API_CREDENTIAL items across 4 SA-readable vaults.** Gap counts vs Draft A:

| Field | Missing in | % |
|---|---|---|
| `risk_if_leaked` | 49/49 | 100% |
| `token_type` | 49/49 | 100% |
| `last_rotated` | 49/49 | 100% |
| `last_verified` | 49/49 | 100% |
| `rotation_cadence` | 49/49 | 100% |
| `scope` (in any form) | 46/49 | 94% |
| `dashboard` | 29/49 | 59% |
| `env_var` | 17/49 | 35% |
| `purpose` | 10/49 | 20% |
| `used_by` | 8/49 | 16% |

Full per-item sweep dump exists at `/tmp/1p_sweep.txt` at time of writing — regenerate via the Python script in §"Re-run sweep" below if the file is gone.

### Vault → item ID mapping (49 items)

**Personal - Safe (16 items)**
- `Beeper API key` — `62x6m2qlckobhpnt66n675e4de` ⚠ scope text stale
- `X Developer API Key` — `deau452bv43l5ctswa7g52ff3u` ⚠ scope text stale (worked example above)
- `Google OAuth Token` — `yngvmcvvizda53rvespzwdnddu`
- `Telegram App Credentials` — `72sljuev6nwkkwkp4gmgluhlti`
- `Carnie Personal OAuth Client (ehoy)` — `r5w2oevvqblzuvlfvm5xogqjjq`
- `Oura OAuth Application` — `f3lzmhfyerqbwosmb6yliogklu`
- `Oura PAT` — `iv4bu35tlia2tfeea2joq7ppma`
- `OpenReview` — `3jsirvj6bbafcjef7tqnhtnqhi`
- `Pocket API Key` — `ajcq4p4f5737otw2d46uagvrue` (❓ what does it do? `architecture/pocket.md` says physical device only)
- `IBKR Flex Query` — `fkdesjjg2hrip54yhyjsnwvumu` (Phase 3.5 scope-check candidate)
- `GetXAPI Key` — `h2atq3snch4o2qnetekjw4wkqy` (❓ what is this? different from X Developer API)
- `Home Assistant Long-Lived Token` — `zwotywiwe5zd76xnh6yizpwbwq`
- `Crypto.com APP API Key (Agent Copy)` — `3athtcvmya4nx5avlg3qwinyka` (Phase 3.5 scope-check candidate)
- `GOG Keyring (Google OAuth for OpenClaw)` — `d26fb2xy5di4q3jranh4fv3jz4` (Phase 3.5 scope-check candidate — email read+write is INTENDED)
- `Anthropic API Key` — `z57ttqerdt57lv6ouwg7s255ou` (which is the personal one vs HUD? clarify Owner)
- `Telegram Credentials JSON` — `7cejqmx2jpeaqdge2nbe3ngvuq` (❓ duplicate of `Telegram App Credentials` per `architecture/1password.md` note; consolidate?)

**Global (8 items)**
- `Supermemory API Key (Carnie/OpenClaw)` — `fadvpjbxzmwwncq6bw3esqrwbq`
- `Exa API` — `5gdkmgt3p3sgvguzbgc4og2kza`
- `hud-ai-agents.pem` — `4nbtfrkgjx3ommbwpcyo4fjhmq`
- `HUD API Key` — `ttqtnr7xiwnva42ezmpckwwgei`
- `Brave API` — `ygjetfugaqgfptftwx7p6f6y3y`
- `Moonshot API Key` — `nrjmmisyezesmfnlodkmurfgo4`
- `OpenRouter API` — `u2dq52vxabtdq4may34uspnapu`
- `Honcho API Key` — `b54fesn6l7bb4myvifb2txhvlu`

**Work - Safe (12 items)** — for HUD-context items: confirm Owner is HUD / mark explicitly
- `Fireflies API Key` — `l65smiwxoveoramkeg32oax45i`
- `Ashby API Key` — `dpiofl27tn5kznxzczczelstzq`
- `Notion MCP OAuth Token` — `f2us4zwub6b5fcgubkt5xna7hy` ✅ scope already documented
- `Peter HUD OAuth Client (peter-bot-hud)` — `nmdwzmqo7x3rd3ckvrdfrckcyi`
- `Google OAuth Token - recruiting@hud.so` — `qmk33fojiopprslxezonm5xszy`
- `Resend API Key (Full Access)` — `kdf5v5fy5sj6cwhxd53luvtns4`
- `SixtyFour API` — `vvton6zs6io7awwfsfmp4clwwu`
- `Exa Websets API Key` — `fin2ontmgrniki3zydpyabpfpq`
- `Attio API` — `ekffzmhsm4lgasabshlgjyqvy4`
- `Gauge API Key` — `maaced5jlgzbakeh3o2thxg2bu`
- `GitHub App - hud-ai-agents` — `swg32bohnd3udw3awsj3fxoozq` ✅ scope already documented
- `Claude Code OAuth Token` — `bfcg3aghu72gr66zuutqrcsoyi`

**Carnie (13 items)** — agent-runtime credentials
- `Lily Slack Bot Token (xoxb)` — `aygvleapzdmftsom5tz6sltexa`
- `Carnie Mac Mini SSH Key` — `3mmj5smawelyiqab4rh6wsyohe` ⚠ SSH_KEY category — `op item edit` not supported via CLI; needs interactive desktop-CLI or 1P GUI
- `Carnie Slack App Token (xapp)` — `6mgrctwqe6z5rhysnlezghh7yi`
- `Gateway Auth Token` — `twkspwhy7kgp7pkzvvsipov6da` (❓ what's it for? probably OpenClaw gateway loopback auth)
- `Carnie VPS SSH Key (ed25519)` — `eoo2jqweu5l5pz3s5kj66iuzne` ⚠ SSH_KEY category
- `Lily Slack App Token (xapp)` — `rc3dbketfrgqnzogclxq6l22li` ✅ scope already documented
- `Carnie VPS SSH Key (GCE RSA)` — `h5xv2xnrvebmuco3ygqb7g7nqy` ⚠ SSH_KEY category
- `Carnie Slack Bot Token (xoxb)` — `hpg6tisjyfv5amkdsruu7h3vuq`
- `Carnie VPS Key` — `nyxuvqpeaycgzwcogk3ri36toy` ⚠ flagged `[STALE: API_CREDENTIAL with hash, not actual key]` in `architecture/1password.md` — propose deletion as part of sweep
- `Carnie Telegram Bot Token` — `ljzuudkkw65jtw5tabqtpuhn7e`
- `Lily Slack User Token (xoxp)` — `lpehrlpuzccawh4rs4q6urqx4m` ✅ scope already documented
- `Service Account Auth Token: carnie-agent` — `lryad463jj5twmencwndeai3hq` (rotation cadence? "On-compromise" or periodic?)
- `Carnie Slack User Token (xoxp)` — `eogh5j5n3xgcjazr7mnth4zb5e`

---

## Defense-in-depth scope items (Phase 3.5)

From original Slack thread message: *"for example for IBKR full read is fine, trading is not for now. for beeper and social media read but not write (yet). for gog im actually not sure, email perms is kinda fine bc sometimes i need to mass automate hud inbound outbound stuff in batches. crypto im actually fine giving trading but not withdraw permissions"*.

For each, probe the live scope via the provider's API or dashboard, then update the 1P notes' `Scope / permissions:` block to match. Where scope is too wide for stated intent, *trim it at the provider* and update notes to reflect.

1. **IBKR Flex Query** — confirm Flex Web Service token scope. Should be report-export-only (Flex Query reports), NOT trading-capable. Flex API is read-only by design but verify the query types enabled in the IBKR portal don't include anything write-flavored.
2. **Crypto.com APP API Key** — confirm trade-capable but NOT withdraw-capable. Crypto.com Exchange API lets you toggle scopes; the canonical safe scope set is `Read` + `Trade`, NOT `Withdraw`. Probe: try a withdraw API call, expect 403.
3. **Beeper API key** — confirm READ-ONLY at Beeper Desktop → Settings → Integrations → Approved connections. Smoke-tested 2026-05-30: POST /v1/chats returned `403 Insufficient permissions. Required scopes: write, missing: write`. Capture this exact response in the notes as proof.
4. **X Developer API Key** — confirm READ-ONLY at X Developer Portal app permissions. Worked example above already documents this.
5. **Telegram App Credentials / Bot Token** — Telegram API keys don't have granular scopes like OAuth; the only safety net is "bot vs user-context API". Document which it is for each.
6. **Reddit API** (if installed per task #623, may not be) — confirm read scope only.
7. **gog (Google OAuth Token)** — email read+write is INTENDED for HUD batching. *Don't trim.* Document the deliberate width and the rationale ("HUD inbound/outbound automation; minh accepts the blast radius").
8. **Anthropic API Key** — usage cap / spend limit in Anthropic console? Document.
9. **HUD API Key** — internal, scope is whatever HUD gateway lets the key do. Document.

---

## Automation candidates (the actual reason this is a new task file)

Minh's stated reason for the new task file: "*i plan on having you literally try to scan/hit the actual APIs to automate the 'what is my scope' stuff or whatever else is automatable.*"

For each credential, try to programmatically probe its scope rather than trust the notes. Patterns:

### Per-provider scope-introspection endpoints

| Provider | Endpoint that returns scope/permissions | Notes |
|---|---|---|
| Slack | `auth.test` returns `team`, `user`, `is_bot`; granular scopes via `apps.permissions.info` (admin) or implicit-from-token-prefix (`xoxb` vs `xoxp` vs `xapp`) | Run for each Slack token (Carnie xoxb/xapp/xoxp + Lily xoxb/xapp/xoxp) |
| X (Twitter) | No scope-introspection endpoint exposed; have to read app permissions from Developer Portal HTML. Or attempt a write call and observe 403 → infer scope. | App-level toggle, not token-level. Use the smoke-test pattern (try POST, observe error) — same as we did for Beeper. |
| Beeper | `GET /v1/info` returns `mcp_enabled`; smoke-test POST to confirm read-only. Already done 2026-05-30, capture the exact 403 response in notes. | API binds to loopback; must SSH to behemoth + Beeper Desktop must be running. |
| GitHub App | `GET /installation/repositories` + `GET /app` returns installation-level permissions. | Capture the explicit permission map (contents/metadata/PRs/issues) in scope text. |
| Google OAuth | `GET https://www.googleapis.com/oauth2/v3/tokeninfo?access_token=X` returns granted scopes. Use this for both `Google OAuth Token` (personal Gmail/Drive) and `Google OAuth Token - recruiting@hud.so`. | Refresh token first if access token expired. |
| Notion | `GET /users/me` works for any auth scope; granted scopes are workspace-config. Read the Notion app integration settings page. | OAuth scope text already documented. |
| Anthropic | `GET https://api.anthropic.com/v1/messages` with a tiny payload → infer if the key is alive; no scope endpoint. Spend/usage is at console.anthropic.com. | Document spend cap if set. |
| OpenRouter, Moonshot, Honcho, Supermemory, Brave, Exa | Generally no scope-introspection; just account-level keys. Document tier / quota. | |
| Crypto.com | `GET /v1/account-summary` works with any scope; for write-scope confirmation, probe `POST /v1/private/create-withdrawal` with $0 → expect 401/403 if no withdraw scope. **DO NOT actually trigger a real withdraw.** | Use the testnet if available. |
| IBKR Flex | `GET https://www.interactivebrokers.com/Universal/servlet/FlexStatementService.SendRequest` returns the query types the token can run. | Read-only by design; verify no trade-capable Flex queries exist. |
| Oura | `GET /v2/usercollection/personal_info` works with any token; granted scopes from app-installation page. | Read-only API for personal devices. |
| HA | Long-lived access tokens have full API scope by design (no scope subdivisions in HA). | Document the full-API blast radius. |
| SSH keys (Carnie / VPS / Mac Mini) | Probe `~/.ssh/authorized_keys` on each remote host for the matching pub key to confirm what the key actually unlocks. | Per-host, not per-key. |

### Build the probe script

A single Python script that iterates over all 49 items, dispatches the right probe per provider (key off `title` substring or item id mapping), and outputs a markdown diff against current notes:

```
~/local/bin/1p-scope-probe.py  (proposed location)
```

Output format per item: current notes vs probed-live result, side-by-side. Lets Minh approve a batch of edits at once instead of one-at-a-time.

### Apply edits

For each item where probed-live differs from notes:
- API_CREDENTIAL: `op item edit <id> --vault "<vault>" "notesPlain[text]=<new notes>"` (works via desktop-app CLI on behemoth)
- SSH_KEY: `op item edit` returns "SSH Key item editing in the CLI is not yet supported" → use 1P GUI on behemoth manually, OR wait for 1P CLI to add support (KIV section in `architecture/1password.md`)

---

## Re-run sweep (regenerate `/tmp/1p_sweep.txt` if needed)

```python
import json, subprocess
VAULTS = ["Personal - Safe", "Global", "Work - Safe", "Carnie"]
def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout
out_lines = []
for vault in VAULTS:
    out_lines.append(f"\n{'='*60}\nVAULT: {vault}\n{'='*60}\n")
    items = json.loads(run(["op","item","list","--vault",vault,"--format","json"]))
    for it in items:
        item_id = it["id"]; title = it["title"]; category = it.get("category","?")
        notes_raw = run(["op","item","get",item_id,"--vault",vault,"--fields","label=notesPlain","--format","json"])
        try:
            notes = json.loads(notes_raw).get("value","") or ""
        except Exception:
            notes = ""
        out_lines.append(f"\n--- {title} [{category}]  id={item_id}")
        out_lines.append(notes)
with open("/tmp/1p_sweep.txt","w") as f:
    f.write("\n".join(out_lines))
print(f"Wrote /tmp/1p_sweep.txt ({len(out_lines)} lines, {sum(1 for l in out_lines if l.startswith('---'))} items)")
```

---

## Suggested session order

1. **Verify Beeper Desktop is running on behemoth** (so the API smoke-test works) — open it manually if needed
2. **Run the per-provider probe script** (build it first if not yet built) on all 49 items, write the side-by-side diff to `/tmp/1p_probe_diff.md`
3. **Surface the diff to Minh** — let him approve batches of "live-matches-notes ✓" vs "needs update ✗"
4. **Apply Draft A** to a single canonical item first (X Developer API Key — Minh's already pre-approved the worked example) as a live test
5. **Batch through the rest** — group by vault, surface in batches of ~5 items at a time
6. **SSH-key items** (Carnie Mac Mini SSH Key, Carnie VPS SSH Keys) — flag explicitly that these need 1P GUI edits, do them last
7. **Phase 3.5 scope-tightening** — for IBKR / Crypto.com / Beeper / X / bridged-social, probe live scope and tighten at provider if wider than intended
8. **Stale-item cleanup** — propose deletion of `Carnie VPS Key` (already flagged stale) and consolidation of `Telegram App Credentials` + `Telegram Credentials JSON` (duplicates per `architecture/1password.md`)

---

## Relevant files

| Path | What's in it |
|---|---|
| `architecture/1password.md` | Vault structure, SA permissions, Draft A notes-format spec (~line 387 onwards), KIV section for 1P MCP / SSH Agent, scope-audit results from 2026-05-30 |
| `~/.openclaw/.env.op` | `op://` references that point at credentials — when notes change, env-var refs don't, but if an item is renamed they break |
| `architecture/data-retention-policies.md` | Has nothing 1P-specific but cross-refs the SSH Agent KIV |
| `architecture/beeper.md` | Beeper API key context, smoke-test results, Remote Access KIV |
| `architecture/slack.md` | All Slack token usage patterns, scopes |
| `architecture/x-api.md` | X Developer API context, Twitter archive plan |
| `architecture/gog.md` | gog (Google OAuth) deliberate-width rationale |
| `architecture/ibkr.md` | IBKR Flex Query setup |
| `tasks/task-files/00000700-skills-plugins-hermes-export.md` | Parent task; Phase 3 of that is "1password vault re-scoping" — this task is a refinement of that Phase 3 |
| `~/.openclaw/workspace/skills/1password-sa/SKILL.md` | Service-account hardening rules (don't print secrets, don't pipe to logs, etc.) |
| `/opt/homebrew/lib/node_modules/openclaw/skills/1password/SKILL.md` | The bundled 1Password skill |

---

## Out of scope for this task

- **Frontmatter refactor of the architecture/* docs themselves** — that's task #00000697, post-Hermes
- **Architecture docs format research** — done in this thread, both reports at `~/local/ehoy-data/processed/research-reports/{claude,exa}/2026-05-30-architecture-docs-*`
- **The defense-in-depth scope sweep for SENSITIVE-vault items** (Personal-Sensitive, Work-Sensitive) — SA can't see them; needs interactive 1P GUI or behemoth SSH-into-personal-account approach
- **Migration of bootstrap secrets between vaults** — that's task #00000700 Phase 3 proper
- **1P SSH Agent migration** — KIV in `architecture/1password.md`, blocked on `op item edit` SSH_KEY support
- **1P MCP server** — KIV in `architecture/1password.md`, no current load-bearing use case

---

## Done criteria

1. All 49 API_CREDENTIAL items have Draft A header fields (`Env var / Used by / Owner / Dashboard URL / Token type / Last rotated / Last verified / Rotation cadence`) populated correctly
2. All 49 items have a `Scope / permissions:` prose block that matches live-probed reality (not just whatever the old notes claimed)
3. All 49 items have `Risk if leaked:` documented (1-3 lines, blast-radius-bounded)
4. Defense-in-depth Phase 3.5: IBKR / Crypto.com / Beeper / X / bridged-social scopes confirmed at provider, tightened where stated intent was narrower
5. `gog` deliberate-width documented as such (don't trim)
6. Stale items proposed for deletion: `Carnie VPS Key` ([STALE] flag from `architecture/1password.md`), one of `Telegram App Credentials` / `Telegram Credentials JSON` (duplicate flag)
7. `~/local/bin/1p-scope-probe.py` (or equivalent) committed for repeat runs
8. Updated `architecture/1password.md` scope-audit table to reflect post-sweep state
9. Commit + push all the above

---

## Originating Slack thread (truncated context summary)

Thread `1780088162.663429` in `#carnie-the-carnifex` was originally a spring-cleaning session (RAM / battery / autostart trim). It branched through retention audits, Slack MCP per-platform strategy, slack-custom archival, deep-research orchestration (Exa vs Claude ablation), architecture docs format research, and finally back to this 1P notes-format work which was the original loop-trigger.

If you (the next session) want to reconstruct full context: read `~/local/ehoy-data/processed/research-reports/exa/2026-05-30-architecture-docs-agent-ops-at-scale-EXA.md` and `architecture/1password.md` §"Notes Format & Scope Documentation". Don't re-load the full Slack thread (it's huge and most of it is settled).

---

## Done summary (2026-05-31)

Execution thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1780165076202329

**Outcome:** 46/49 items have Draft A `notesPlain` applied; 3 SSH_KEY items rolled into #689 followup (need 1P GUI on behemoth — `op item edit` doesn't support SSH_KEY category). Pipeline: SSH to behemoth via Tailscale → `op item edit` with JSON template via stdin — verified working end-to-end.

**Applied breakdown:**
- Personal - Safe: 15/16 ✅ (CDC applied earlier turn + 15 in bulk; total 16)
- Global: 8/8 ✅
- Work - Safe: 12/12 ✅
- Carnie: 10/13 ✅ (3 SSH_KEY items deferred to #689 GUI work)

**Anomalies documented in Draft A (handed off to #689 for fix):**
- Attio API (`ekffzmhsm4lgasabshlgjyqvy4`) — REVOKED at provider, needs re-mint
- Exa Websets (`fin2ontmgrniki3zydpyabpfpq`) — 401, team-plan tier issue
- Notion MCP OAuth (`f2us4zwub6b5fcgubkt5xna7hy`) — 1P-stored refresh_token always stale (Notion rotates on every refresh); mcp-remote cache handles live; `architecture/notion.md` write opportunity
- Carnie VPS Key (`nyxuvqpeaycgzwcogk3ri36toy`) — STALE (hash not key), propose deletion
- Telegram Credentials JSON (`7cejqmx2jpeaqdge2nbe3ngvuq`) — empty duplicate stub, consolidate
- hud-ai-agents.pem (`4nbtfrkgjx3ommbwpcyo4fjhmq`) — should be DOCUMENT not API_CREDENTIAL, needs delete+recreate (will break op:// refs, sweep `.env.op` after)

**Side artifacts produced:**
- `architecture/crypto-com.md` (new) — covers `wapi.crypto.com` partner-API, HMAC-SHA256 auth scheme, scope, common commands, failure modes
- `~/local/ehoy/.claude/claude.md` — Authoritative Repo Paths section added + Crypto.com row in Platform Reference
- `~/local/ehoy/architecture/1password.md:367` — "Run `op item template list` to confirm category before any `op item create`" directive added
- `~/.openclaw/workspace/ehoy-data/processed/1password-probe/` (now at `~/local/ehoy-data/...`) — 49 raw per-item probe JSONs + consolidated 230-line diff
- `/tmp/draftA/<vault>/<id>.txt` on both Mac Mini and behemoth — the 48 Draft A bundles (still on disk for review/SSH-key paste)

**Side cleanup landed in same execution thread (not strictly #709 but related):**
- Deleted stale `~/.openclaw/workspace/ehoy-data` clone (575 commits behind, was diverging) — rescued 12 unique files first (slack-dms transcripts + research-reports)
- Deleted empty husks `~/.openclaw/workspace/local/ehoy-data` + `~/local/carnie-the-carnifex/`
- Reclaimed 14 GB total

**Doublecheck workflow for #709 closer (when picking up #689):**
1. Open 1P GUI on behemoth → Carnie vault → paste `/tmp/draftA/carnie/{3mmj5smawelyiqab4rh6wsyohe,eoo2jqweu5l5pz3s5kj66iuzne,h5xv2xnrvebmuco3ygqb7g7nqy}.txt` into the Notes field of each SSH_KEY item
2. Resolve the 6 anomalies above per the per-item Draft A notesPlain instructions (already documented inside each item's Notes after the bulk apply)
3. Decide whether to write `architecture/notion.md` (low-effort, high-clarity)
