# gog Architecture (Google OAuth for OpenClaw agents)

*Last verified: 2026-04-20*

Captures the gog (`steipete/gogcli`) setup for OpenClaw agents (Carnie, Peter). Written after a load-bearing outage on 2026-04-18 when the 2026-04-05 1Password migration orphaned OAuth tokens and a stale `peter-bot-hud` OAuth client was cross-used for both personal and work accounts. See the "Incident 2026-04-18" section at the end for the full failure mode.

> **[CUSTOM]** The flows here rely on 1Password service accounts for secret injection + `gog auth add --remote` for headless OAuth on Peter. Keyring passwords are load-bearing and must never be rotated without re-auth. See `custom-scripts-and-crons.md` for the registry of all custom configs.

---

## Who uses which account

| Agent | Host | Personal (minh1228@gmail.com) | Work (minh@hud.so) |
|-------|------|-------------------------------|---------------------|
| Carnie | Mac Mini | ✅ via `ehoy` OAuth client (personal GCP project) | ✅ via `peter-bot-hud` OAuth client (HUD GCP project, named `--client hud.so`) — accounts: `minh@hud.so`, `recruiting@hud.so` (added 2026-05-05) |
| Peter | Mac Mini | ❌ (out of scope for Peter) | ✅ via `peter-bot-hud` OAuth client (default client for Peter) |

**Principle:** Each agent's OAuth client should be **scoped to its trust domain**. Carnie's personal scope lives in a personal GCP project; HUD-owned access lives in HUD's project. Cross-using a HUD-owned OAuth client for a personal Gmail account (as we did pre-Apr-18) is fragile — a HUD admin revoking the client would silently break personal access.

---

## OAuth clients (one per trust domain)

