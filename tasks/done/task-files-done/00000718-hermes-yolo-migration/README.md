# Task #718: Hermes YOLO Migration (Part-by-Part)

## Source

Created: 2026-06-01 09:50 SGT
Triggered by: Minh in Slack #main (msg ts `1780278612.654479`)
Originator: "already, let's yolo try the migration. create new task for this, go part by part"

## Slack Thread

- Trigger msg: <https://menhguin.slack.com/archives/C08HLS8N831/p1780278612654479>
- Referenced thread A: <https://menhguin.slack.com/archives/C08HLS8N831/p1779740060028229?thread_ts=1779477946.197479>
- Referenced thread B: <https://menhguin.slack.com/archives/C08HLS8N831/p1779651387775009>

## Relation to existing tasks

- #693 = the *original* OpenClaw → Hermes migration task — research, decision matrix, soak plan, rollback. Mostly complete in research/soak phases.
- #700 = skills/plugins parity export.
- **#718 (this task)** = the actual switch attempt. Bounded part-by-part execution. Outcome: either we end the day with Carnie running on Hermes (Slack token swapped), or we've documented exactly why we paused, with a clean rollback.

## Phases (Minh's spec)

### P1 — Thread review (this turn, ~10 min)

Read both linked threads end-to-end, pull out:
- Outstanding decisions still pending
- Open questions/blockers Minh raised
- "We deferred X until migration day" entries
- Anything contradicting current understanding in #693

**Output:** *Thread Recap* section below.

### P2 — Config diff against OpenClaw (this turn, ~15 min)

Scan past-7-days changes in `~/.openclaw/openclaw.json` (and any related config we own — gateway, Slack channel config, model providers, subagents).

Flag every change that should port to Hermes' `~/.hermes/config.yaml`. Minh explicitly called out:
- Subagent timeout 30min → 2h (already at `agents.defaults.subagents.runTimeoutSeconds: 7200`).
- *Slack configs in `architecture/slack.md`* — they should land in Hermes equivalently.

**Output:** *Config Diff* section below with `[PORT] / [SKIP] / [HERMES-NATIVE]` tags per item.

### P3 — Lily's Hermes workspace alignment (~30 min)

Constraint: Lily's *workspace* (the agent-facing files) should be roughly equivalent to Carnie's — modulo Hermes-specific shims (the 1Password launchd injection, file-mode-600 secrets layout).

Action:
- `diff -r ~/.openclaw/workspace ~/.hermes/workspace` (or whatever Hermes' canonical workspace path is) and mirror missing files.
- Skip: OpenClaw-specific runtime files (`.openclaw/`, `.clawhub/`, `gateway.lock`-class artifacts).
- Preserve: Hermes-specific files (1Password launchd plist, `~/.hermes/.env.op` layout).

**Output:** *Workspace Diff* section + commit log.

### P4 — Session history migration design (~45 min)

Outstanding from #693 P2 — Minh wants this resolved before the switch:
> "i still wanna figure out session history migration esp w both text and files like images"

Investigate:
- OpenClaw's session JSONL schema (text + image attachments)
- Hermes' session storage (SQLite/FTS5 per #693 notes)
- Status of upstream PR #4120 (`--include-sessions`)
- Whether a custom importer is feasible in <2h, or whether we accept loss + Honcho-only continuity

**Output:** *Session Migration Plan* section + recommendation (build importer | use Honcho-only | nudge PR).

### P5 — The actual switch (~30 min, only if P1-P4 land clean)

Minh's words: "then we'll just try a full migration from openclaw to hermes ... we might do this by swapping your slack token from openclaw to hermes, but that's at the end ig."

Mechanics:
1. Snapshot OpenClaw state (config, crons, recent sessions) — already partially done in #693 P0.
2. Disable OpenClaw Slack channel in `~/.openclaw/openclaw.json` (or stop the gateway entirely).
3. Move `xoxb`/`xapp`/`xoxp` tokens into `~/.hermes/.env` (resolved via 1Password).
4. Restart Hermes — verify it now picks up Carnie's identity in Slack #main.
5. Smoke test: round-trip message + cron fire + 1Password resolve + subagent spawn.

**Output:** Either "switch landed, Carnie-on-Hermes is the new normal" or detailed rollback.

## Verification (per phase)

| Phase | Verification |
|-------|---|
| P1 | Recap covers both threads, calls out at least 3 outstanding items each |
| P2 | Config diff has tagged every config change; Slack-config notes mapped to Hermes equivalents |
| P3 | `diff -r` between workspaces shows only intentional divergences |
| P4 | Concrete recommendation written (importer / Honcho-only / PR) + 1-sentence justification |
| P5 | (success path) Slack #main reply from Carnie comes from the Hermes gateway, confirmed via `ps`/logs |

## Progress

### 2026-06-01 09:55 SGT
**Started:** Reading threads + config snapshot in parallel.
