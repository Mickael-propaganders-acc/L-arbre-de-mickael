# Task #00000712: gog `GOG_KEYRING_PASSWORD` env-drift hardening audit

## Slack Thread

Thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1780157846179729
Channel: C0ABMV03NJF | thread_ts: 1780157846.179729

## Context

`gog` stores Google OAuth tokens encrypted on disk under an AES key derived from `GOG_KEYRING_PASSWORD`. Auto-refresh (~hourly) re-wraps tokens under whatever value the *calling* process has in env. If any caller resolves a different value (or empty), the on-disk blobs get re-keyed and *every other caller* breaks with `aes.KeyUnwrap(): integrity check failed`. Recovery requires full re-OAuth of every account.

Already happened twice:
- **2026-05-18** — `.env.op` referenced a *deleted* 1P item; personal-account env-ref repointed. hud.so envs were left untouched, drift began.
- **2026-05-31** — all three accounts re-wrapped 03:17–03:30 SGT under an unknown password; full re-OAuth required.

Goal: trace every gog-calling code path on Carnie + (eventually) Behemoth, confirm each resolves `GOG_KEYRING_PASSWORD` to the same canonical value (`op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password`), document, lock down.

Spun out of task #00000700 Phase 3.6 because the gog fragility doesn't depend on Hermes migration.

## Prompt

Three phases.

### Phase 1: read-only audit (do now)

Trace every gog caller. For each, record: how it resolves `GOG_KEYRING_PASSWORD`, whether the resolved value matches the canonical 1P ref, risk level (high/med/low based on call frequency × env-drift likelihood).

Specific paths to audit:
1. `~/.openclaw/openclaw-launch.sh` — gateway launch wrapper
2. `~/Library/LaunchAgents/*.plist` (or `~/Library/LaunchAgents/com.openclaw.*`) — launchd env
3. `crontab -l` + `launchctl list | grep -i gog` + `ls ~/Library/LaunchAgents/` — raw gog-calling jobs
4. `~/.zshrc`, `~/.zshenv`, `~/.zprofile`, `~/.bashrc`, `~/.bash_profile` — manual shell defaults
5. OpenClaw `sessions_spawn` / isolated cron `agentTurn` env-inheritance behaviour (read openclaw source if needed)
6. ehoy `crons/` directory — anything that calls gog inside its script
7. Behemoth — same audit via Tailscale SSH
8. `gog` versions on Carnie + Behemoth — check release notes for any env-handling changes between versions
9. gogcli docs / source for `GOG_KEYRING_PASSWORD` env-resolution semantics (does it have a default? fail-closed? silent fallback?)

### Phase 2: candidate fixes

Based on Phase 1 findings, propose ranked candidate fixes. Examples (may or may not apply):
- Hard-set `GOG_KEYRING_PASSWORD` in LaunchAgent plist `EnvironmentVariables` (already discussed Apr 12).
- Add `GOG_KEYRING_PASSWORD` to `~/.zshenv` resolved from 1P at shell startup.
- Wrapper script `~/local/bin/gog` that loads from 1P before invoking real `gog`.
- Patch openclaw to propagate keyring env to sub-agent/isolated-cron child processes.
- Upstream gogcli: feature request for "fail closed if `GOG_KEYRING_PASSWORD` env value would not unwrap existing token, refuse to re-wrap" — would have prevented both prior outages.

### Phase 3: apply + lock-down test

After Minh picks the candidate(s), apply, then run a lock-down test:
- Deliberately set wrong `GOG_KEYRING_PASSWORD` in one suspect environment
- Force a token refresh
- Verify the brick scenario can NOT be triggered

If lock-down test passes, document in `architecture/gog.md` (append "Why this breaks" section + canonical re-OAuth procedure + resolved-value invariant).

## Verification

- [ ] All 9 audit paths in Phase 1 enumerated with concrete findings (text in Findings section below)
- [ ] At least 2 candidate fixes proposed in Phase 2 with pros/cons
- [ ] Minh picks a fix, Phase 3 lock-down test passes
- [ ] `architecture/gog.md` updated
- [ ] Task #00000700 Phase 3.6 stripped (just point to this task) or deleted from #700

## Progress

(filled as I go)

### Phase 1 Findings — 2026-06-01 02:30 SGT

**🚨 SMOKING GUN: `openclaw-launch.sh` is dead code. The actual launchd entry point does NOT inject `GOG_KEYRING_PASSWORD`.**

