# architecture/hermes/

*Created 2026-05-25 during task #693 (OpenClaw → Hermes migration soak).*

> ⚠️ *Provisional directory.* This exists only because Lily (Hermes) is being soak-tested in parallel with Carnie (OpenClaw). Final disposition pending the Lily-vs-Carnie decision at the end of the 3-4 day soak (target decision date: ~2026-05-29).
>
> If we stay on Hermes: this dir becomes canonical, contents grow, and parts of `architecture/openclaw/` get archived to `architecture/openclaw/_archive/`.
>
> If we revert to OpenClaw: this dir gets archived in full to `architecture/hermes/_archive/` and the migration files in `~/.hermes/` get torn down per task #693's rollback plan.

## Current contents

- `1password-launchd.md` — full implementation doc for the `op run --env-file` launchd wrapper that injects 1Password-resolved secrets into Hermes at boot. Created 2026-05-25.
- `env.op.example` — template for `~/.hermes/.env.op`. Includes the gotcha about UUIDs-for-parens.

## What lives in `architecture/1password.md`

- *Canonical* 1Password reference for all of ehoy (both engines, cross-host)
- The "Secret Injection Flow — Hermes Agent (2026-05-25)" section is the *summary*; the implementation details live here in `1password-launchd.md`

## Cross-refs

- Parent task: `tasks/task-files/00000693-openclaw-to-hermes-migration.md`
- Migration target: `~/.hermes/` (vs OpenClaw's `~/.openclaw/`)
- OpenClaw-side equivalent docs: `architecture/openclaw/` (especially `shared-infra.md`, `migration-history.md`, `op-refs-2026-05-25.md`)

## Pending additions (only if Hermes wins the soak)

- `kanban.md` — task #693 P9, kanban + multi-profile coordination patterns
- `goals.md` — `/goal` slash command, Ralph loop semantics
- `profiles.md` — multi-profile lifecycle: create/clone/install/alias
- `memory-conventions.md` — Hermes's `memory` tool vs OpenClaw's MEMORY.md self-curation
- `tailscale.md` — confirmation that SSH-over-tailnet just works under Hermes' terminal tool, no special config
- `cron-port.md` — Hermes cron pattern (cron list snapshot + retarget)
- `homeassistant.md` — `tools/homeassistant_tool.py` + `gateway/platforms/homeassistant.py` setup if we lean into HA
