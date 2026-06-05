# Hermes Agent — 1Password launchd wrapper

*Created 2026-05-25 (task #693 P9). Last verified: 2026-05-25.*

> Cross-ref: `architecture/1password.md` — canonical 1Password reference for all of ehoy. This file is Hermes-specific implementation; that file is cross-engine policy.


Hermes ships no first-party `op://` URI resolution at gateway startup. This doc captures the wrapper we hand-rolled to match OpenClaw's secrets-at-rest posture.

## What it does

When the Mac boots (or `launchctl bootstrap` runs), launchd starts a wrapper that:

1. Sources a small bootstrap env file (provides `OP_SERVICE_ACCOUNT_TOKEN`, `PATH`, `HOME`, `OP_LOAD_DESKTOP_APP_SETTINGS=false`, `SLACK_ALLOWED_USERS`).
2. Execs `op run --env-file=~/.hermes/.env.op -- /opt/homebrew/bin/hermes gateway run`.
3. `op run` resolves all `op://` URIs in `.env.op`, exports them into the child env, then execs Hermes.
4. Hermes starts with all 7 bootstrap secrets (Anthropic, HUD×2, Honcho, Slack×3, gateway auth) live in process env — never touched plaintext disk.

## Files (B-strict pattern, only bootstrap-essential secrets)

| Path | Purpose | Mode |
|------|---------|------|
| `~/Library/LaunchAgents/ai.minh.hermes-lily.plist` | launchd job descriptor (Label: `ai.minh.hermes-lily`) | 600 |
| `~/.hermes/service-env/ai.hermes.gateway-env-wrapper.sh` | wrapper: source bootstrap, pre-flight op check, exec `op run` | 700 |
| `~/.hermes/service-env/ai.hermes.gateway.env` | bootstrap env (SA token + literals) | 600 |
| `~/.hermes/.env.op` | op:// URIs only — no real values | 600 |
| `~/.hermes/.env` | residual plaintext (SA token + non-secret SLACK_ALLOWED_USERS only) | 600 |

*Label `ai.minh.hermes-lily`, NOT `ai.hermes.gateway`.* Hermes' built-in `hermes gateway install / start / restart` commands silently overwrite any plist named `ai.hermes.gateway.plist` whenever they think the definition is "stale" (which happens any time the installed plist's normalized text doesn't match Hermes' built-in template). Using a distinct Label/path means Hermes can't touch our plist file — the only protection layer that matters.

*Note on `hermes gateway start/stop/restart`*: do NOT use these for service management. They target the wrong Label and will create a parallel `ai.hermes.gateway` service that conflicts on Slack. Use the `launchctl` commands below instead. (`hermes gateway status` is safe — read-only.)