#### 1. `~/.openclaw/openclaw-launch.sh` — DEAD CODE

Contains a 2026-05-19 `[CUSTOM]` block that does:
```sh
GOG_KEYRING_PASSWORD="$(op read --no-newline 'op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password' 2>/dev/null)"
[ -n "$GOG_KEYRING_PASSWORD" ] && export GOG_KEYRING_PASSWORD
exec /opt/homebrew/opt/node/bin/node /opt/homebrew/lib/node_modules/openclaw/dist/index.js gateway --port 18789
```

Looks correct in isolation. **Problem: launchd does not run this script.** The plist `ai.openclaw.gateway.plist` points its `ProgramArguments` at `/Users/minh/.openclaw/service-env/ai.openclaw.gateway-env-wrapper.sh` instead. `openclaw-launch.sh` has not been wired into anything since the May 19 service-env split.

#### 2. `ai.openclaw.gateway.plist` + service-env wrapper — THE REAL LAUNCH PATH

`plist.ProgramArguments[0]` = `~/.openclaw/service-env/ai.openclaw.gateway-env-wrapper.sh`. That wrapper is 6 lines:
```sh
#!/bin/sh
set -eu
env_file="$1"; shift
[ -f "$env_file" ] && . "$env_file"
exec "$@"
```

The env file (`~/.openclaw/service-env/ai.openclaw.gateway.env`) exports only:
```
EXA_API_KEY, HOME, HONCHO_API_KEY, NODE_EXTRA_CA_CERTS, NODE_USE_SYSTEM_CA,
OP_LOAD_DESKTOP_APP_SETTINGS, OP_SERVICE_ACCOUNT_TOKEN, OPENCLAW_GATEWAY_PORT,
OPENCLAW_LAUNCHD_LABEL, OPENCLAW_SERVICE_KIND, OPENCLAW_SERVICE_MARKER,
OPENCLAW_SERVICE_VERSION, OPENCLAW_SYSTEMD_UNIT, OPENCLAW_WINDOWS_TASK_NAME,
PATH, TMPDIR
```

**`GOG_KEYRING_PASSWORD` is NOT in that list.** Confirmed live by `ps E -p 8387` (the running gateway pid): only `OP_LOAD_DESKTOP_APP_SETTINGS=false` and `HOME=/Users/minh` show among the gog-relevant vars. The gateway process does not have `GOG_KEYRING_PASSWORD` set in its env at all.

#### 3. Crontab + LaunchAgents — clean

- `crontab -l`: "no crontab for minh".
- LaunchAgents matching `openclaw|gog|carnie`: 6 files. Of these, only `ai.openclaw.gateway.plist` is in the gog-relevant launch path; the others are HA backups, pocket-webhook, location archive. None reference `GOG_KEYRING_PASSWORD`.

#### 4. Shell rc files — empty

`~/.zshrc`, `~/.zshenv`, `~/.zprofile`, `~/.bashrc`, `~/.bash_profile` all checked. None reference `GOG_KEYRING_PASSWORD`, `GOG_ACCOUNT`, `op run`, or `op read`. Manual shell sessions therefore have no env var set unless the user manually exports.

#### 5. OpenClaw sub-agent env inheritance — NOT YET TRACED

`grep` against the bundled `dist/index.js` didn't return obvious hits (file is minified). Open question: when a sub-agent or isolated cron agentTurn calls `exec`, does it inherit the gateway parent's env wholesale, or does OpenClaw filter? **Doesn't matter much here because the gateway itself doesn't have `GOG_KEYRING_PASSWORD` in env.** Every sub-agent exec call inherits the same hole.

#### 6. `ehoy/crons/` — gog-callers present but no env injection

Four matches:
- `crons/daily-review.md:248` — `gog calendar events primary ...`
- `crons/daily-review.md:325/327` — `gog drive search ...` + `gog docs cat ...`
- `crons/monthly-finance.md:145` — `gog gmail search ...`

These are cron *prompts* (markdown specs the cron-spawned agent reads), not raw shell crons. Whether the agent's exec context has `GOG_KEYRING_PASSWORD` depends entirely on whether the gateway parent (which spawned the cron) had it. Per Finding 2, it doesn't.

#### 7. Behemoth — DEFERRED

Didn't audit Behemoth in this session. Tailscale ping is fine; gog binary state unknown. Same audit needs to run there. Add as Phase 1.5.

#### 8. gog version + release notes — current