Two OAuth clients exist. Both are *desktop-type* (Google treats desktop client secrets as non-confidential; they're still required for the OAuth flow):

### 1. Carnie personal — `ehoy` client
- **Project:** `gen-lang-client-0299532742` (personal GCP, owned by `minh1228@gmail.com`)
- **Client ID:** `1046789622768-7p144dj611s89jq7b9hjb6n5vkmilcee.apps.googleusercontent.com`
- **Publishing status:** Production (refresh tokens don't auto-expire at 7 days)
- **1Password item:** `Carnie Personal OAuth Client (ehoy)` (Personal - Safe vault, id `e5zvsw26vv3z7r2zv5r4bu3iyy` — recreated as API_CREDENTIAL on 2026-05-31 via task #00000709 Phase 0; previously `r5w2oevvqblzuvlfvm5xogqjjq` as SECURE_NOTE, archived)
- **Fields:** `client_id` (text), `client_secret` (password), `project_id` (text), `used_by` (text), `scope` (text)
- **On disk:** `~/Library/Application Support/gogcli/credentials.json` (default client)

### 2. Peter work — `peter-bot-hud` client
- **Project:** HUD GCP project (HUD-owned)
- **Client ID:** `180000713820-l2pa0551crvvn46ibsqr5f6tv3bmp1g1.apps.googleusercontent.com`
- **Publishing status:** Production
- **1Password item:** `Peter HUD OAuth Client (peter-bot-hud)` (Work - Safe vault, id `mpaa6ctcsyxj5crfoljh7cov7y` — recreated as API_CREDENTIAL on 2026-05-31 via task #00000709 Phase 0; previously `nmdwzmqo7x3rd3ckvrdfrckcyi` as SECURE_NOTE, archived)
- **Fields:** same as above
- **On disk:**
  - Peter Mac Mini → `~/Library/Application Support/gogcli/credentials.json` (default client; only client used by Peter)
  - Carnie Mac Mini → `~/Library/Application Support/gogcli/credentials-hud.so.json` (named client, selected via `--client hud.so`)

### Client-file naming convention (important)
`gogcli` expects:
- `credentials.json` → default client
- `credentials-<name>.json` (hyphen) → named client, referenced via `gog --client <name>`

There is also a legacy file `credentials.<name>.json` (dot, not hyphen) in some environments. **This file is unused by `gog` — it will not be selected by `--client <name>`.** Clean these up when you find them. See the incident section for the specific case where Carnie had `credentials.hud.so.json` (dot) sitting unused while `credentials.json` (default) was the only client actually read.

---

## Keyring password (load-bearing)

`gog` encrypts OAuth refresh tokens on disk using a PBES2-HS256+A128KW password-derived key. The password comes from the `GOG_KEYRING_PASSWORD` env var.

**Carnie injection path (2026-06-01 → forward):** The canonical env injection on Carnie is `~/.config/openclaw/gateway.env`, a user-managed dotenv file that OpenClaw merges into the gateway process env at launch (source: `state-dotenv`). It survives `openclaw update` because OpenClaw preserves any state-dotenv entries on regen.

The file contains literal plaintext:
```
GOG_KEYRING_PASSWORD=<value-from-op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password>
```
mode `0600`, owned by user. Same posture as `OP_SERVICE_ACCOUNT_TOKEN` which already lives in `ai.openclaw.gateway.env`.

**Why not `op run --env-file=.env.op` anymore:** The `~/.openclaw/openclaw-launch.sh` wrapper that *did* `op read` the keyring password is *dead code* as of the 2026-05-19 OpenClaw service-env split. launchd points its `ProgramArguments` at `~/.openclaw/service-env/ai.openclaw.gateway-env-wrapper.sh`, which loads `ai.openclaw.gateway.env` (OpenClaw-managed) and execs node — it never invokes `openclaw-launch.sh`. That split silently disconnected the keyring-password injection and produced a 13-day brick window (May 18 → May 31) until task #00000712 traced the path. Do NOT rely on `op run --env-file` for runtime injection on Carnie; it's only useful for manual shell invocations.

**Manual-shell convenience:** If you need to run `gog` from a fresh terminal without the gateway env, source the same file: `set -a; source ~/.config/openclaw/gateway.env; set +a; gog ...`.

**Two keyring items, one per agent:**

| Agent | 1Password item | Vault | Purpose |
|-------|----------------|-------|---------|
| Carnie | `GOG Keyring (Google OAuth for OpenClaw)` | Personal - Safe | Encrypts Carnie's tokens on Carnie Mac Mini |
| Peter | `Peter GOG Keyring` | Peter | Encrypts Peter's tokens on Peter Mac Mini |

**Why two:** Peter's service account doesn't have read access to `Personal - Safe`, so Peter can't share Carnie's keyring. Giving Peter's SA cross-vault read would reduce isolation. Separate items mean rotation on one doesn't touch the other.

### ⚠️ Do NOT rotate these passwords without re-auth

Token encryption is password-derived, not symmetric. Rotating the password orphans every existing encrypted token on disk — `gog` will fail every decrypt with `aes.KeyUnwrap(): integrity check failed`. Re-auth is the only path to recovery.

If you must rotate:

1. Note the current password
2. Run `gog auth add <email>` for EVERY `(agent, email)` pair across all machines
3. Rotate the 1Password item
4. If any machine is missed, its tokens become unrecoverable — only fix is to re-auth that machine

The 1Password notes field on both items contains this warning.

---

## Service account → secret injection

### Carnie (current, 2026-06-01 → forward)

Gateway env is provided by two files that get merged by OpenClaw at launch:

1. **`~/.openclaw/service-env/ai.openclaw.gateway.env`** — OpenClaw-managed. Contains `OP_SERVICE_ACCOUNT_TOKEN`, `OPENCLAW_*`, `HOME`, `PATH`, `NODE_EXTRA_CA_CERTS`, etc. Regenerated on install/upgrade.
2. **`~/.config/openclaw/gateway.env`** — user-managed (us). Contains `GOG_KEYRING_PASSWORD=<plaintext>` and any other state-dotenv entries we add later. *Survives `openclaw update`.*

When the gateway starts, OpenClaw's launchd wrapper sources `ai.openclaw.gateway.env`, then OpenClaw itself reads `~/.config/openclaw/gateway.env` and merges entries as `source: state-dotenv` into the gateway process env. Sub-agents, isolated crons, and exec subprocesses inherit the merged env from the gateway parent. This means every gog call path on Carnie resolves the same `GOG_KEYRING_PASSWORD` — env drift is structurally prevented.

`GOG_ACCOUNT` is set to `minh1228@gmail.com` by convention (manual shell invocations only — the gateway doesn't need a default since every cron/agent passes `-a <email>` explicitly).

### Carnie (legacy paths — do not use)

These exist on disk but are NOT in the active launch chain. Documented here only so future audits don't mistake them for live config:

- `~/.openclaw/openclaw-launch.sh` — obsolete wrapper. Has a 2026-05-19 `[CUSTOM]` block that *would* `op read` the keyring password and export it, but launchd does not invoke this script. Dead code. Either delete or leave as historical artifact; the comment block already exists explaining what it once did.
- `~/.openclaw/.env.op` — referenced by `op run --env-file` for manual shell convenience only. Not loaded by the gateway. Use `~/.config/openclaw/gateway.env` instead for any new env var that needs gateway-process visibility.

### Peter (still on `op run --env-file`)

Peter's gateway has not been migrated to the state-dotenv path. Peter still resolves `GOG_KEYRING_PASSWORD` via:
```
GOG_KEYRING_PASSWORD=*** - Safe/d26fb2xy5di4q3jranh4fv3jz4/password
GOG_ACCOUNT=minh@hud.so
```
in `~/.openclaw/.env.op`, loaded via `op run`. If Peter's gog ever bricks the way Carnie's did, Phase 1 of this audit (#00000712) will need to repeat on Peter — the same launchd dead-code trap likely applies.

### Keyring items

| Agent | 1Password item | Vault | Purpose |
|-------|----------------|-------|---------|
| Carnie | `GOG Keyring (Google OAuth for OpenClaw)` | Personal - Safe | Encrypts Carnie's tokens on Carnie Mac Mini |
| Peter | `Peter GOG Keyring` | Peter | Encrypts Peter's tokens on Peter Mac Mini |

---

## Re-auth procedures

### Carnie (interactive — browser on same host)

```bash
# Personal
op run --env-file=/Users/minh/.openclaw/.env.op -- gog auth add minh1228@gmail.com

# Work (uses non-default client)
op run --env-file=/Users/minh/.openclaw/.env.op -- gog auth add -c hud.so minh@hud.so
```

Each command launches a browser via the local OAuth callback listener (`http://127.0.0.1:<random-port>/oauth2/callback`). Sign in with the appropriate Google account, grant scopes, done.

### Peter (headless — remote flow via another host)

Peter Mac Mini is agent-only (no daily browser use), so we use gog's `--remote` flow:

**Step 1 (on Peter, prints auth URL):**
```bash
op run --env-file=/Users/peterbot/.openclaw/.env.op -- \
  gog auth add minh@hud.so --remote --step 1
```

Output includes an `auth_url`. Copy it.

**Step 2 (on any machine with a browser):**
- Open the `auth_url` in your browser
- Sign in, grant scopes
- Google redirects to `http://127.0.0.1:<port>/oauth2/callback?code=...&state=...`
- The callback page will fail to load (no listener). That's expected — copy the full URL from the browser address bar.

**Step 3 (back on Peter):**
```bash
op run --env-file=/Users/peterbot/.openclaw/.env.op -- \
  gog auth add minh@hud.so --remote --step 2 \
  --auth-url '<paste-full-callback-url>' \
  --services gmail,calendar,chat,classroom,drive,docs,slides,contacts,tasks,sheets,people,forms,appscript
```

Peter exchanges the code for a refresh token and writes it to the keyring encrypted with `GOG_KEYRING_PASSWORD`.

### Verification

After re-auth, test both accounts:

```bash
# Carnie
op run --env-file=/Users/minh/.openclaw/.env.op -- gog -a minh1228@gmail.com drive ls --max 1
op run --env-file=/Users/minh/.openclaw/.env.op -- gog -a minh@hud.so drive ls --max 1

# Peter
ssh peter-mac "op run --env-file=/Users/peterbot/.openclaw/.env.op -- gog -a minh@hud.so drive ls --max 1"
```

Each should return a file row — not an error.

---

## Token lifecycle

| Token type | Lifespan | Notes |
|------------|----------|-------|
| Access token | ~1 hour | Refreshed automatically by gog on each call |
| Refresh token (Production OAuth app) | Indefinite, unless unused for ~6 months or user revokes | Both OAuth clients are in Production mode |
| Refresh token (Testing OAuth app) | 7 days | **Do not downgrade any OAuth app to Testing**. Confirm status at https://console.cloud.google.com/apis/credentials/consent |

---

## Observability / smoke test

**TODO (2026-04-19):** Add a daily cron that runs `gog drive ls --max 1` on each (agent, account) pair and surfaces failures immediately. Silent gog failures were the root cause of the Apr 18 outage only being discovered under task pressure.

---

## Troubleshooting

### gog calendar/gmail/drive returns `aes.KeyUnwrap(): integrity check failed` on Carnie (2026-05-18 → 2026-06-01, recurring)

**Status:** structurally fixed 2026-06-01 (task #00000712 Phase 2 → Fix A applied).
**Bricked twice in 13 days** before structural fix landed.

**Symptom:** Every `gog <api> ...` call fails with `aes.KeyUnwrap(): integrity check failed`. `gog auth doctor` reports `keyring.password GOG_KEYRING_PASSWORD is set` + `keyring.open opened` (so env *is* populated correctly), but per-token reads fail with the AES integrity check.

**Root cause (the real one, found 2026-06-01 03:30 SGT):** The `~/.openclaw/openclaw-launch.sh` script that *was* supposed to `op read` and `export GOG_KEYRING_PASSWORD` at gateway launch is dead code. The OpenClaw service-env split on 2026-05-19 moved the launchd entry point to `~/.openclaw/service-env/ai.openclaw.gateway-env-wrapper.sh`, which loads `ai.openclaw.gateway.env` (a static OpenClaw-managed file that does NOT contain `GOG_KEYRING_PASSWORD`) and execs node. From May 19 onwards the gateway process ran with no `GOG_KEYRING_PASSWORD` in env. Every cron, sub-agent, and exec subprocess inherited the same hole. When `gog` auto-refreshes tokens (~hourly per account, on access-token expiry), it re-wraps the on-disk blob *under whatever the current process env value is*. If the gateway-spawned refresh fires with empty env, blobs get re-keyed under an empty-derived key. Manual shells (via `op run --env-file=.env.op`) have the correct env, so they used to write blobs under the right key — until the next gateway-side refresh re-keys them under empty again. Symmetric writers + asymmetric readers = brick.

**Secondary trigger:** The 1Password "GOG Keyring" item was rotated independently around 2026-05-31 08:22 SGT (Version 10), 7 minutes after a successful re-OAuth that morning. That meant *every* path — even manual `op run` shells — was now resolving a value different from what the tokens were encrypted under. Without the rotation, the gateway-side env-drift alone would have continued to brick intermittently. With the rotation, the brick became total and persistent.

**Fix applied (2026-06-01):**

1. Created `~/.config/openclaw/gateway.env` containing:
   ```
   GOG_KEYRING_PASSWORD=<plaintext value from op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password>
   ```
   mode `0600`. OpenClaw merges this into the gateway env at launch via the `state-dotenv` source, and the entry survives `openclaw update` per OpenClaw's `existing-preserved` policy (verified in `dist/auth-install-policy-*.js`).
2. Restarted gateway. Verified `ps E -p <gateway pid> | grep GOG_KEYRING_PASSWORD` returns the value, and exec subprocesses inherit it (`GOG_KEYRING_PASSWORD` set in this audit's exec context).
3. Backed up + nuked the orphaned encrypted blobs to `~/Library/Application Support/gogcli/keyring/.broken-2026-06-01/` (and same path with `.broken-2026-05-31/` from the prior recovery).
4. Re-OAuthed all 3 accounts (`minh1228@gmail.com`, `minh@hud.so`, `recruiting@hud.so`) via the `--remote` flow. New tokens encrypted under the current canonical env value, which now matches what every gateway-spawned process sees.
5. Smoke-tested calendar reads on all 3 accounts — all pass. `gog auth doctor` reports `status ok`, `3 readable OAuth tokens of 3 stored token accounts`.

**What this prevents going forward:**

- Gateway-spawned auto-refresh now writes blobs under the same key everyone else reads with. Env-drift between gateway-process callers and manual-shell callers is structurally impossible (both resolve from the same `~/.config/openclaw/gateway.env` write).
- An `openclaw update` does NOT wipe `~/.config/openclaw/gateway.env` (state-dotenv path is explicitly preserved by `collectPreservedExistingServiceEnvVars` in OpenClaw's install policy).

**What this still does NOT prevent:**

- Manual rotation of the 1Password "GOG Keyring" item. If anyone (or anything) edits the password field on this item without simultaneously running 3 re-OAuth flows + updating `~/.config/openclaw/gateway.env`, every existing token blob bricks. The 1P notes field already warns about this; reinforce by treating any update to that item as a coordinated change.
- Peter has not yet been migrated to the state-dotenv path. Peter still uses `op run --env-file=~/.openclaw/.env.op` which works because Peter's launch chain still invokes a wrapper that runs `op run`. If Peter's launch chain gets split the same way Carnie's did, the same brick mode will recur. Phase 1 of #00000712 should repeat on Peter when convenient.
- Behemoth: not audited. Tokens are per-host, so a Behemoth brick wouldn't affect Carnie, but Behemoth-side `gog` calls (rare — mostly nothing routes through Behemoth) would fail.

**gogcli version:** Carnie is on `0.19.0 (Homebrew 2026-05-22T15:52:03Z)`. Latest stable is `0.20.0` (2026-05-30) but the 0.20.0 changelog is Gmail/Sheets/Docs cleanup + an auth scope-metadata refresh fix — nothing addresses env-drift / re-wrap brick. Upgrading is safe but not load-bearing for this fix.

**Cross-references:**

- Task #00000712 (audit + Phase 2 fix application) — `tasks/task-files/00000712-gog-keyring-hardening-audit.md`
- Task #00000700 (originally held this as Phase 3.6; pulled out 2026-06-01)
- Slack thread `C0ABMV03NJF/p1780157846179729` (full 2026-05-31 → 2026-06-01 debugging session)

### op hangs indefinitely on Carnie (2026-04-20)

**Status:** resolved (2026-04-20 PDT)
**Symptom:** Every `op` invocation hangs forever in agent-exec subshells — `op whoami`, `op read`, `op run --env-file=...`. No output, no error, stack sample shows main thread stuck in `open()` syscall. All other `gog` flows (which depend on `op run` to inject `GOG_KEYRING_PASSWORD`) silently fail with `read token: no TTY available for keyring file backend password prompt; set GOG_KEYRING_PASSWORD`.

**Error:** Stack sample shows `open()` blocked, no lsof output (hung on pre-lsof syscall). `ls`/`find`/`stat`/`xattr`/`du`/`rm -rf` on `~/Library/Group Containers/2BUA8C4S2C.com.1password/` all return `Interrupted system call`.

**Affects:** Carnie (Mac Mini, macOS 15.6). Does not affect Behemoth (MacBook Pro) or Peter (its own Mac Mini). Appears to be filesystem state that accumulated on Carnie specifically.

**Mechanism:** The `op` CLI (v2.34.0) tries to load 1Password *desktop app* integration settings on startup — *even when `OP_SERVICE_ACCOUNT_TOKEN` is set and no desktop app is installed*. It reaches into `~/Library/Group Containers/2BUA8C4S2C.com.1password/`, which on Carnie is in a broken state where every filesystem syscall against it hangs at the kernel level (classic symptom of a stalled cloud-storage or dataless-file sentinel, or filesystem corruption requiring `fsck`). The 1Password desktop app is NOT installed on Carnie (`/Applications/1Password.app` doesn't exist), but the Group Container directory orphaned by a prior install is still sitting there broken. `op` has no fast-fail path for this — it just waits on the `open()` syscall forever.

**Workaround / fix:** Set `OP_LOAD_DESKTOP_APP_SETTINGS=false` in the agent's environment. This is an undocumented env var (not in `op --help`, only discoverable via `strings $(which op) | grep OP_`) that skips the desktop-integration handshake entirely, letting `op` go straight to service-account auth.

Added to `~/.openclaw/.env.op` on Carnie:
```
OP_LOAD_DESKTOP_APP_SETTINGS=false
```

After the change, `op whoami` returns in <1s and `gog` flows work end-to-end.

**Root-cause not yet fixed:** The Group Container directory itself is still broken. `sudo rm -rf` on it would probably work but we haven't tried — not needed now that op bypasses it. If the path becomes load-bearing later (e.g. if we install the desktop app again), we'll need to either force-delete it or run `fsck -fy` in single-user mode.

**Obsolescence signal:** Try `ls ~/Library/Group\ Containers/2BUA8C4S2C.com.1password/` — if it returns quickly with a valid directory listing (not `Interrupted system call`), the filesystem state is healed and `OP_LOAD_DESKTOP_APP_SETTINGS=false` can be removed from `.env.op`. Alternatively, run without the env var: `env -u OP_LOAD_DESKTOP_APP_SETTINGS op whoami` — if this completes fast, the workaround is no longer needed.

**Lesson:** `op` silently depends on a filesystem path even in pure service-account mode. Any tool that claims to be "headless" but reaches into app-specific Library paths is one corrupted dir away from hanging every call. `OP_LOAD_DESKTOP_APP_SETTINGS=false` should probably be a default for all agent environments.

Suggested cron stub (add to Carnie + Peter):

```bash
# Daily 07:00 — gog smoke test
op run --env-file=~/.openclaw/.env.op -- \
  sh -c 'for acc in $TARGET_ACCOUNTS; do gog -a "$acc" drive ls --max 1 > /dev/null || echo "GOG DEGRADED: $acc"; done'
```

---

## Incident 2026-04-18 (lessons)

**Symptom:** gog Drive search for `minh1228@gmail.com` returned `"unauthorized_client" "Unauthorized"` from Google. hud.so returned `aes.KeyUnwrap(): integrity check failed` locally.

**Root cause chain:**

1. Pre-Apr-18, Carnie's `credentials.json` held the HUD-owned `peter-bot-hud` client. Carnie was using a HUD client to OAuth a personal Gmail account — which *worked* (Google lets any OAuth client sign in any user) but was architecturally wrong and fragile.
2. Apr 5 migration created "GOG Keyring" 1Password item with password `carnie-gog-keyring`. Previous keyring password (whatever encrypted Feb 18 and Apr 1 tokens) was lost.
3. Apr 16 an agent re-authed hud.so on Carnie — token was written with *then-current* keyring password. This worked at the time, so O-1 work succeeded ~Apr 17.
4. Between Apr 16 and Apr 18, something changed the effective keyring password (likely a 1Password item edit we didn't catch — or the Apr 5 rotation's effects only surfaced now). Decrypt started failing.
5. Separately, something in HUD's GCP project removed or revoked the `peter-bot-hud` client's trust for personal Gmail (possibly scope restrictions on the OAuth consent screen, or Gemini API scope changes). Google returned `unauthorized_client` for personal Gmail but still accepted hud.so.

**What we fixed:**

- Carnie's default client swapped from `peter-bot-hud` to personal `ehoy` client (correct trust boundary)
- hud.so moved to named client (`credentials-hud.so.json`), selected via `--client hud.so`, separated from default
- Both OAuth client credentials stored properly in 1Password (not empty notes)
- Peter got its own keyring item in Peter vault (isolation from Personal - Safe)
- Peter re-authed via `--remote` flow (headless)
- Stale legacy file `credentials.hud.so.json` (dot, unused) removed from Carnie

**What would have caught this earlier:**

- Daily smoke test (see Observability section)
- Any architecture note explaining the `[CUSTOM]` flag on the keyring password — which would have forced re-auth on Apr 5 rotation

**What to avoid:**

- Never edit the 1Password `GOG Keyring` items without re-auth. Notes field contains this warning.
- Never cross-use an OAuth client across trust domains. If a new Gmail account gets added to any agent, create a new OAuth client in the right GCP project.
- Never store OAuth credentials as empty 1Password notes. Use actual `client_id` / `client_secret` fields so `op read` / `op item get` can pull them programmatically.
- **Never paste raw secrets (client_secret, keyring passwords, refresh tokens) in chat/Slack/email.** During the Apr 18 recovery, Carnie posted `GOCSPX-...` values inline in Slack while coordinating with the user. Slack retains messages server-side even after local delete, and chat history is not a secure transport. Delivery channels for secrets: (1) written directly into local files on the host, (2) injected via 1Password item (where the user or another agent reads them from the proper field), (3) typed into an interactive terminal by the user. Chat is acceptable only for `[REDACTED]` placeholders and item references like `op://Vault/id/field`.