We initially built a shim at `~/.local/bin/hermes` to redirect the default commands transparently. Decided 2026-05-25 22:35 SGT that this was over-engineering: it only helped in interactive shells (PATH doesn't propagate to agent tool calls), and added cognitive complexity worse than the cost of remembering one launchctl command. **The Label divergence alone is sufficient protection** — Hermes physically cannot overwrite a differently-named plist. If anyone accidentally hits `hermes gateway start`, recovery is the one-liner below. See task #00000702 for the planned simplification to a cleaner upstream solution.

## Lifecycle commands

Use `launchctl` directly for everything except `status`:

```bash
# Start at user-login (one-time install)
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/ai.minh.hermes-lily.plist

# Restart (kill + auto-respawn via KeepAlive)
launchctl kickstart -k gui/$(id -u)/ai.minh.hermes-lily

# Stop / uninstall
launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/ai.minh.hermes-lily.plist

# Inspect (state, pid, last exit code, full env)
launchctl print gui/$(id -u)/ai.minh.hermes-lily

# Status — safe to use the Hermes default; it's read-only
hermes gateway status
```

Add a shell alias if you find yourself typing `launchctl kickstart -k gui/$(id -u)/ai.minh.hermes-lily` often:

```sh
# in ~/.zshrc:
alias hermes-restart='launchctl kickstart -k gui/$(id -u)/ai.minh.hermes-lily'
alias hermes-stop='launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/ai.minh.hermes-lily.plist'
alias hermes-start='launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/ai.minh.hermes-lily.plist'
```

### Files at a glance (4 files, no shim)

| File | Purpose | Mode |
|------|---------|------|
| `~/Library/LaunchAgents/ai.minh.hermes-lily.plist` | launchd job descriptor | 600 |
| `~/.hermes/service-env/ai.hermes.gateway-env-wrapper.sh` | Wrapper that sources bootstrap + pre-flight + execs `op run` | 700 |
| `~/.hermes/service-env/ai.hermes.gateway.env` | Bootstrap env (SA token + literals only) | 600 |
| `~/.hermes/.env.op` | `op://` URIs only (no real values) | 600 |
| `~/.hermes/.env` | Residual plaintext: SA token + non-secret SLACK_ALLOWED_USERS only | 600 |

## Hermes-collision recovery (if anyone runs `hermes gateway start/restart/install`)

If someone (a future-Carnie/Lily, future-Minh, etc.) runs the default Hermes service commands:

1. Hermes creates `~/Library/LaunchAgents/ai.hermes.gateway.plist` (different file, different Label)
2. Bootstraps that service alongside ours
3. Both services try to authenticate as @lily-the-lictor on Slack (`--replace` arg = last-writer-wins ping-pong)

Recovery (one-liner):
```bash
launchctl bootout gui/$(id -u)/ai.hermes.gateway 2>/dev/null; rm -f ~/Library/LaunchAgents/ai.hermes.gateway.plist
```

Our `ai.minh.hermes-lily` service is untouched; cleanup is just the parallel plist.

## Logs

- `~/Library/Logs/hermes/gateway.log` — launchd stdout (wrapper + op run stderr)
- `~/Library/Logs/hermes/gateway.err.log` — launchd stderr
- `~/.hermes/logs/gateway.log` — Hermes internal log (auth, sessions, kanban dispatcher)
- `~/.hermes/logs/agent.log` — per-turn agent log (model calls, tool dispatch, errors)

## Gotchas / lessons learned during initial setup

### `op://` URIs reject parentheses
Hermes' Slack token items in 1Password are titled "Lily Slack Bot Token (xoxb)" — the parens make `op` 400 with "invalid character in secret reference". *Fix:* use item UUIDs instead of titles for any item with parens or other special chars. Vault names without special chars still work.

### `OP_LOAD_DESKTOP_APP_SETTINGS=false` is mandatory
Without this, `op` 2.34+ hangs forever calling into the desktop app at first use from a non-interactive launchd context. Documented in `architecture/1password.md` as a recurrence (2026-04-20).

### `op run` does NOT deadlock under Hermes' startup
OpenClaw had a `Mach bootstrap` deadlock that forced it to pre-resolve secrets at install-time (its `service-env` feature writes plaintext to disk). For Hermes, `op run --env-file` works cleanly under launchd — proven 2026-05-25 by manual test + launchd boot + auto-respawn-after-SIGKILL test.

### `hermes gateway start` silently overwrites the installed plist
*This was the fragility that made us rename our service to a non-Hermes label.* The Hermes CLI runs `refresh_launchd_plist_if_needed()` on every `gateway start / restart / install`. It does a normalized text-compare of the installed plist vs its built-in template and overwrites if they differ. Our op-wrapper plist necessarily differs (different `ProgramArguments`), so any `hermes gateway start` would silently destroy the wrapper config. Resolved by using Label `ai.minh.hermes-lily` (distinct from Hermes' `ai.hermes.gateway`).

### `ps eww` truncates env in shell pipelines
When verifying that the launchd-spawned hermes process has all expected env vars, beware that `ps eww | grep` may produce incomplete output due to line length. Pipe through `tr ' ' '\n'` first to one-var-per-line.

### Hermes' built-in `hermes gateway install` writes a different plist shape
The CLI command tries to generate its own plist if you use it; our custom plist works correctly but `hermes gateway status` will warn "Service definition is stale relative to the current Hermes install". This warning is cosmetic — ignore unless `hermes update` materially changes the install layout.

### `KeepAlive: { SuccessfulExit: false }` (NOT plain `true`)
*Critical correctness detail.* If you use `KeepAlive: true`, launchd respawns the service on **every** exit — including the clean exits from `launchctl bootout` or graceful shutdown. The dict form `{ SuccessfulExit: false }` (the Hermes built-in pattern) restarts on crash/error exits only, so manual stops actually stop. We hit this exact bug during initial setup: `launchctl bootout` appeared to succeed but the service immediately respawned because of `KeepAlive: true`.

## Pattern variants (for future)

- **B-strict** (current): only the minimum bootstrap secrets in `.env.op`. Operationally-resolved secrets (IBKR, GitHub PEM, etc.) stay `op://` and get read on demand via the 1password-sa skill.
- **B-flat**: include everything in `.env.op` so all op-resolution happens at gateway start. Lower mid-turn latency, larger at-rest secret footprint, more boot work.

## Open follow-ups (task #693)

- Consider filing an upstream issue at NousResearch/hermes-agent for a built-in `hermes gateway install --use-1password ~/.hermes/.env.op` flag. Existing roadmap item #3629 is the encrypted-keystore alternative, but `op run` integration is a strictly additive feature.
- Decide B-strict vs B-flat after a few days of soak — measure mid-turn `op read` latency, see if it's worth the at-rest cost to pre-resolve.
- Document the same pattern for Peter-bot if Peter migrates to Hermes.