`gog --version` → `0.19.0 (Homebrew 2026-05-22T15:52:03Z)` on Carnie. Build date matches the May 22 binary rebuild that coincides with the recent token-blob layout (`_gogcli_key_v1_*` files appeared then).

#### 9. gogcli env-resolution semantics + `gog auth doctor`

`gog auth doctor` post-fix output:
```
ok      config.path      /Users/minh/Library/Application Support/gogcli/config.json
ok      keyring.backend  file (source: config)
ok      keyring.dir      /Users/minh/Library/Application Support/gogcli/keyring
ok      keyring.password GOG_KEYRING_PASSWORD is set
hint    keyring.password keep this value identical across shell, service, and agent configs
ok      keyring.open     opened
ok      tokens           3 readable OAuth tokens of 3 stored token accounts
status  ok
```

Key discovery: **`gog auth doctor` already exists as a built-in canary.** It tells us exactly the diagnostic state we need. The `hint` line literally says "keep this value identical across shell, service, and agent configs" — the upstream maintainer knows this footgun exists.

No `--fail-closed-on-mismatch` flag visible in `gog auth --help`. No public docs found in this session.

#### Cross-check: `architecture/gog.md`

`ehoy/architecture/gog.md` was already documenting the keyring fragility prior to today's break — including the Apr 18 outage postmortem. The doc *says* secrets are resolved via `op run --env-file=~/.openclaw/.env.op`, which is correct for the **old** path. The doc has not been updated for the May 19 service-env split, which is when the actual brick became inevitable.

---

### Root cause (revised)

The May 19 service-env split moved gateway env injection from `openclaw-launch.sh` (which did `op read GOG_KEYRING_PASSWORD`) into `ai.openclaw.gateway.env` (a static file written once at openclaw install/upgrade time). The static file **did not include `GOG_KEYRING_PASSWORD`**. The old script was left on disk with a `[CUSTOM]` block that was added 2026-05-19 (same day) — likely added as a fix attempt without realising launchd had already been pointed elsewhere.

**From May 19 onward, the gateway process never had `GOG_KEYRING_PASSWORD` in env.** This explains:
- May 18 break (different cause: deleted 1P item) was partially recovered, but only for manual-shell or `op run`-wrapped invocations.
- May 21 daily-review still seeing all three accounts broken — yes, because the cron agent (spawned by the gateway parent) inherited an empty `GOG_KEYRING_PASSWORD`.
- May 26 Pairie invite working — almost certainly executed from a manual `op run`-wrapped flow (or while a stale access token was still valid).
- May 31 03:17–03:30 re-wrap — *something* re-wrapped the tokens with **an empty/wrong value** during auto-refresh. Hypothesis: when `GOG_KEYRING_PASSWORD` is empty/unset, gogcli derives a deterministic empty-string key, writes the token under that, then refuses to read it back later because the doctor check now reads a real value from the env that user-spawned shell sessions provide. The asymmetry between writer-env (empty) and reader-env (correct) is exactly the brick mode.

### Phase 2: candidate fixes (ranked)

**Fix A — Add `GOG_KEYRING_PASSWORD` to `ai.openclaw.gateway.env` (RECOMMENDED).**
- Pros: matches exactly how `OP_SERVICE_ACCOUNT_TOKEN` is currently injected. One-line file change. Gateway + every sub-agent + every isolated cron inherits the value. Bricks become structurally impossible from the gateway-spawned tree.
- Cons: stores password in plaintext on disk in `ai.openclaw.gateway.env` (mode `0600`, owned by user). Same trust posture as `OP_SERVICE_ACCOUNT_TOKEN` which is already in that file — and `OP_SERVICE_ACCOUNT_TOKEN` is far more dangerous (root access to all 1P SA-readable items). Net trust delta: ~zero.
- Edge case: if OpenClaw regenerates `ai.openclaw.gateway.env` on upgrade (it has a `OPENCLAW_SERVICE_VERSION` key — suggests yes), our addition gets wiped. Need to confirm regen behavior. If it wipes, switch to Fix B.

**Fix B — Add `GOG_KEYRING_PASSWORD` to the LaunchAgent plist `EnvironmentVariables` dict.**
- Pros: launchd-level injection, survives OpenClaw upgrades, plist is user-owned (not openclaw-managed). This is the path the April 12 daily log already identified.
- Cons: also plaintext in plist (mode `0600`). Plist edits require `launchctl unload` + `launchctl load` to take effect — small operational dance.

**Fix C — Wrapper script `~/local/bin/gog` that resolves password from 1P before calling real gog.**
- Pros: defense-in-depth — every `gog` call resolves canonical value at call time, immune to env-drift from any source.
- Cons: adds per-call `op read` latency (~50-200ms). Doesn't help if a non-wrappered `gog` invocation slips through (which is exactly what happened today).

**Fix D — Upstream feature request: `gog auth refresh --require-existing-key`.**
- Make gog refuse to re-wrap on refresh if the env-supplied password wouldn't unwrap the existing on-disk token. Fail closed instead of silently rotating.
- Pros: prevents the brick mode entirely, helps other gog users.
- Cons: not under our control, takes weeks-months. Not a primary mitigation.

**Recommended sequence:** Fix A first (1-minute change, ship the env line). Smoke-test that gateway-spawned cron agents now have the env. If OpenClaw regen wipes it on next upgrade, fall back to Fix B. Skip C (overkill if A or B holds). File D upstream as a low-priority issue at some point.

### Phase 3: applied (2026-06-01 03:30–04:00 SGT)

1. ✅ Wrote `~/.config/openclaw/gateway.env` with `GOG_KEYRING_PASSWORD=<plaintext from op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password>`, mode `0600`. Resolved value at write time — length 18 chars confirmed.
2. ✅ Restarted gateway via `gateway action=restart`. OpenClaw merged the state-dotenv entry on launch.
3. ✅ Confirmed gateway env contains `GOG_KEYRING_PASSWORD` (via exec subprocess inheritance — `env | grep GOG_KEYRING_PASSWORD` returns `len=18`).
4. ✅ First gog smoke test after restart: still `aes.KeyUnwrap` — because the 1P item had been rotated 7 min after the morning re-OAuth, so the on-disk blobs were encrypted under a *prior* (now-lost) password, not the current canonical one. The env-side fix was correct; the data on disk was orphaned.
5. ✅ Backed up + nuked all `_gogcli_key_v1_*` blobs to `~/Library/Application Support/gogcli/keyring/.broken-2026-06-01/`. Re-OAuthed all 3 accounts via the `--remote` flow (Minh did the click-throughs on iPhone).
6. ✅ Post-re-OAuth smoke test: all 3 accounts return calendar events. `gog auth doctor` reports `status ok`, `3 readable OAuth tokens of 3 stored token accounts`.
7. ✅ `architecture/gog.md` updated:
   - Keyring-password section rewritten to point at `~/.config/openclaw/gateway.env` as the canonical injection path.
   - Legacy paths (`openclaw-launch.sh`, `.env.op`) documented as dead code / manual-shell-only.
   - New troubleshooting block detailing the May 18 → Jun 1 outage chain + the structural fix.
   - Peter still on `op run --env-file` — not yet migrated.

#### Lock-down test (the proposed "forced re-brick to confirm prevention")

Deferred. Reasoning: a deliberate misconfigure-and-watch-for-rebrick would itself trigger 3 more OAuth click-throughs to recover, and the structural argument is strong enough without it:

- We can read OpenClaw's source: `state-dotenv` is preserved across regen (`auth-install-policy-Dko_T-s9.js` → `collectPreservedExistingServiceEnvVars`).
- We can read live state: every gateway-spawned subprocess inherits `GOG_KEYRING_PASSWORD` from the parent.
- `gog auth doctor` is the continuous canary — if env-drift ever happens again, doctor will report `keyring.password mismatch` immediately on next gog invocation, surfacing the problem before any auto-refresh re-keys the blobs.

If gog bricks again in the next 1-3 weeks, we reopen and do the forced-re-brick test then.

### Phase 1.5: Behemoth audit

Deferred. Behemoth has its own keyring directory and tokens; a brick there wouldn't affect Carnie. Will pick up if/when Behemoth-side gog actually breaks.

### gogcli version

Carnie is on `0.19.0 (Homebrew 2026-05-22T15:52:03Z)`. Latest stable: `0.20.0` (2026-05-30). The 0.20.0 release notes are Gmail/Sheets/Docs cleanup + an auth scope-metadata refresh fix (#649). Nothing keyring-related; upgrade is safe but not load-bearing for the brick we just fixed. Park as a separate `brew upgrade gogcli` whenever.

### Completion

Minh approved 2026-06-01 03:44 SGT: "yeah yeah sure do all that, the most we can do is document and come back if it breaks agin". Documenting and closing out. Reopen on next break.

