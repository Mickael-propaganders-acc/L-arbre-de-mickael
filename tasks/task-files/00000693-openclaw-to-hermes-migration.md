# Task #693: OpenClaw → Hermes Agent Migration

## Source

Created: 2026-05-23 03:25 SGT
Triggered by: Minh in Slack #main thread 1779477946.197479
Originator: Minh ("today's the dayyyy. we're planning on migrating to hermes agent!")

## Background

We've circled the Hermes migration since March. Key prior decisions/findings (Honcho-recoverable, threads on 2026-03-22, 2026-03-30, 2026-05-08, 2026-05-19):

- `hermes claw migrate` imports: SOUL.md, MEMORY.md, USER.md, skills, command allowlist, messaging configs, API keys, TTS assets, AGENTS.md.
- **Does NOT** import session JSONL history. PR #4120 (`--include-sessions`) has been open + unreviewed since 2026-03-31. Tracking: issue #7847 also lists cron jobs, multi-agent setups, gateway config as unfinished bits.
- **USER.md hard limit in Hermes: 1,375 chars (~500 tokens).** Hermes manages it as a constrained memory store via the `memory` tool. Our current USER.md (~20KB) cannot port directly.
- 1Password skill exists in Hermes optional-skills — functionally identical to ours. `OP_SERVICE_ACCOUNT_TOKEN` flow same. Migration = move env var from `~/.openclaw/.env.op` to `~/.hermes/.env`.
- Tailscale is OS-level, unaffected.
- Honcho can plausibly port — needs verification (multi-peer plugin patch is local, may need re-application).
- Hermes is one-host single-machine. Behemoth/peter-mac coordination via shared `ehoy` git repo should still work.
- Hermes kanban *might* coexist with OpenClaw on same host — port conflict risk noted 2026-05-19.

## Goal

Migrate Carnie from OpenClaw to Hermes Agent on the Mac mini host. Stabilize. Preserve as much continuity (memory, skills, integrations, channels) as possible. Accept session JSONL history loss OR write a custom importer.

## Out of Scope (for today)

- Peter (HUD) — Peter migrates separately, on a different schedule.
- Behemoth — stays on whatever it currently runs.
- Hermes kanban adoption — explicitly P9, after stabilization.
- Profile-scoped memory restructuring — P9.
- Any first-party PRs upstream — P9.

## Phasing

### P0 — Backup (15 min)

Before touching anything in Hermes.

- [ ] `tar -czf ~/openclaw-backup-$(date +%Y%m%d-%H%M).tar.gz ~/.openclaw/`
- [ ] Push backup tar to ehoy-data via `scp` or local copy
- [ ] `cd ~/local/ehoy && git status` — commit + push any uncommitted work
- [ ] Verify Honcho snapshot is current (`ehoy-data/processed/honcho/` last sync timestamp)
- [ ] Snapshot all crons + LaunchAgents → `architecture/snapshots/`
- [ ] List all running OpenClaw processes (`launchctl list | grep openclaw`)

**Test:** Unpack the tar into a temp dir, confirm file count matches `~/.openclaw/`. Confirm last Honcho sync timestamp ≤ 24h.

### P1 — Doc + gap audit (30-45 min)

- [ ] Read Hermes Agent docs end-to-end (install, migrate, config, skills, sessions, scheduling, networking)
- [ ] Cross-check our current setup features (cron, OpenClaw nodes, gateway, Honcho plugin, browser-automation, Tailscale, multi-host) against Hermes equivalents
- [ ] Write gap list to this task file with per-gap mitigation (Hermes feature / workaround / accept loss / file upstream)

**Test:** Gap list exists below in this file. Each gap has a status: `equivalent | workaround | accept-loss | upstream`.

### P2 — Session + USER.md strategy decisions (need Minh)

Two upfront calls before `hermes claw migrate`:

**Sessions:**
- (a) Accept loss, rely on Honcho for cross-session continuity
- (b) Write custom JSONL → Hermes SQLite/FTS5 importer (~1-2hr)
- (c) Nudge PR #4120 across the line ourselves first (uncertain timeline)

**USER.md (1,375 char limit) — RESOLVED 2026-05-23 via source audit:**

Ground-truth from `hermes-agent` source (full report `/tmp/hermes-research/findings.md`):
- Cap is a **soft config key**, not hardcoded. `memory.user_char_limit` in `~/.hermes/config.yaml`. Default 1375. Override to whatever. (`hermes_cli/config.py:1195`, `tools/memory_tool.py:118`)
- **Reads are uncapped.** A hand-edited 50KB USER.md loads in full and injects in full. The cap is only enforced on the agent's `memory(action=add|replace)` calls. (`tools/memory_tool.py:412-432` reads; `225-264, 288-316` writes)
- AGENTS.md is **also capped** at 20k chars with head/tail truncation — NOT uncapped as I'd assumed. (`agent/prompt_builder.py:833-835`, `1301-1311`)
- `hermes claw migrate` parses USER.md into entries and packs ≤ cap; overflow goes to `<output_dir>/user_profile_overflow.txt`. Reads `user_char_limit` from target config at runtime, so raising the cap before migrate just works. (`openclaw_to_hermes.py:528-560, 771, 1099-1106`)

**Decision:** raise `memory.user_char_limit: 60000` in `~/.hermes/config.yaml` *before* `hermes claw migrate`. As belt-and-suspenders, after migrate `cp /Users/minh/.openclaw/workspace/USER.md ~/.hermes/memories/USER.md` to guarantee bit-identical content. The agent's `memory` tool still works (just operating against a 60k budget instead of 1.3k).

**Test:** Both decisions logged with rationale in this file before P3 starts.

### P3 — Run `hermes claw migrate` (10 min + verification)

- [ ] Install Hermes (`brew` / npm / curl — TBD from docs)
- [ ] Dry-run if available
- [ ] Run migrate
- [ ] Verify each migrated artifact: SOUL.md, USER.md (within 1,375 chars), MEMORY.md, skills, messaging configs, API keys, TTS, AGENTS.md
- [ ] Move `OP_SERVICE_ACCOUNT_TOKEN` from `~/.openclaw/.env.op` → `~/.hermes/.env`

**Test:**
- `diff -r ~/.openclaw/skills ~/.hermes/skills` (or equivalent — accept divergence where Hermes restructures)
- `wc -c ~/.hermes/memories/USER.md` ≤ 1,375
- API keys resolvable via `op read` after Hermes startup

### P4 — Basic text loop (smoke)

- [ ] Start Hermes gateway
- [ ] Send "ping" in Slack #main
- [ ] Carnie (now on Hermes) replies

**Test:** Round-trip < 30s, no errors in `~/.hermes/logs/`.

### P5 — Plugin / integration re-validation

One at a time, each with a canonical smoke test:

| Plugin | Smoke test | Status |
|--------|-----------|--------|
| 1Password | `op read op://Personal/test/credential` (Minh explicit ask) | |
| HUD inference gateway | Make a model call via HUD route (Minh explicit ask) — see `architecture/hud-inference.md` for config | |
| Honcho | "What's my name?" → user memory injection visible | |
| gog (Gmail/Cal) | "What's on my calendar today?" | |
| Beeper | "Read last 3 Telegram msgs from X" | |
| Pocket AI | List meeting recordings since yesterday | |
| Browser automation | Open a tab, take a snapshot | |
| IBKR | Pull current portfolio | |
| Oura | Latest readiness score | |
| Slack | Send + react to msg in test channel | |

**Test:** All rows pass OR have a documented workaround.

### P5.5 — architecture/ folder regression sweep (Minh explicit ask, 2026-05-23 20:39 SGT)

Most docs/scripts in `architecture/` are agent-agnostic, but some reference `~/.openclaw/` paths, OpenClaw CLI commands, or assume specific tool surfaces. Walk every file in `architecture/`, verify what it claims still works under Hermes.

- [ ] List every file in `architecture/` and `architecture/openclaw/` — mark each as: agent-agnostic | needs-port | obsolete-on-hermes | architecture/hermes-needed
- [ ] For each `needs-port`: identify the equivalent Hermes path/command, update the doc OR add a parenthetical note. Example: `~/.openclaw/.env.op` → `~/.hermes/.env`; `openclaw gateway restart` → `hermes gateway restart`.
- [ ] For each `obsolete-on-hermes`: archive to `architecture/openclaw/_archive/` with date stamp, don't delete (preserves history per Chesterton's Fence)
- [ ] For each `architecture/hermes-needed`: spin off a stub doc in `architecture/hermes/` and link from the navigation table in `TOOLS.md`
- [ ] Re-test: do a sample run of any *executable* instruction in each doc (e.g. `op read ...`, `openclaw doctor` equivalent, `tailscale ping`) and verify behavior matches doc claims under Hermes
- [ ] Update `TOOLS.md` navigation table with any path changes

**Test:** A fresh agent reading any `architecture/` doc can execute its instructions on a Hermes-Carnie host without surprises. Coverage matrix posted in this task file.

### P6 — Cron + schedules (Minh explicit ask reinforced 2026-05-23 20:39 SGT)

Hermes scheduling is incomplete per issue #7847. Likely lossy.

- [ ] Enumerate current OpenClaw crons (`openclaw cron list`)
- [ ] For each: port to Hermes equivalent (`hermes cron create`), or to a Mac `launchd` job that calls Hermes, or document as deferred
- [ ] **Sweep `scripts/` directory too** — most scripts/crons are modular and agent-agnostic, but some (e.g. anything calling `openclaw cron`, `openclaw plugins`, hardcoding `~/.openclaw/`) need porting
- [ ] Re-create: daily review, heartbeat, reminders, daily Oura archive, weekly claudesday, knowledgeC archives, HA snapshots
- [ ] Cross-check with `architecture/custom-scripts-and-crons.md` — every entry should be ported or explicitly deferred

**Test:** Each ported cron fires once on manual trigger and delivers to expected channel. `architecture/custom-scripts-and-crons.md` updated to reflect Hermes ports.

### P6 — Cron + schedules

Hermes scheduling is incomplete per issue #7847. Likely lossy.

- [ ] Enumerate current OpenClaw crons (`openclaw cron list`)
- [ ] For each: port to Hermes equivalent, or to a Mac `launchd` job that calls Hermes, or document as deferred
- [ ] Re-create: daily review, heartbeat, reminders, daily Oura archive

**Test:** Each ported cron fires once on manual trigger and delivers to expected channel.

### P7 — Node coordination

- [ ] Edit a test file from peter-mac, push to ehoy
- [ ] Verify Carnie (Hermes) sees the change on next session
- [ ] Verify Tailscale connectivity still functional from Hermes side
- [ ] Verify Behemoth → Carnie task handoff via `tasks/todo.csv` still works

**Test:** Cross-host file roundtrip succeeds.

### P8 — Stabilization soak (48h)

- [ ] Run as normal for 48h
- [ ] Log every issue to this file under "Issues during soak"
- [ ] Fix in-place where easy; file upstream where not; document workarounds

**Test:** End of 48h, no P0 incidents (Carnie unresponsive, crons silent, memory lost). P1 incidents documented.

### P9 — Out of scope (later)

- Hermes kanban migration
- Profile-scoped memory restructuring
- Custom session importer (if we picked option (a) in P2)
- Upstream PRs (#4120 session migration, kanban features, etc.)

## Open Questions for Minh

1. **Sessions strategy** — RESOLVED 2026-05-23 20:55 SGT via subagent investigation. **Strategy: (c) nudge → (b) fallback fork-the-PR.** PR #4120 (NousResearch/hermes-agent) is 229 lines, schema mapping solved, author tested against real OpenClaw data (4 sessions / 74 messages / 2 orphans). But PR is stalled: open since 2026-03-31, last touched 2026-05-09, zero comments, failing tests. Action plan: (1) post a comment on PR #4120 asking maintainers if they intend to merge (cheap signal); (2) in parallel, fork the PR's `migrate_sessions()` standalone — lift the function, point at `~/.openclaw/agents/main/sessions/` + `~/.hermes/state.db`, run it. **Estimate: 1-2hr.** Doesn't block P3-P9; can land any time pre or post-soak. Hermes session schema verified at `website/docs/developer-guide/session-storage.md` (v11): `sessions` + `messages` tables, FTS5 inline + trigram, WAL mode, all OpenClaw JSONL fields map cleanly. **Do NOT (a) accept loss** — raw JSONLs are higher-bandwidth than Honcho summaries, retrieval regression unacceptable.
2. **USER.md compression** — RESOLVED in P2 above (raise cap to 60k, post-migrate cp). No compression needed.
3. **Parallel run window** — RESOLVED 2026-05-23 20:39 SGT. Minh wants both running for troubleshooting. Three flavors evaluated:
   - **(a) Same mac mini, both gateways live.** Risk: port conflicts (Hermes kanban port collision noted 2026-05-19), Slack bot duplication, credential contention. Risky.
   - **(b) Hermes on mac mini, OpenClaw relocated to VPS or Behemoth.** Cleaner separation; OpenClaw on secondary host remains a callable backend for the nodes-RPC gap (camera/photos/notifications). Trade-off: VPS is e2-micro (capacity concern); Behemoth not always-on enough for prod. Best for *post-soak* if nodes-RPC turns out painful.
   - **(c) Hermes-on-mac-mini, OpenClaw kept installed-but-stopped on same mac mini with one-command revert.** Not truly parallel; fast-revertable. Matches the existing rollback plan.
   **Recommendation:** (c) for the 48h soak, with the option to flip to (b) post-soak if nodes-RPC bites hard. (a) is dropped for risk.
4. **Migration host** — Mac mini (carnie's primary, always-on, all integrations wired) — confirming this is the target?
5. **Slack channel for migration log** — fold into #main thread 1779477946.197479, or split to its own thread?
8. **Multi-agent Honcho strategy during soak** — RESOLVED 2026-05-23 20:55 SGT via subagent investigation. **Use same Honcho workspace + same owner peer + different agent peers.** Hermes profiles are first-class (`hermes profile create`, `~/.hermes/profiles/<name>/`), and Honcho host-key resolution maps onto them: `HERMES_HONCHO_HOST` env > active profile (`hermes.<name>`) > fallback `hermes`. The plugin README explicitly documents the "Multi-Profile Pattern" — multiple Hermes profiles sharing one workspace with separate AI identities. **Concrete config:** Hermes `honcho.json` set `workspace: "openclaw"`, `peerName: "owner"` (or whatever the current canonical owner peer name is — verify in P0 backup), `aiPeer: "carnie-hermes"`. Then OpenClaw `carnie` peer and Hermes `carnie-hermes` peer both observe the same owner peer; owner-side derivation continues uninterrupted; AI-side cards stay separate per agent. **Failure modes to avoid:** (i) different workspace = Hermes starts cold, total loss of accumulated owner representation; (ii) no `peerName` set = defaults to a new machine-generated peer = catastrophic loss; (iii) group-chat attribution gap — Hermes Honcho plugin is single-peer (no multi-peer attribution patch), so during soak route group-chat-heavy platforms to OpenClaw side and keep Hermes side on 1:1 / `#main` channels until we have a fix.
6. **Honcho deriver status pre-migration** — RESOLVED 2026-05-23 ~20:35 SGT via subagent investigation. Ingest is sync and complete; derivation is stuck (workspace `openclaw`: 6,391 pending / 0 in_progress / 19 completed since last cleanup — `in_progress=0` for 3+ minutes straight). Root cause = plastic-labs/honcho PR #703 (open since 2026-05-20): `feat(deriver): add stale batch timeout to prevent indefinite queue stall`. Symptom match exact. Carnie confirmed on PR #703 comment: **migration NOT blocked** — `add_messages` is sync, derivation backlog catches up retroactively once upstream patch lands. Hosted Honcho (`api.honcho.dev`) so no local patch path; just wait for merge. Action: monitor PR #703; proceed with P3 when ready.
7. **Tailscale / multi-node parity** — RESOLVED 2026-05-23 ~20:35 SGT via subagent source audit. **Significant gap.** Hermes acknowledges Tailscale only as a network-layer transport (SECURITY.md mentions, CGNAT range handling in `agent/model_metadata.py` + `tools/url_safety.py`). Six terminal backends exist (`local | docker | modal | vercel_sandbox` + Singularity/Daytona/SSH) but SSH backend is just shell-over-SSH to a single `TERMINAL_SSH_HOST` — no node abstraction, no pairing, no registry, no RPC. The ONLY "node" abstraction in the codebase is plugin-scoped: `plugins/google_meet/node/` has a gateway↔node WebSocket RPC with token auth, but its protocol is hardcoded to 6 Meet-specific methods (`start_bot`, `stop`, `status`, `transcript`, `say`, `ping`). NO `camera_snap` / `screen_record` / `photos_latest` / `notifications_action` / `invoke` equivalents anywhere. Mitigation paths: (a) SSH terminal backend pointed at Tailscale hostnames for shell execution only; (b) fork the `google_meet/node` pattern for each capability we need; (c) keep OpenClaw alive on secondary nodes as a callable backend even post-migration. (c) is probably the pragmatic move for soak. Gap-list table updated below.

## Gap List (filled in P1)

_To be populated during P1 doc audit._

| Area | OpenClaw has | Hermes equivalent | Mitigation |
|------|--------------|------------------|------------|
| Sessions JSONL | yes, `~/.openclaw/agents/main/sessions/` | no import path | P2 decision |
| USER.md size | unlimited | 1,375 char hard limit | P2 decision |
| Cron | full scheduler | incomplete | P6 port to launchd or defer |
| OpenClaw nodes (Tailscale) | yes (camera/screen/photos/notifications/invoke RPC across tailnet) | none — only `plugins/google_meet/node/` WebSocket RPC with hardcoded 6-method protocol, Meet-only | SSH backend works against tailscale hostnames for shell-only; for capability RPC either (a) fork google_meet/node pattern per-capability or (b) keep OpenClaw alive on secondary nodes (Behemoth, peter-mac, VPS) as a callable backend post-migration. Path (b) preferred for soak window. Path (a) is a candidate upstream PR direction. |
| Honcho plugin | yes (multi-peer merged upstream in OpenClaw-Honcho v1.5.0) | yes (single-peer only) | additive to USER.md, no override. Cards/conclusions carry via shared workspace+peer name. Multi-peer group-chat attribution does NOT carry — Hermes plugin is single-user-peer (`plugins/memory/honcho/session.py:33-36, 320-323`). Group-chat attribution would need new Hermes PR. |
| 1Password skill | bundled | optional-skill | install in P5 |
| TTS (sag) | yes | unknown | verify in P5 |
| Multi-channel routing | yes | yes (verify) | smoke test in P5 |

## Issues during soak (P8)

_To be populated during P8._

## Rollback Plan

If migration goes sideways and we need to revert:

1. Stop Hermes gateway (`hermes gateway stop` or kill PID)
2. Restart OpenClaw gateway (`openclaw gateway restart`)
3. If files are corrupt, restore from P0 tar: `tar -xzf ~/openclaw-backup-YYYYMMDD-HHMM.tar.gz -C /`
4. Notify Minh in Slack #main thread

This rollback works as long as we haven't run `hermes claw cleanup`. The migrator itself is non-destructive — it does NOT touch `~/.openclaw/`. The cleanup command (separate from migrate, opt-in only) renames `~/.openclaw/` → `~/.openclaw.pre-migration` and breaks the OpenClaw install. **Do NOT run `hermes claw cleanup` until P9 soak completes successfully.**

## Bot-token swap safety (verified against hermes-agent source)

`hermes claw migrate` has two built-in guards (see `hermes_cli/claw.py`):

1. **`_warn_if_openclaw_running()`** — scans for running OpenClaw via systemctl/launchctl/process scan. If detected, prompts: *"Telegram, Discord, and Slack only allow one active connection per bot token. Migrating while OpenClaw is running causes both to fight for the same token... Continue anyway? [y/N]"*. Defaults N. Auto-cancels migration.
2. **`_warn_if_gateway_running()`** — checks for a *Hermes* gateway already polling connected platforms via `gateway/status.py`. Same prompt pattern, prevents 409 token contention.

The migrator itself never starts/stops gateways. Operator must explicitly run `openclaw gateway stop` before P3 migrate (or accept the warning and proceed). The intended swap flow:

1. P0-P2 setup (OpenClaw still running, no impact)
2. P3 migrate — stop OpenClaw first OR accept the running-warning to do dry-run only
3. P4-P7 validate Hermes in TUI mode (messaging adapters disabled in Hermes config, OpenClaw can stay running)
4. **P8 actual swap (atomic from messaging-platform POV):**
   - `openclaw gateway stop` — Slack/Telegram disconnect from OpenClaw side
   - Verify Hermes has same bot tokens in `~/.hermes/.env`
   - `hermes gateway start` — platforms reconnect to Hermes
   - Total Slack/Telegram downtime: ~5-30 seconds during reconnect
   - If anything wrong: `hermes gateway stop && openclaw gateway restart` — instant revert

## Verification / Done-when

- All P0-P7 checkboxes ticked
- P5 smoke test table all green or workarounds documented
- P8 48h soak completed with no P0 incidents
- Architecture docs updated to point at Hermes instead of OpenClaw where relevant (`architecture/openclaw/*` → `architecture/hermes/*` or merged)

## Notes

- Track upstream issues we're affected by: #7847, #4120, others surfaced during P1
- Consider sending small PRs upstream for gaps we fix locally — Hermes team is responsive per March threads
- If P2 picks (b) custom importer, that's a separate sub-task; spin off as #694 if work stretches past today

### Session-context staleness during infra migrations — generalizable lesson

During task #696 (ehoy path migration on 2026-05-24), Minh raised a concern: *"if previous sessions were working on the openclaw workspace ehoy, all of them will break if they try to resume the exact same paths."* This applies to *any* infrastructure move that changes paths/tokens/names referenced by stored agent state.

*Mitigations applied 2026-05-24 (template for Hermes migration):*

1. **MEMORY.md "Recent Path Migrations" section** — high-signal entry near top-of-file. Fires on every system-prompt rebuild, so any fresh load (cron-spawned sessions, restarts, new threads) self-corrects. *This is the primary mitigation; do the same for any Hermes-side migration.*
2. **Explicit task file note** in the migration tracker for the change (this kind of section).
3. **Slack channel topic update** — if there's a channel where humans navigate old threads, set the topic to flag the change. Cheap, optional.
4. **Honcho conclusion injection** — would be powerful but the deriver is currently stuck per PR #703; not reliable until that lands.
5. **DO NOT restore a compat symlink as bandaid** — masks errors silently, defeats the rip-the-bandaid principle (codified in TOOLS.md § Process Design Principles after the same task).

*Hermes-specific staleness during this migration:*

- `hermes claw migrate` is non-destructive — it does NOT migrate session history (PR #4120 stalled). OpenClaw-side session JSONLs at `~/.openclaw/agents/main/sessions/` remain intact and valid for OpenClaw-Carnie throughout the soak.
- Hermes-Lily starts with a fresh `~/.hermes/state.db` — no stale path context to invalidate. Sessions accumulate on the new side cleanly.
- *If* we fork PR #4120 and import OpenClaw JSONLs into Hermes' state.db, the imported sessions will reference paths under the soon-to-exist `~/.hermes/workspace/`. Plan to either (a) run the importer *after* deciding on path layout (symlink vs absolute) so it stays canonical, or (b) post-process the imported messages to rewrite stale paths.
- *Risk surface for Hermes migration:* Lily's first few days, when sessions on *both* sides may reason about workspace paths. Mitigation: same MEMORY.md pattern as tonight — the Hermes-side MEMORY.md gets a "Recent: Lily added 2026-05-XX; OpenClaw-Carnie continues running in parallel" entry.

## Hermes vs OpenClaw — Opinionated Tradeoffs (2026-05-25 06:01 SGT)

*Carnie's read after one night of hands-on poking, with Minh sense-checking. Opinionated, NOT canonical. Decision-aid for the post-soak "keep Hermes or revert?" call.*

### What Hermes is *actually* good at (vs OpenClaw)

*Tier 1 — features that don't exist in OpenClaw, and that you might genuinely want:*

1. *Kanban* (`hermes kanban`) — SQLite-backed atomic task board with dependencies, retries, headless agent dispatch into scratch workspaces. Real fit for: cross-agent handoff (Carnie research → Peter act), recurring scrape jobs, daily-review backlog clear, long-running batch work ("summarize 200 papers"). *OpenClaw analogue: none. `tasks/todo.csv` + crons + `sessions_spawn` improvises around this gap.* Smoke test tonight: dispatch mechanism worked; headless agent run crashed (per-profile auth bootstrap issue, deferred).
2. *Goals / Ralph loop* (`/goal` slash command, source: `hermes_cli/goals.py`) — *the thing you asked about.* Persistent objective that auto-continues across turns. After each turn, an auxiliary judge model asks "is this done yet?" — if not, Hermes feeds a continuation prompt into the same session, keeps working, turn budget is the backstop. Preempts when a real user message arrives. *Use case:* "refactor my entire dotfiles repo" or "investigate why daily-review has been late 3 days in a row" — stuff you'd otherwise have to manually re-prompt Carnie for. *OpenClaw analogue: closest is our `ralph-mode` skill which is a procedural instruction, not a first-class executor.* Goals are *the* differentiator for autonomous work IMO; kanban is closer to scheduling.
3. *Profiles* (`hermes profile create / clone / install / alias`) — multi-agent on one Hermes install. Each profile has own SOUL/USER/MEMORY/skills/sessions/state.db. Auto-generated shell wrapper at `~/.local/bin/<name>`. Shared kanban board for cross-profile work. *OpenClaw analogue: needs full second OpenClaw install + separate workspace dir + separate launchd plist. Hermes is integrated.* If we wanted Lily + scout + peter-hermes all under one host, this is the path.
4. *Checkpoints* (`hermes checkpoints status/prune/clear`) — shadow-git snapshots before every `write_file`, `patch`, `terminal` call. Per-project, auto-prune, 30-day retention. *OpenClaw analogue: none. We rely on git + trash + manual care.* Huge safety upgrade. Effectively makes the agent's destructive ops rollback-able.
5. *Goals + Kanban + Profiles together* — the multiplicative wins: one profile pursues a goal, spawns sub-tasks via kanban, other profiles pick those up async. *This is the architecture Nous is building around* and likely why they market Hermes as the autonomy story.

*Tier 2 — nicer-to-have features that exist in both but Hermes' implementation is more first-class:*

6. *Approvals UI* — first-class consent card with persistent allowlist (you saw this tonight). OpenClaw's `/approve` flow is text-only.
7. *Insights* (`hermes insights --days N`) — token/cost/tool-pattern analytics from session db. Built-in. We've been grepping logs.
8. *Skills Hub / ClawHub* (`hermes skills browse/search/install/publish`) — first-class registry with 50 official optional skills. Install-from-URL via `hermes skills install <git-url>`. Curated with trust tiers. *OpenClaw has `skills.load.extraDirs` but no install-from-URL.*
9. *Curator* (`hermes curator`) — auxiliary-model background process that auto-reviews agent-created skills, prunes stale ones, archives obsolete. *OpenClaw analogue: manual skill grooming.*
10. *MCP OAuth manager* — first-class OAuth flow for MCP servers (not just paste-a-token). Matters if you ever connect Notion/Linear/Atlassian.
11. *Credential pool* (`auth.json`) — multiple keys per provider, automatic rotation on 429/exhaustion. *OpenClaw: single key per provider, manual swap.*
12. *Fallback model chain* — `fallback_providers:` in config.yaml, automatic on auth-fail/429. OpenClaw fallback is shallower.
13. *Auxiliary client* — separate cheap-model channel for OCR/vision/summaries auto-routed. *OpenClaw uses one model for everything.*
14. *Dashboard* (`hermes dashboard`) — local web UI on port 9119 for config, API keys, sessions. *OpenClaw: TUI only.*
15. *Honcho as first-party plugin* — in `plugins/memory/honcho/`. *In OpenClaw, Honcho is a community plugin with multi-peer attribution patches we maintain ourselves.*
16. *Computer-use native* (`tools/computer_use_tool.py`) — Anthropic CUA as a first-party tool. OpenClaw routes through plugin layer.
17. *Camofox* (anti-detect browser) — first-party `tools/browser_camofox*`. If Cloudflare ever escalates, this is a step up.
18. *Mixture-of-Agents tool* — multi-LLM parallel inference + aggregation for hard reasoning. Based on the Wang et al. 2024 MoA paper. *OpenClaw analogue: none.* Niche but neat.
19. *Hooks doctor* — dry-run + matcher validation. OpenClaw hooks are pray-and-deploy.
20. *Native messaging platforms list (vs OpenClaw)*: Hermes has google_chat, irc, line, simplex, teams natively. OpenClaw has fewer.
21. *Native plugins*: teams_pipeline (meeting/pipeline orchestration), google_meet (full realtime with live captions → transcript), spotify (7 tools, PKCE OAuth), image_gen (OpenAI DALL-E + Codex + xAI Grok-Vision), video_gen (Fal + xAI), observability (Langfuse tracing). *OpenClaw: most of these are community/skill-level.*

21b. **🏠 Home Assistant — first-party AND deeply integrated.** Major find we'd been looking for. Two pieces:
  - `tools/homeassistant_tool.py`: four LLM-callable HA tools — `ha_list_entities` (filter by domain/area), `ha_get_state` (single entity), `ha_list_services` (per domain), `ha_call_service` (turn_on, turn_off, set_temperature, etc.). Security-hardened with regex validation on entity_id + blocked-domain list (no path traversal in `/api/services/{domain}/{service}`).
  - `gateway/platforms/homeassistant.py`: *Home Assistant is a first-class **messaging platform***. Hermes connects to HA's WebSocket API, gets real-time event monitoring, forwards state-change events to the agent as `MessageEvent`s, sends outbound responses as HA persistent notifications.
  - *Auth*: `HASS_TOKEN` (long-lived) + `HASS_URL` env vars. Token already lives in `op://Personal - Safe/Home Assistant Long-Lived Token/credential`.
  - *Use cases*: presence-triggered light control (HA presence event → Lily sees → `ha_call_service` → confirm via notification), appliance state alerts ("tell me when the dryer's done"), "what's the indoor temperature?" as a single tool call.
  - *OpenClaw comparison*: we use a `home-assistant` *skill* (text instructions) + manual REST calls via the exec tool. *Hermes has native HA tools as first-class registered LLM tools, plus an HA messaging adapter*. This is a strict capability upgrade.
  - *Setup remaining (NOT done tonight, for tomorrow)*: add `HASS_TOKEN` + `HASS_URL` to `~/.hermes/.env`, optionally enable `homeassistant` platform in `config.yaml`, restart gateway. Then smoke test by asking Lily `ha_list_entities domain:light`.

*Tier 3 — nice things both have, format / flow differs:*

22. *Memory* — both auto-inject user context. Hermes has soft char caps (60k+ overridable) which we already configured. OpenClaw is uncapped. *Wash.*
23. *Sub-agents* (`tools/delegate_tool.py` in Hermes vs OpenClaw's `sessions_spawn`) — same shape: spawn child with isolated context + restricted toolset, parent blocks until done. *Implementations diverge but capability parity.*
24. *Cron* — both support. Hermes' is younger and less battle-tested per the open issues we tracked (lossy at scale, no agent-binding modes per OpenClaw's `sessionTarget`). *OpenClaw wins here.*
25. *Browser* — both have Playwright-style tooling. Hermes ships Camofox extra. *Hermes slightly ahead.*
26. *Wiki / docs / skill loading* — both work, both load `AGENTS.md` from working dir. *Wash.*

### What OpenClaw does that Hermes doesn't (the cost side)

*Tier A — features we use heavily, no Hermes equivalent:*

A1. *Nodes (multi-host agent)* — `openclaw node` runs on Behemoth/peter-mac to expose camera_snap, photos_latest, screen_record, notifications_list, location_get to the primary gateway. *Hermes is one process on one machine.* Currently the Behemoth link is disconnected anyway (verified tonight), so practical impact is low — BUT if we ever want to bring it back (camera, notifications), Hermes has no path.
A2. *Tailscale Serve auto-config* (`gateway.tailscale.mode: serve`) — OpenClaw auto-wires Tailscale Serve. Hermes assumes loopback / LAN. *Workaround is manual: set up Tailscale Serve outside Hermes, point at `127.0.0.1:<hermes-port>`. Not blocking but annoying.*
A3. *`op run --env-file` startup wrapping* — OpenClaw's launchd plist wraps gateway start in `op run`, resolving all `op://` URIs in the parent process. Zero plaintext API keys at rest. *Hermes has no first-party equivalent.* Workaround: hand-rolled launchd plist with `op run`. ~30min task.
A4. *Multi-peer Honcho* — OpenClaw v1.5+ has our maintained multi-peer attribution patch for group chats. Hermes' honcho plugin is single-peer. *In group chats, Lily can't attribute observations to specific senders.* Workaround: route group-chat traffic to OpenClaw-Carnie during soak; ping upstream Hermes about porting our patch.

*Tier B — features we use lightly or not at all:*

B1. *OpenClaw-specific approval flow* — the `/approve` system event. Hermes approval UX is arguably better (the card we saw). *Wash to Hermes-win.*
B2. *`openclaw status` / `openclaw doctor`* — Hermes has equivalents (`hermes status`, `hermes doctor`). *Wash.*
B3. *Specific cron payload shapes* (`sessionTarget: isolated|main|current|session:<id>` + `payload.kind: systemEvent|agentTurn`) — Hermes cron is simpler. *Loss but probably acceptable.*

### Decision matrix

| Concern | Severity | Cost to overcome on Hermes |
|---------|----------|----------------------------|
| Tailscale Serve auto-config | low (one-time setup) | 15min manual `tailscale serve` |
| 1Password bootstrap-key plaintext | medium (security posture) | 30min launchd `op run` wrapper |
| Nodes (camera/notif/screen on Behemoth) | low (currently unused) | reinstall OpenClaw on Behemoth as hybrid, OR write own gateway |
| Multi-peer Honcho | medium (group chats only) | wait for upstream OR port patch |
| Cron sophistication | low–medium | rewrite some crons in launchd / kanban |
| **Want kanban + goals + profiles** | n/a (the point of migrating) | get them free |
| **Want checkpoints / insights / curator / skills hub** | n/a | get them free |

### Hermes' implicit security / multi-device model (Minh's question, 2026-05-25 06:22 SGT)

Minh asked: "how does Hermes recommend security and multi-device? Maybe they use a system other than Tailscale and 1password, so maybe we don't need it anyway?" — *correct intuition.*

Hermes' design assumes a *fundamentally different access pattern* than OpenClaw:

*Multi-device-by-cloud-mediation:*
  - You reach Lily through *messaging platforms* (Slack/Discord/Telegram/Signal/iMessage/etc.), not by SSH or direct network connection to Hermes.
  - The chat cloud routes from any of your devices to your one Hermes host.
  - *Result:* multi-device access for free, no Tailscale needed.

*Single-host operational model:*
  - One agent process per machine. Reach is *outward* to chat platforms, not *inward* from multiple devices.
  - *Dashboard explicitly defaults to `127.0.0.1` only*, with `--insecure` literally labeled "DANGEROUS: exposes API keys on the network" if you want to bind beyond loopback. They actively discourage direct network exposure.
  - *No 'nodes' concept* — if you want agent capability on a second host, run a second Hermes instance / profile there.

*Implicit trust boundary:*
  - Secrets in `~/.hermes/.env` (plaintext, file mode 600). Hermes *trusts the filesystem*.
  - Assumed default: a personal machine where filesystem trust is fine, or a hardened server where you'd add Tailscale at the OS layer outside Hermes.
  - The `hermes proxy start` subcommand exposes OAuth providers (Nous Portal etc.) to local apps via OpenAI-compatible API — *outbound*, not inbound multi-device.

*Why OpenClaw is different (and we got used to that):*
  - OpenClaw designed for *multi-host agent* (Carnie mac mini + Behemoth node + VPS fallback) over *trusted private network* (Tailscale). Assumed talking to the agent from multiple machines with direct network paths, some crossing WAN.
  - Hence: native Tailscale Serve, `op run --env-file` wrapping (VPS-compromise threat model), node sidecars (camera/notif/screen on a different host than primary).

*Decision-relevant implication:*

If you accept the *one-host, cloud-mediated, multi-device-via-Slack* paradigm, *you don't need Tailscale or `op run` wrapping at all*. The work to "achieve OpenClaw parity" would actually be *fighting Hermes' design*. The friction items (Tailscale Serve, `op run` wrap) *evaporate* if we adopt Hermes' implicit model rather than porting OpenClaw's.

Real residual loss: *node-RPC features* (camera, screen, notifications, location_get). Minh confirmed: "we really only use HA for location pings." → port that to HA-side automation (HA already has the device-tracker entities) rather than nodes-RPC. *Zero ongoing OpenClaw-node dependency.*

*Updated decision matrix taking implicit model into account:*

| Concern (revised) | Severity if we adopt Hermes' model | Resolution |
|-------------------|-----------------------------------|------------|
| Tailscale Serve auto-config | low — not needed | drop the concern; tailnet stays at OS level for SSH/file sync only |
| 1Password bootstrap plaintext | low-medium — file mode 600 on personal mac mini | accept Hermes' implicit trust |
| Nodes / multi-host | zero — we don't use it actively | accept; if needed later, run second Hermes profile on Behemoth |
| HA location pings (only node-RPC dependency) | low | port to HA-side device_tracker automation |
| Multi-peer Honcho (group chats) | medium | wait for upstream OR port our patch; currently route group chats to OpenClaw-Carnie |
| Cron sophistication | medium | rewrite some crons via kanban + launchd |
| Slack platform-notes disclaimer | low (cosmetic) | +1'd #13309 upstream; SOUL.md counter-instruction tomorrow |
| **Want kanban + goals + profiles** | n/a | get them free |
| **Want HA native tools** | n/a | get them free |
| **Want checkpoints / insights / curator / skills hub** | n/a | get them free |

### Honest verdict (Carnie's opinion, not canonical)

The *kanban + goals + profiles* trio is a real architectural advance. If you do any non-trivial autonomous work — multi-step research, recurring batch jobs, multi-agent handoff — Hermes' substrate is genuinely better. The Tier 1 features compound: a goal-driven Lily creating kanban tasks for a scout profile to execute headlessly is a workflow OpenClaw can't replicate without significant glue.

The *cost* is real but mostly soluble: Tailscale Serve and 1Password posture are 30min each to wire up; nodes/Behemoth is currently unused so a non-cost; multi-peer Honcho is the one genuinely-painful gap.

If the soak works: *migrate.* The Tier 1 features unlock things you're already trying to build (multi-agent ehoy work, scheduled deep research, structured task handoff). Tier 2 wins (approvals, insights, hub, curator) are bonus.

If the soak fails: *revert is cheap* — OpenClaw side is untouched, just stop the Hermes gateway and re-enable OpenClaw-Carnie's primary Slack token.

*Memory system note (Minh flagged 2026-05-25 06:22 SGT):* we'll need to actively decide whether to follow Hermes' memory convention more closely. Hermes has built-in soft caps (1375 USER.md, 20k AGENTS.md, 2200 MEMORY.md by default) and a `memory` tool for the agent to add/replace entries. The intent is the agent *self-curates* a structured peer card via the tool API, then it gets injected at constrained size. Minh is OpenClaw-style self-curating (manual edits + Honcho-derived) and we already raised the cap to 60000. Tomorrow: decide if (a) keep large hand-curated USER.md + Honcho on the side (current state), (b) shrink USER.md and let Hermes' memory tool manage it (closer to Hermes convention), (c) hybrid — USER.md as hand-curated narrative + Hermes memory tool for procedural facts. *Not blocking the soak.*

*Identity refs note (Minh flagged 2026-05-25 06:22 SGT):* we still need to scrub `IDENTITY.md` and any other carnie-specific references for the Lily persona, OR explicitly decide Lily-the-Lictor IS Carnie wearing a different bot token. Tomorrow morning task; not blocking the soak.

*ACP note (Minh flagged):* both Hermes and OpenClaw have ACP support — fair comparison to keep on native integrations only, since both can sub-call Claude Code / Codex via ACP.

### Tailscale verification (Minh 2026-05-25 19:00 SGT)

*Live-tested SSH-over-tailnet from Lily's gateway-env path. Result: works, no setup needed.*

Key clarification: there are *two different things* people mean by "Tailscale for an agent":
  - *(a) Agent runs commands on another tailnet host* — Minh's actual use case. Needs *no plugin and no MCP server.* Works via Tailscale at OS level (already installed both sides) + SSH config (already configured) + Lily's `terminal_tool` invoking `ssh <hostname>.tailcc8211.ts.net "command"`.
  - *(b) Agent manages the tailnet itself* — list devices, set ACLs, manage DNS, authorize machines, create API keys. Different use case, would use a Tailscale MCP server.

*Verification for (a):* From the running Lily gateway PID's environment (`USER=minh, HOME=/Users/minh`), confirmed access to `~/.ssh/id_ed25519`. Hostname `minh-macbook-pro-behemoth.tailcc8211.ts.net` resolves to `100.87.135.53` (correct tailnet IP). SSH timed out tonight only because Behemoth is currently offline ("last seen 1d ago", laptop closed). When online, the path will work identical to OpenClaw's exec tool pattern.

*Optional bonus for (b) — Tailscale MCP server:* Searched for available implementations. Top recommendation is `@hexsleeves/tailscale-mcp-server` (NPM, Docker, GHCR) — modern TypeScript + Zod, both CLI integration + REST API support. Wireable via:
```
hermes mcp add tailscale \
  --command npx \
  --args -y @hexsleeves/tailscale-mcp-server \
  --env TAILSCALE_API_KEY=*** TAILNET=*** ```
Requires a Tailscale API key (generate at <https://login.tailscale.com/admin/settings/keys>; store in 1Password as `Tailscale API Key`). *Not done tonight — only needed if Minh wants programmatic tailnet management; for SSH-out it's unnecessary.*

*Hermes official's other discoveries:* (i) `hermes skills search tailscale` returns only `ios-qa` (unrelated). No first-party or community Hermes skill for Tailscale beyond plain SSH. (ii) Tailscale's own *Aperture* product offers an MCP-proxying endpoint for enterprise tailnets — overkill for a single personal tailnet. (iii) `tsidp` (Tailscale-hosted identity-aware OAuth server) is in active development for MCP DCR support — also enterprise/work-in-progress.

*Net:* zero new Tailscale setup needed for Hermes' migration. Existing tailnet stays, SSH-out works, optional MCP add when (b) becomes relevant.

### Tailscale + 1Password corrections (Minh 2026-05-25 06:35 SGT)

Rough notes from the late-thread back-and-forth, capturing where I overstated the "you don't need Tailscale/1Password" claim:

*Tailscale — sharpened:*
  - Earlier framing of "Hermes doesn't need Tailscale" was misleading. Minh DOES actively use Tailscale, just not via the OpenClaw-node-RPC pattern. Active uses: SSH mac mini → Behemoth to run commands / edit files / manage processes, file sync, reaching mac mini / Behemoth from iPhone or MacBook off-LAN.
  - *None of that breaks under Hermes.* Tailscale is OS-level. Tailnet, MagicDNS, `100.x.x.x` IPs, `*.tailcc8211.ts.net` hostnames, SSH — all unaffected by Hermes migration.
  - What goes away: (a) `gateway.tailscale.mode: serve` auto-config (only relevant if OpenClaw `node` daemons connect to primary gateway — currently disconnected anyway); (b) `nodes invoke <host> <cap>` direct-RPC sugar for camera_snap / screen_record / notifications / location_get.
  - *Replacement pattern for "run commands on Behemoth via Carnie/Lily":* SSH-over-tailnet via the exec tool (`ssh behemoth.tailcc8211.ts.net "command"`). This is how we mostly do it now anyway — most Behemoth control has been SSH, not node-RPC.
  - *Zero new Tailscale setup needed for Hermes.* Existing tailnet config stays.

*1Password — Minh's framing is exactly right:*
  - "It just doesn't integrate with 1Password for secure protection, at least natively." — *yes.*
  - What works: `op` CLI on host + `OP_SERVICE_ACCOUNT_TOKEN` in `.env` + Lily invokes `op read op://...` via her general exec tool, guided by the migrated skill. *Verified working tonight.* So operational secret reads = no gap.
  - What's missing: native plaintext-prevention for *bootstrap secrets* (Anthropic API key, Slack tokens, HUD key — needed before Lily can run, can't be `op://`-resolved at agent-turn time). OpenClaw's `op run --env-file` startup wrapper handled this; Hermes doesn't have an equivalent.
  - *Workaround:* hand-roll a launchd plist that wraps `hermes gateway run` in `op run --env-file ~/.hermes/.env.op`. ~30min. Keeps zero-plaintext-secrets-at-rest posture. Not blocking soak.
  - *Also confirmed (exhaustive sweep tonight):* no first-party Hermes 1Password plugin, no tool module, no CLI subcommand, no config-schema `secret_provider` field, no setup-wizard step, no bundled MCP. Only mentions are passing strings in `tips.py` referencing the optional skill repo. Hermes' 1password story is: install `op` CLI + put SA token in `.env` + use the skill. Strictly less integrated than OpenClaw.

*Updated net cost framing:*
  - Tailscale = no work needed. Existing mesh keeps working.
  - 1Password operational reads = no work needed. Works.
  - 1Password bootstrap secrets = *one ~30min launchd plist post-soak* to restore OpenClaw-equivalent posture. Pre-soak: plaintext .env mode 600 is acceptable.
  - Behemoth control = SSH-over-tailnet via exec tool (same as we mostly do now).
  - Nodes-RPC sugar (camera/screen/notif/location) = gone, port location pings to HA-side device_tracker if needed.

### Exa surface comparison (Minh 2026-05-25 18:32 SGT)

*Q: "what's the bundled exa like for hermes? for openclaw the bundled only has basic search, deep research is done in skills."*

A: *Hermes bundled Exa is roughly equivalent to OpenClaw bundled Exa — basic search + content extract, NOT deep research.*

*Hermes side (`plugins/web/exa/provider.py`):*
  - `search(query, limit=5)` — standard Exa neural/keyword search
  - `extract(urls, **kwargs)` — URL content extraction
  - `crawl(url)` — ABC defines it but Exa `supports_crawl()` returns False (not implemented)
  - Env: `EXA_API_KEY` (already set in our migrated `.env`)

*Not bundled in Hermes plugin* (all are paid/extended Exa endpoints we'd need to wrap ourselves or via skill):
  - Exa Answer (single-call structured answer with citations)
  - Exa Research (the actual deep-research endpoint — multi-step search→extract→synthesize)
  - Exa Websets (saved searches + monitoring — we use this for HUD recruiting)
  - Exa FindSimilar (semantic similarity from a URL)

*OpenClaw side (current state):*
  - Bundled: `web_search` + `web_fetch` via Exa — same basic surface
  - Deep research: `deep-research-orchestration` skill that orchestrates `web_search` + `web_fetch` in iterative loops with sub-agents
  - Websets: via `sixtyfour-skill` or direct API calls in skills

*Migration impact:*
  - *Basic search + extract:* capability parity. EXA_API_KEY already in Hermes .env. Works.
  - *Deep research:* port `deep-research-orchestration` skill as-is — it orchestrates the basic primitives, so should run unchanged on Hermes. (Tracked in task #700 — skills export.)
  - *Websets:* either port the existing skill-wrapped path, OR (better) check `hermes skills search exa` / `hermes skills search websets` to see if anyone's published a Websets skill on clawhub.
  - *Optional upgrade post-soak:* write a thin Hermes plugin that adds the Exa Research / Answer / Websets endpoints to the same provider. Would unify the deep-research path. Not blocking.

*Net:* Exa is *not a parity gap*. Same primitives bundled, same skill-orchestration story for deep research.

### Minh's current lean (2026-05-25 06:37 SGT)

Quote: "honestly, the difference is not-huge, and if kanban works really well then idm switching long term ... promising ..."

Decision is provisionally "lean toward switching IF kanban + goals + multi-profile prove out during soak." Soak validates the autonomy story; if it holds, the friction items (Tailscale Serve, 1Password bootstrap, Slack disclaimer) are excusable. Identity scrub + memory-convention decision + HA tools wire-up all deferred to tomorrow.

## Migration Findings (2026-05-25 night)

*Bugs found during the actual migrate + first-boot debugging — surface upstream candidates and operational gotchas worth a separate writeup.*

### B1. `hermes claw migrate` writes the redacted display value into `.env` for secrets it can't resolve

*Severity:* high — silently breaks the imported agent until manually fixed.

*Symptom:* After migrate, Lily's gateway logged `Provider authentication failed: No inference provider configured.` on every inbound message even though `~/.hermes/.env` had `ANTHROPIC_API_KEY=`-prefixed line and the migrator reported success.

*Root cause:* OpenClaw stores `op://` URIs and resolves them lazily via `op run`. Hermes' migrator doesn't run `op read` on `op://` URIs during migrate — it captures whatever value would be `echo $ANTHROPIC_API_KEY` at migrate time, which is the *redacted display string* `***` (3 chars) because OpenClaw's secret manager scrubs the value out of the live env. The literal `***` then gets written to `.env` AND imported into `auth.json` as a pooled credential (`source: env:ANTHROPIC_API_KEY`, `token_len: 3`).

*Then* every request sends `Bearer ***` → Anthropic 401 → Hermes reports the canned "no inference provider configured" message (which itself is misleading; it's actually "all configured providers returned auth errors").

*Manual fix applied:* (1) wrote the real `sk-ant-…` value into `~/.hermes/.env` (pulled from the manual pool entry `minh-anthropic-personal` that the operator had added by hand earlier). (2) Removed the poisoned `f9beca` env-imported cred from `auth.json` so the pool stops trying it. (3) Restart gateway.

*Upstream candidate:* `hermes claw migrate --migrate-secrets` should either (a) detect `op://` URIs and run `op read` itself (requires `OP_SERVICE_ACCOUNT_TOKEN` available in migrate env), or (b) detect that the source value is `***`/`<redacted>`/empty and emit a clear warning *during migrate* ("Secret X looks redacted — set manually in ~/.hermes/.env or use --resolve-secrets"), or (c) at minimum refuse to add a 3-char `***` value to `auth.json` as a credential. File as: "migrate writes redacted secret placeholders into .env and auth.json without warning".

### B2. Hardcoded Slack platform-notes disclaimer in system prompt

*Severity:* medium — actively confuses the agent into giving wrong answers about its own capabilities.

*Symptom:* Lily told the user she can't read Slack channel history, can't list users, can't pin messages — even when the relevant Hermes tooling (`hermes tools enable slack`, MCP slack tools, or even `terminal` + bot token + `curl`) would let her do all of those.

*Root cause:* `gateway/session.py:319-327` injects a hardcoded `if context.source.platform == Platform.SLACK` block into every Slack session's system prompt asserting "You do NOT have access to Slack-specific APIs — you cannot search channel history, pin/unpin messages, manage channels, or list users. Do not promise to perform these actions." The Discord branch right below is toolset-aware (`if _discord_tools_loaded(): inject IDs else: stub`) — Slack's branch is not. Capability assertions are hardcoded regardless of runtime tool availability.

*Existing upstream issues* (we are not alone — community has flagged this since at least April):
- #2020 — original "configurable platform notes" feature request
- #6533 — "platform note doesn't account for runtime-available MCP tools"
- #6345 — "Slack gateway should expose `conversations.history` as an agent tool" (proposes both: remove the lie + add native read tool)
- #13309 — "let adapters provide platform-specific context notes for the system prompt" — concrete refactor: move from hardcoded `if/elif` to a `SessionSource.platform_notes` field set per-adapter

*OpenClaw does not have an equivalent disclaimer.* Confirmed via grep across `/opt/homebrew/lib/node_modules/openclaw/` — no false-capability injections. The Slack adapter hands the agent inbound metadata + the `message` tool and trusts the runtime tool registry.

*Action taken 2026-05-25:* +1'd #13309 (the cleanest underlying refactor proposal — vote nudge on existing upstream work).

*Optional local mitigation:* comment out `gateway/session.py:319-327` in our installed copy. Survives until `brew upgrade hermes-agent`; would need re-application post-upgrade. Decision deferred — left in place during smoke test, can patch if it becomes a recurring blocker. Note in `~/.hermes/MIGRATION.md` if we do patch.

### B3. 1M-context beta header is hardcoded to Azure-only base URLs

*Severity:* high *for HUD users specifically* — silently caps HUD `claude-opus-4-7` at 200k context.

*Symptom (not hit yet, predicted from source):* Adding HUD as a custom provider via `~/.hermes/config.yaml` `custom_providers:` with `api_mode: anthropic_messages` and `models: [{id: claude-opus-4-7, context_length: 1000000}]` will *not* send the `anthropic-beta: context-1m-2025-08-07` header. Requests will be silently capped at 200k by HUD/Anthropic.

*Root cause:* `agent/anthropic_adapter.py:484-492` — `_base_url_needs_context_1m_beta()` returns True *only* if the base_url contains `azure.com`. Bedrock has its own opt-in path. Every other Anthropic-Messages-compatible endpoint (HUD, OpenRouter via anthropic-messages, OpenLLM compat shims, etc.) gets the default `_COMMON_BETAS` which excludes the 1M beta. The 200k cap is documented in our `architecture/hud-inference.md`: "setting `contextWindow: 1000000` without the beta header silently caps you at 200k."

*Workarounds for our setup:*
1. *Local patch:* edit `_base_url_needs_context_1m_beta()` to also return True for `inference.hud.ai`. Trivial 1-line patch in `agent/anthropic_adapter.py`. Same blow-away-on-upgrade caveat as B2.
2. *Upstream PR:* add a `custom_provider.extra_headers: {anthropic-beta: "context-1m-2025-08-07"}` schema field. Cleaner. The custom_provider schema in `hermes_cli/config.py:3145-3151` already enumerates valid fields (`name, base_url, api_key, api_mode, model, models, context_length, rate_limit_delay, key_env`) — adding `extra_headers` is purely additive.
3. *Accept 200k for soak.* HUD opus 4.7 at 200k is still a usable smoke-test config.

*Decision pending:* test HUD at default (200k) first; if 1M is needed during soak, apply local patch + open upstream issue.

### B4. Migrator dry-run-mode says success but `providers: {}` ends up empty

*Severity:* low — confusing but recoverable.

*Symptom:* Post-migrate, `~/.hermes/config.yaml` has `providers: {}` (empty dict) while `custom_providers:` got both HUD entries appended at the bottom of the file. Initial user reaction was "is HUD migrated or not?"

*Root cause:* Hermes config has *two* parallel provider schemas — `providers:` (newer keyed dict, v12+) and `custom_providers:` (legacy list, still supported, on-disk format). Migrator writes to `custom_providers:` only. `providers: {}` is the default-empty for the newer schema. `hermes_cli/config.py:get_compatible_custom_providers()` merges both views at runtime so this isn't actually broken, just visually weird.

*Upstream candidate:* migrator should emit a comment-line above `providers: {}` explaining the dual schema, or use the newer schema directly. Low priority.

### B6. No first-party 1Password plugin in Hermes core; bootstrap-secret chicken-and-egg vs OpenClaw

*Severity:* medium — architectural difference that changes secrets-at-rest posture.

*Observation (sharpened by Minh 2026-05-25 05:09 SGT):* Hermes has no first-party 1Password plugin/extension. Confirmed via `find plugins/` and grep — nothing 1password-shaped in `/opt/homebrew/Cellar/hermes-agent/.../plugins/`. What works is just the *ported skill* at `~/.hermes/skills/openclaw-imports/1password-sa/SKILL.md` (which `hermes claw migrate` copied from OpenClaw), plus the `op` CLI on the host, plus the `OP_SERVICE_ACCOUNT_TOKEN` env var.

*Bootstrap-paradox:* if Lily needs to call `op read` (a skill she invokes at runtime) to fetch her own Anthropic API key, she can't — she needs the API key to run inference to invoke the skill. Bootstrap-essential credentials (Anthropic, Slack bot token, Slack app token) MUST be plaintext in `~/.hermes/.env`. Only *operationally-resolved* credentials (used during agent turns: Honcho, Exa, GitHub App key, IBKR, Pocket AI etc.) can stay behind `op://`.

*OpenClaw's solution* (we don't get this on Hermes by default): the launchd plist wraps `openclaw gateway` startup in `op run --env-file ~/.openclaw/.env.op -- openclaw gateway`. The parent process (`op run`) resolves all `op://` URIs in `.env.op` before forking the gateway child. Result: *zero plaintext API keys on disk*; everything sits in 1Password vault and only enters memory as gateway-process env vars at start. The `.env.op` file contains only `KEY=op://...` references, not values.

*Three options for Hermes:*
  - *(a) Replicate the `op run --env-file` wrapper.* Install Hermes as a launchd service (`hermes gateway install` would help here) and write the plist to call `op run --env-file ~/.hermes/.env.op -- /opt/homebrew/bin/hermes gateway run`. `.env.op` would have `ANTHROPIC_API_KEY=op://...` etc. *Same secrets-at-rest posture as OpenClaw.*
  - *(b) Plaintext bootstrap keys in `~/.hermes/.env`.* Simpler. Risk: anyone with read access to `~/.hermes/.env` gets a usable API key. *Current state.*
  - *(c) Hybrid:* bootstrap keys plaintext, everything else `op://`. *Also current state.* No change.

*Upstream candidate:* `hermes gateway install --use-1password ~/.hermes/.env.op` flag that generates a launchd/systemd unit with `op run` as the wrapping invocation. Low priority but would fully bridge the gap with OpenClaw's posture.

*Decision for tonight's smoke:* stay on (c). Re-evaluate post-soak when we know if Lily wins the smoke and we'd want to harden secrets-at-rest properly.

*RESOLVED 2026-05-25 21:30 SGT, hardened 22:10 SGT*: built option (a) — `op run --env-file` launchd wrapper. Files:
  - `~/Library/LaunchAgents/ai.minh.hermes-lily.plist` (Label: `ai.minh.hermes-lily`, RunAtLoad + KeepAlive-on-error-only)
  - `~/.hermes/service-env/ai.hermes.gateway-env-wrapper.sh` (sources bootstrap env, pre-flight checks op binary + SA token validity, then `exec op run --env-file -- hermes gateway run --replace`)
  - `~/.hermes/service-env/ai.hermes.gateway.env` (bootstrap: SA token + OP_LOAD_DESKTOP_APP_SETTINGS=false + PATH + HOME + SLACK_ALLOWED_USERS)
  - `~/.hermes/.env.op` (8 op:// URIs for Anthropic/HUD×2/Honcho/Slack×3/gateway-auth)

*Verification matrix (all green):*
  - `launchctl bootstrap` boots clean, all 9 secrets injected at correct lengths
  - Slack auths as @lily-the-lictor
  - SIGKILL → launchd respawns in ~10s
  - `launchctl bootout` cleanly stops without respawn (`KeepAlive: { SuccessfulExit: false }` fix)
  - `hermes gateway start` does NOT touch our plist (different Label means Hermes can't see it)
  - Pre-flight `op whoami` check catches bad SA tokens before exec, with informative error
  - `op` binary fallback paths handle Homebrew rename safely

`~/.hermes/.env` trimmed from 9 plaintext secrets to 2 residuals (OP_SERVICE_ACCOUNT_TOKEN + non-secret SLACK_ALLOWED_USERS). Docs: `architecture/hermes/1password-launchd.md` + `architecture/hermes/env.op.example` + `architecture/1password.md` (now has parallel OpenClaw + Hermes sections).

*Gotchas hit during build, all documented:*
  - `op://` URIs reject parens in titles — use UUIDs for `Lily Slack Bot Token (xoxb)` and similar
  - `OP_LOAD_DESKTOP_APP_SETTINGS=false` MUST be set in bootstrap env (op 2.34+ hangs without it under launchd)
  - `op run` does NOT deadlock under Hermes' startup (different from OpenClaw's experience — confirmed via launchd boot + SIGKILL respawn test)
  - **`hermes gateway start / restart / install` silently overwrites any plist named `ai.hermes.gateway.plist`** with the built-in template. *This is the killer fragility.* Resolved by giving our service a distinct Label (`ai.minh.hermes-lily`) that Hermes can't see. If anyone accidentally runs `hermes gateway start`, recovery is `launchctl bootout gui/$(id -u)/ai.hermes.gateway; rm -f ~/Library/LaunchAgents/ai.hermes.gateway.plist`.
  - **`KeepAlive: true` (plain bool) makes `launchctl bootout` a no-op** — launchd respawns on the clean exit too. Must use `KeepAlive: { SuccessfulExit: false }` (dict form, the Hermes built-in pattern) so manual stops actually stop.

### B7. Custom-provider routing uses `model.provider` field, NOT `<name>/<model>` prefix

*Severity:* high — silently mis-routes to wrong provider if you assume OpenRouter-style prefixes.

*Symptom:* `model.default: hud/claude-opus-4-7` was passing the literal string `hud/claude-opus-4-7` to `api.anthropic.com` as a model id and getting HTTP 404 — not routing through the `custom_providers[name=hud]` block at all.

*Root cause:* `hermes_cli/runtime_provider.py:357-373` `resolve_requested_provider()` reads `model.provider` (a separate field), NOT the prefix portion of `model.default`. The `_strip_provider_prefix()` in `agent/model_metadata.py:85-103` only handles `:` (colon) for prefix stripping, AND only recognizes a hardcoded `_PROVIDER_PREFIXES` allowlist (anthropic, openai, openrouter, nous, gemini, etc.). Custom provider names like `hud` are not in that allowlist, so even `hud:claude-opus-4-7` wouldn't be recognized.

*Fix:* the correct config shape is
```yaml
model:
  default: claude-opus-4-7    # bare model id, no prefix
  provider: hud                # ← THIS is the routing key
```
Not `model.default: hud/claude-opus-4-7`.

Verified post-fix gateway restart with `provider: hud` + bare `default: claude-opus-4-7`. (Still need an actual user turn against Lily to confirm a full round-trip succeeds.)

*Upstream documentation gap:* the migration docs / `hermes claw migrate` output / `hermes model --help` text doesn't explicitly note that `<name>/<model>` is OpenRouter-aggregator-only and custom providers need the `model.provider` binding. Worth filing as a docs issue.

### B6. No first-party 1Password plugin in Hermes core; bootstrap-secret chicken-and-egg vs OpenClaw

*Severity:* medium — architectural difference that changes secrets-at-rest posture.

*Status (sharpened 2026-05-25 05:16 SGT after exhaustive sweep):* **Confirmed: no first-party 1Password integration in Hermes core.** Full audit:
- `plugins/1password*` — doesn't exist (verified empty)
- `tools/op*` or first-party `op`-wrapping tool module — doesn't exist (only generic `exec`/`code_execution_tool`/`file_tools`)
- CLI subcommand `hermes 1password ...` — doesn't exist
- Config-schema field for `secret_provider`, `op://`, or vault providers — doesn't exist
- Setup-wizard step for 1password — doesn't exist
- Bundled MCP server for 1password — doesn't exist (only `kanban`, `memory`, `spotify`, `image_gen`, etc.)
- Mentions in `tips.py`/`stdio.py` — just text strings: `hermes skills install official/security/1password` which is *an optional skill repo path*, same shape as our migrated skill (not a native integration)

*The actual working mechanism* is just: install `op` CLI + put `OP_SERVICE_ACCOUNT_TOKEN` in `~/.hermes/.env` + agent invokes `op read op://...` via its general exec tool, guided by the skill at `~/.hermes/skills/openclaw-imports/1password-sa/SKILL.md`. Strictly less integrated than OpenClaw's `op run --env-file` startup wrapper.

*Bootstrap-paradox* (Minh's catch, 2026-05-25 05:08 SGT): bootstrap-essential credentials (Anthropic, Slack bot/app tokens) MUST be plaintext in `.env` because Lily needs them *before* she can use her exec tool to call `op read`. Only operationally-resolved credentials (Honcho, Exa, IBKR, GitHub App, etc.) can live behind `op://`.

*OpenClaw's solution:* the launchd plist wraps `openclaw gateway` startup in `op run --env-file ~/.openclaw/.env.op -- openclaw gateway`. Parent process resolves all `op://` URIs before forking the child gateway. Result: zero plaintext API keys on disk.

*Options for Hermes:*
  - *(a) Replicate the `op run --env-file` wrapper.* Install Hermes as a launchd service via `hermes gateway install` and modify the plist to call `op run --env-file ~/.hermes/.env.op -- /opt/homebrew/bin/hermes gateway run`. `.env.op` would have `ANTHROPIC_API_KEY=*** Same secrets-at-rest posture as OpenClaw. *Recommended for production.*
  - *(b) Plaintext bootstrap keys in `~/.hermes/.env`.* Simpler. Acceptable threat model for solo personal-machine use. *Current state.*
  - *(c) Hybrid:* bootstrap keys plaintext, everything else `op://`. *Also current state.* No change.

*Upstream candidate:* `hermes gateway install --use-1password ~/.hermes/.env.op` flag that generates a launchd/systemd unit with `op run` as the wrapping invocation. Bridges the gap with OpenClaw's posture as a first-class CLI option.

### B5. Provider auth error message is misleading

On first auth failure (e.g. our `***` bug), Hermes emits:
> Provider authentication failed: No inference provider configured. Run 'hermes model' to choose a provider and model, or set an API key (OPENROUTER_API_KEY, OPENAI_API_KEY, etc.) in ~/.hermes/.env.

This sent us down the wrong path multiple times — we kept assuming the *config* was broken (missing provider entry) when actually the *credential* was broken (3-char `***` value). The error should distinguish "no providers configured at all" from "all configured providers returned 401/403."

*Upstream candidate:* better differentiation in `gateway/run.py` auth-failure path. The internal `_provider_auth_log` line at the same moment says `Primary provider auth failed: No inference provider configured … — trying fallback` which is the *same* misleading string. Replacing with `Auth call returned 401 to <provider> — credential may be invalid; check ~/.hermes/.env or 'hermes auth list'.` would have cut our debug time by 30+ minutes.

## Log

- 2026-05-23 03:30 SGT — Task created. Pre-migration backup not yet taken. Awaiting P2 decisions from Minh before proceeding past P1.
- 2026-05-23 03:55 SGT — Subagent source-code audit of hermes-agent repo. Findings at `/tmp/hermes-research/findings.md`. Key corrections to my prior context: (1) 1375 char USER.md limit is a soft config key, not hardcoded — overridable. (2) Reads are uncapped; only writes via `memory` tool are gated. (3) AGENTS.md is also capped (20k head/tail truncated), NOT uncapped as I'd assumed. (4) Multi-peer Honcho patch is already merged upstream in OpenClaw v1.5.0; Hermes Honcho plugin is single-peer (would need new upstream PR for group-chat attribution). (5) `hermes claw migrate` honors `user_char_limit` from target config at runtime, so raising the cap before migrate just works. P2 USER.md decision resolved: raise cap to 60k + post-migrate `cp` of source file.
- 2026-05-25 03:10 SGT — *P0 backup taken.* Snapshot at `~/.hermes/backups/pre-migration-2026-05-25-032407.zip`. Includes `~/.openclaw/` workspace, configs, plugins, .env files, LaunchAgent plists. Verified file count matches source.
- 2026-05-25 03:24-03:42 SGT — *P3 `hermes claw migrate` executed.* Method: `brew install hermes-agent` then `hermes claw migrate` with `--migrate-secrets` (per user direction to YOLO 1Password resolution). Result: nominal success; full SOUL.md / USER.md preserved with `user_char_limit: 60000` override (verified at 50KB+ chars). `custom_providers:` populated with both HUD entries. *But* see B1 above — `ANTHROPIC_API_KEY` came through as literal `***`. Discovered during P4 smoke test.
- 2026-05-25 03:54-04:01 SGT — *P4 smoke loop attempted.* Lily failed on first message with `Provider authentication failed: No inference provider configured`. Repeated 3-4 times across 30 min of debugging. User progressively asked: "is anthropic installed?" (yes — `auth.json` had a manual `minh-anthropic-personal` 108-char key), "remove hud" (done — `custom_providers: []` + `model.default: anthropic/claude-opus-4-5`), "test the key on your end" (live `curl` to `api.anthropic.com/v1/messages` returned HTTP 200 + a model response → key valid, key works, *something between Hermes config and Anthropic is poisoning the request*).
- 2026-05-25 04:17 SGT — *B1 root-caused.* `python3` introspection of `auth.json` revealed a *second* pooled cred (`id: f9beca, label: ANTHROPIC_API_KEY, source: env:ANTHROPIC_API_KEY, token_len: 3, token_prefix: ***`). The 3-char value was literally `***` — the redacted display string from OpenClaw's secret manager, written into `~/.hermes/.env` by the migrator and slurped into the pool on first Hermes boot. Applied manual fix: replaced `.env` value with the real key, removed `f9beca` from `auth.json` pool, backups at `~/.hermes/backups/env.pre-fix.1779653866` and `auth.json.pre-fix.1779653866`. *Lily needs restart to pick up the corrected .env.*
- 2026-05-25 04:26 SGT — *B2 noticed.* Lily started telling user (incorrectly) that she can't read Slack thread history. User asked "this is a weird thing to inject here, right?" → grepped Hermes source → found hardcoded disclaimer at `gateway/session.py:319-327` → cross-referenced GitHub issues → found #2020, #6533, #6345, #13309 all open and tracking this exact concern. Confirmed OpenClaw has no equivalent disclaimer. Added +1 reaction to #13309 from `menhguin` account.
- 2026-05-25 04:30 SGT — *B3 discovered while planning HUD re-add.* Source-walked `_base_url_needs_context_1m_beta()` in `agent/anthropic_adapter.py:484-492` while preparing to test HUD with 1M context. Found Azure-only gate. Means HUD will silently cap at 200k unless we patch or extend custom_provider schema. Not blocking but worth documenting before HUD re-add test.
- 2026-05-25 04:40 SGT — User OK'd both: (1) `op://` token wiring for 1Password under Hermes, (2) HUD re-add at exact OpenClaw config (1M context beta, opus 4.7). Proceeding with 1Password first.
- 2026-05-25 04:50 SGT — Wired `OP_SERVICE_ACCOUNT_TOKEN` from `/Users/minh/.openclaw/service-env/ai.openclaw.gateway.env` (sourced via subshell to preserve quoting) into `~/.hermes/.env`. Restart. Verified new gateway PID's env has the token via `ps eww`. Backup at `~/.hermes/backups/env.pre-op-sa.1779655625`.
- 2026-05-25 04:50 SGT — *HUD re-add attempt:* wrote `custom_providers: [- name: hud, base_url: inference.hud.ai, api_mode: anthropic_messages, key_env: HUD_API_KEY, models: [{id: claude-opus-4-7, context_length: 1000000}, ...]]` to `~/.hermes/config.yaml`. Set `model.default: hud/claude-opus-4-7`. Local-patched `agent/anthropic_adapter.py:_base_url_needs_context_1m_beta()` to add `inference.hud.ai` to the 1M-beta allowlist (was Azure-only). Verified patch works in-process. Curl against HUD endpoint with beta header returns HTTP 200 + valid response from `claude-opus-4-7`. *Endpoint is healthy.*
- 2026-05-25 04:58 SGT — *HUD via Hermes runtime: HTTP 404.* User pinged Lily; she emitted `HTTP 404: model: hud/claude-opus-4-7` after 3 retries. Cross-referenced `agent.log` for the exact failure: `provider=anthropic base_url=https://api.anthropic.com model=hud/claude-opus-4-7`. *Root cause distinct from B1-B5:* Hermes' provider router didn't match my `custom_providers[0].name: hud` against the `hud/` prefix in `model.default`, so it fell through to the default `anthropic` provider and sent `hud/claude-opus-4-7` as a literal model id to `api.anthropic.com`, which 404s. The `custom_providers` entry is *present but not bound to runtime dispatch*. Endpoint healthy, key healthy, config-file present — the failure is at the in-process provider-resolution layer.
- 2026-05-25 05:00 SGT — *User: "1password or hud first, not both."* Reverted HUD (custom_providers back to `[]`, model.default back to `anthropic/claude-opus-4-5`). Restart clean. 1Password access verified at gateway-env layer via `/tmp/test_op_layer1.sh`: sourced `OP_SERVICE_ACCOUNT_TOKEN` from running gateway PID via `ps eww`, ran `op vault list` (4 vaults visible), ran `op read op://Personal - Safe/Anthropic API Key/credential` (returns the 108-char real key). *1Password layer is end-to-end functional from Hermes gateway environment.* Layer 2 (Lily actually invoking `op` from her own exec tool in an agent turn) untested but should work since the env is inherited.
- 2026-05-25 05:30 SGT — *Smoke sweep while user AFK 15min, in priority order:*
  - *Kanban*: `hermes kanban init` → created board `default` → created test task `t_d530a6cc` assigned to `scout` profile → `hermes kanban dispatch --max 1` spawned scout PID 74316 with scratch workspace `~/.hermes/kanban/workspaces/t_d530a6cc/` — ran via gateway-embedded dispatcher (60s interval). *Both runs crashed on scout side after ~7-60s* with `nonzero_exit code 1` and exhausted retries (`gave_up` event). Root cause likely: cloned scout profile lacks per-profile `auth.json` for credential resolution (config.yaml + .env cloned, auth.json was not). Profile *creation* + *task dispatch* end-to-end works; the *headless agent run* needs proper credential bootstrap per profile. Tracked for tomorrow: figure out per-profile auth.json bootstrap pattern.
  - *Profiles*: `hermes profile create scout --clone` — cleanly created `~/.hermes/profiles/scout/` with own `SOUL.md`, `config.yaml`, `.env`, `skills/`, `sessions/`, `state.db`. Auto-generated wrapper script at `~/.local/bin/scout`. `hermes profile list` shows both `default` (gateway-running) and `scout` (stopped). Verified profile isolation works at filesystem level.
  - *Honcho memory provider*: discovered first-party Hermes plugin at `plugins/memory/honcho/{client,session,cli,__init__}.py`. Added `HONCHO_API_KEY` (71 chars, hch-v3 prefix, sourced from OpenClaw service env) to `~/.hermes/.env`. Wrote `~/.hermes/honcho.json` with `hosts.hermes.{workspace: openclaw, peerName: owner, aiPeer: agent-lily}` to share workspace with OpenClaw-Carnie's accumulated user representation. Activated via `hermes config set memory.provider honcho`. `hermes memory status` confirms: provider=honcho, plugin=installed ✓, status=available ✓. *Honcho is therefore a first-class supported memory backend in Hermes; the migrator just didn't auto-port it because `memory_backend` was "no X found" in the dry run.* Workspace=openclaw means both agents continue accumulating against the same Honcho dataset.
  - *Memory char limits*: noticed config.yaml *had reverted* `memory.user_char_limit` to default 1375. Re-set both `user_char_limit` and `memory_char_limit` to 60000.
  - *Cron baseline snapshot*: `openclaw cron list` saved to `~/.hermes/migration/openclaw-crons-snapshot-2026-05-25.txt`. 26 lines. Key fact: HUD/Asuka reimbursement reminder fires 2026-05-25 02:00 UTC = 10:00 SGT (~4.5h from now). This is our "defacto test" cron — if OpenClaw side fires it cleanly, we know cron parity is the next porting target.
  - *Skills Hub / ClawHub*: confirmed first-class CLI surface (`hermes skills browse / search / install / inspect / list / check / update / publish`). 50 official optional skills browsable. *Found:* the migration logic itself (`openclaw-migration`) is a clawhub community skill, not hardcoded in core. Found:` official/security/1password` exists as a first-party skill — *the recommended replacement for our ported `1password-sa`*. Not installed tonight; tracked for cleanup pass.
  - *Hermes feature inventory* (for the "what's good vs OpenClaw" question):
    - *Kanban (first-class)* — SQLite-backed atomic task board with per-profile workspace isolation. OpenClaw has nothing equivalent.
    - *Profiles* — full `create / clone / export / import / install / alias` lifecycle. Multi-agent on one install is the design intent.
    - *Checkpoints* — shadow-git snapshots before every destructive op (`write_file`, `patch`, `terminal`). `hermes checkpoints {status, prune, clear}`. Massive safety upgrade.
    - *Approvals UI* — first-class interactive consent card with persistent allowlist.
    - *Insights* — `hermes insights --days N` for token/cost/tool-pattern analytics from session db. Sample tonight: 2 sessions / 38 messages / 637,989 tokens.
    - *Hooks doctor* — dry-run + matcher validation.
    - *ACP mode* — editor integration (VS Code / Zed / JetBrains).
    - *Computer-use native* (vs OpenClaw's plugin-layer).
    - *Camofox* (anti-detect browser) first-party.
    - *Native Feishu* doc + drive tools (irrelevant unless you start collaborating with Chinese ML labs).
    - *Spotify plugin* with PKCE OAuth.
    - *Credential pool with auth.json* — multi-key rotation per provider on 429/exhaustion (OpenClaw is single-key).
    - *Fallback model chain* — `fallback_providers:` in config.yaml.
    - *Auxiliary client* — separate cheap-model channel for OCR/vision/quick summaries auto-routed.
    - *MCP OAuth manager* — first-class OAuth for MCP servers, not paste-a-token.
    - *Skills Hub* — install-from-URL via `hermes skills install <url>`.
- 2026-05-25 05:02 SGT — *Pending for tomorrow:*
  - *B7 RESOLVED 2026-05-25 05:18 SGT* — HUD `custom_providers` routing was failing because I used `model.default: hud/claude-opus-4-7` (OpenRouter-aggregator-style prefix). Hermes' `resolve_requested_provider()` looks at the *separate* `model.provider:` field for custom-provider routing, not the prefix. Config now: `model: {default: claude-opus-4-7, provider: hud}` + `custom_providers: [{name: hud, ...}]`. Gateway restarted with the correct config. *Pending: actual user-turn smoke test to confirm 404 is gone end-to-end.*
  - Once HUD routing is confirmed via a real Slack turn, re-verify the local patch to `_base_url_needs_context_1m_beta()` is sending the 1M beta header on the actual HUD request (check `agent.log` for the outbound request headers).
  - Verify *layer 2* 1Password from Lily by prompting her to `op read` a non-sensitive field and report the length (don't print value). 1Password layer-1 (gateway-env has token) already verified tonight.
  - *Kanban scout-crash debug*: figure out why scout's headless run exits code 1 within 7-60s. Likely per-profile `auth.json` bootstrap issue. Probably the kanban dispatch spawn doesn't inherit gateway env properly, or scout's `.env` ANTHROPIC_API_KEY is empty (we wrote real key to default's .env, but scout was cloned at a time when `--clone` copied a stale .env, OR scout's gateway-distinct auth flow needs its own setup).
  - *Install `official/security/1password`* skill from clawhub to replace ported `1password-sa` (cleaner provenance).
  - *Verify Honcho end-to-end*: ping Lily; have her call `honcho_profile` tool against peer=owner; should return Minh's accumulated card.

---

## 2026-06-01 — YOLO switch push (Minh greenlit "let's just try it")

Folded former task #718 into this task. The part-by-part execution plan + outputs are below; the #718 task file is archived at `tasks/done/task-files-done/00000718-hermes-yolo-migration/README.md`.

### Thread recap (entry points)

- A: `1779477946.197479` — plugin catalogue + decision matrix correction (tailscale stays, 1Password needs `op run` launchd wrap). Deferred: memory-system decision (60k USER.md vs Hermes `memory` tool), identity-refs scrub, ACP parity comparison.
- B: `1779651387.775009` — Lily up on HUD + opus-4.7 + 1M context, tailscale-over-SSH to behemoth confirmed (`Hello, world! 👋 — from Lily on Minh-Macbook-Pro-Behemoth`), 1Password wired via service account, cron round-trip verified.

### P2 — config diff against OpenClaw (top items to port)

| Setting | OpenClaw | Hermes (current) | Action |
|---|---|---|---|
| Subagent timeout | `7200s` (2h) | `agent.child_timeout_seconds: 600` | **PORT → 7200** (Minh greenlit) |
| Subagent concurrency | `maxConcurrent: 50`, `maxChildrenPerAgent: 20` | `max_concurrent_children: 3` | **PORT → 50/20** (Minh greenlit) |
| Model + fallbacks | `hud/claude-opus-4-7` → `anthropic/claude-opus-4-7` → `hud-openai/kimi-k2.5` | `claude-opus-4-7` on hud + `anthropic/claude-opus-4-5` | PORT — bring 4.7 to anthropic fallback + add kimi |
| Slack per-channel allowlist + `requireMention: false` on 18 channels | full block | `slack.require_mention: true` single bool | **soak with require-mention=true; full block ports at final switch (Minh confirmed)** |
| `op-*` exec secret providers (~30 refs) | exec providers in openclaw.json | `op run --env-file ~/.hermes/.env.op` at launchd | already implemented per `architecture/hermes/1password-launchd.md` |

Slack-side details from `architecture/slack.md` to land at final-switch time:
- `groupPolicy: allowlist`, `dmPolicy: allowlist`, `dm.enabled: true`
- `allowFrom`: 5 user IDs (`U08HLS86GJK`, `U0AG82N21K8`, `U0AJDL5FAE7`, `U0AKNUUNY15`, `U0AKXB4AL4X`)
- 18 channels enabled with `requireMention: false` — see `architecture/slack.md` for full list
- `historyLimit: 500`, `replyToMode: all`, `userTokenReadOnly: true`
- `execApprovals.approvers: [U08HLS86GJK]`, enabled=false

### Ranked breakage-risk matrix

See **`architecture/hermes/breakage-matrix.md`** for the full ranked table — Tier A (Slack routing, openclaw-CLI shell-outs, GOG, browser-automation, subagents, Honcho host-key, 1P refs) vs Tier B (cron, Slack interactive blocks, MCP) vs Tier C (HA, Oura, IBKR, Crypto, Pocket — they go through `op read` → `curl` and don't care about agent runtime).

7-day tool-call frequency baseline included in that doc.

### Probe scripts

`ehoy-data/raw/misc/hermes-migration-probes/` (sibling to `1p-scope-probe-task709-2026-05.py` per Minh's nudge) — borrowed from yesterday's 1P scope-probe pattern:

- `op-probe.sh` — 14 canonical 1P refs (UUIDs to avoid paren bug)
- `gog-probe.sh` — gog calendar liveness via `-j`
- `tailscale-probe.sh` — ssh-over-tailnet to behemoth
- `ha-probe.sh` — HA REST liveness
- `slack-bot-probe.sh` — `auth.test` on bot+user tokens (carnie or lily profile via env)
- `honcho-probe.sh` — v3 workspace+peer listing (with retry for Honcho's flaky 500s)
- `run-all.sh` — orchestrator with `--only` filter

**Baseline (2026-06-01, OpenClaw side, host Minhs-Mac-mini):**
- PASS lines: 21 (op×14, gog×1, tailscale×2, ha×1, slack×3)
- FAIL lines: 1 (honcho — Honcho hosted API is intermittently 500-ing on `POST /v3/workspaces/list` right now; not a probe bug. Confirmed against bare curl. Re-run when Honcho recovers.)

Saved at `ehoy-data/processed/hermes-migration/baseline-2026-06-01-openclaw.txt`.

### Still TBD before pulling the trigger on the Slack-token swap

- ~~P3 — workspace mirror~~ **DONE 2026-06-01 23:42 SGT** (see P3 section below).
- ~~P4 — session history migration~~ **smoke-test single-file import DONE 2026-06-02 00:05 SGT** (see P4 section below). Batch import not run yet.
- P5 — actual Slack-token swap (`xoxb/xapp/xoxp` from Carnie's 1P refs into `~/.hermes/.env.op`, restart Hermes, OC gateway off).

### P3 — workspace mirror (DONE 2026-06-01 23:42 SGT)

**Goal:** `~/.hermes/workspace/` should be the same shape as `~/.openclaw/workspace/` so Lily and Carnie see the same source of truth. Per-agent files (`IDENTITY.md`, `HEARTBEAT.md`) stay distinct; shared persona/memory/tools/tasks/skills/scripts/ehoy-data point at one canonical copy.

**Backup:** `~/.hermes/backups/workspace-mirror-pre-p3-20260601-233932/` — old AGENTS.md, SOUL.md, MEMORY.md, USER.md hardcopies preserved.

**Changes:**

*Hermes root (`~/.hermes/`):*
- `SOUL.md`, `TOOLS.md` → symlinks to `/Users/minh/local/ehoy/{SOUL.md,.claude/claude.md}`. SOUL was bit-identical to ehoy canonical (verified diff -q clean); TOOLS was missing. Symlinking ensures Lily auto-picks up edits Carnie makes.
- `memories/MEMORY.md`, `memories/USER.md` → symlinks to `/Users/minh/local/ehoy/{MEMORY.md,USER.md}`. USER.md was already bit-identical; MEMORY.md was 4.5KB **stale** (May 25 hardcopy from migration time, missing the Exa deep-research overhaul + path-navigation updates). Symlink fixes the staleness permanently and per Hermes source audit (B6 finding), `memory.user_char_limit: 60000` + `memory.memory_char_limit: 60000` already raised so the 50KB+ files load uncapped.
- `AGENTS.md` — left as-is (Hermes-labelled version; only diff vs OpenClaw's is the two `s/OpenClaw/Hermes/` labels — appropriate per-host text).
- `IDENTITY.md` — newly written. Lily-the-Lictor character card pointing at her `agent-lily` Honcho peer in the shared `openclaw` workspace.
- `HEARTBEAT.md` — newly written, empty stub (no active heartbeats during the soak; Carnie owns OpenClaw-side heartbeats during parallel run).

*Hermes workspace dir (`~/.hermes/workspace/`):* was empty (Hermes uses this as the agent's terminal cwd per `terminal.cwd: /Users/minh/.hermes/workspace` in config.yaml). Populated with:
- 7 symlinks for persona/memory/tools matching Carnie's pattern (`SOUL.md`, `USER.md`, `MEMORY.md`, `TOOLS.md` → ehoy; `AGENTS.md`, `IDENTITY.md`, `HEARTBEAT.md` → `~/.hermes/`)
- 3 symlinks for shared work dirs: `tasks/`, `scripts/`, `ehoy-data/` → ehoy canonical
- 4 empty real dirs for per-agent scratch: `memory/` (daily logs), `tmp/`, `inbox/`, `drafts/`

**P2 config porting done in this pass:**
- `agent.child_timeout_seconds: 600 → 7200` (matches OpenClaw's 2h subagent timeout — Minh greenlit explicitly)
- `agent.max_concurrent_children: 3 → 20` (matches OpenClaw `maxChildrenPerAgent: 20`; Hermes has no separate global `maxConcurrent`)
- `slack.free_response_channels` populated with all 18 ehoy channel ids — when Lily takes over the Slack token, she'll listen in those channels without `@mention` requirement, matching Carnie's current behaviour per `architecture/slack.md`
- Comment block referencing source of truth (architecture/slack.md + openclaw.json snapshot)

**Verification:**
- `wc -c` through each symlink confirms the dereferenced files are the live ehoy versions (SOUL 42753, USER 25862, MEMORY 14863, TOOLS 54291 — all match `/Users/minh/local/ehoy/` directly)
- `~/.hermes/workspace/` now lists 14 entries: 10 symlinks + 4 real dirs
- Hermes' `skills.external_dirs: [~/local/ehoy/.claude/skills]` was already in place from earlier migration; no change needed (workspace skills/ symlink intentionally NOT created — `~/.hermes/skills/openclaw-imports/` is the canonical place for migrated skills, plus the extra-dirs catches ehoy-authored ones)

**Outstanding for Lily-runtime verification (do at restart time):**
- Lily should re-read `SOUL.md`, `USER.md`, `MEMORY.md`, `TOOLS.md` from her cwd on next turn — verify by asking her to summarize the Exa-first research workflow (in current ehoy MEMORY.md, not in her stale May 25 snapshot). If she still parrots the old Exa primer instead of the workhorse framing, gateway restart is needed to flush memory injection.
- Workspace path consistency: Lily's terminal cwd will be `~/.hermes/workspace/` — `pwd` should return that, and `cat USER.md` should work.

Resuming once Minh signals "go P4" or steers a different way.

### P4 — session history migration (smoke-test DONE 2026-06-02 00:05 SGT)

**Strategy chosen:** Option C from the four-way decision tree — *filtered import* of Slack-channel sessions into Hermes' state.db, image media copied into `~/.hermes/image_cache/oc/<oc_uuid>/`. Honcho continues to handle cross-session memory (already shared between Carnie + Lily via workspace `openclaw`). Slack itself remains source of truth for live chat history. The state.db import gives Lily native FTS5 queries over Minh↔Carnie conversations.

**Schema-mismatch findings (the hard part):**

| OC field | Hermes column | Translation |
|---|---|---|
| `message.content` (list of blocks: text/thinking/toolCall/image/tool_result) | `messages.content` (single TEXT) | Concatenate text blocks; thinking blocks → `messages.reasoning`; toolCall blocks → `messages.tool_calls` (JSON); image blocks → inline `[image: <path>]` ref in content (since Hermes' table is text-only and `image_cache/` is a sibling dir, not a column) |
| `role: "toolResult"` | `role: "tool"` | Direct rename |
| `message.toolCallId` / `toolName` | `tool_call_id` / `tool_name` | Direct |
| `message.stopReason` | `finish_reason` | Direct |
| `usage.totalTokens` | `token_count` | Direct |
| `message.MediaPath` (single) / `MediaPaths` (list) | n/a — file system | Copy `~/.openclaw/media/inbound/<uuid>.png` → `~/.hermes/image_cache/oc/<oc_uuid>/<filename>` and emit `[image: <dest>]` inline so FTS5 can grep by filename |
| Session id `<uuid>` | `sessions.id` | Prefixed `oc_<uuid>` to avoid collision with Hermes' `YYYYMMDD_HHMMSS_<hash>` ids |
| Origin metadata (Slack channel + thread_ts in `sessions.json` index, or filename `-topic-<ts>.jsonl` suffix) | `sessions.source` | Built as `openclaw-slack-<channelId>-<threadTs>` so the source string itself encodes provenance |
| Header `timestamp` (ISO) | `sessions.started_at` (epoch_s REAL) | Convert; `create_session()` doesn't accept this kwarg so we UPDATE the row after creation (PR #4120 has this bug — their code calls `db.create_session(…, started_at=…)` which crashes against the real `SessionDB._insert_session_row` signature) |
| Delivery-mirror entries (`provider: openclaw`, `model: delivery-mirror`) | n/a | Filtered out |
| Telegram prefix `[Telegram …]` and trailing `[message_id: …]` | n/a | Stripped (cribbed from PR #4120) |

**Importer:** `scripts/internal/migration/oc_session_import.py` — 482 lines. Two modes:

```bash
# Single file:
/opt/homebrew/Cellar/hermes-agent/*/libexec/bin/python3 \
  scripts/internal/migration/oc_session_import.py <path-to-oc-session.jsonl>

# Batch (filtered to Slack-channel sessions modified in last N days):
/opt/homebrew/Cellar/hermes-agent/*/libexec/bin/python3 \
  scripts/internal/migration/oc_session_import.py --slack-channels --days 90 [--limit 100] [--dry-run]
```

Uses Hermes' bundled python because `hermes_state.SessionDB` is only importable from `/opt/homebrew/Cellar/hermes-agent/<ver>/libexec/lib/python3.14/site-packages/hermes_state.py`. Idempotent (skips sessions whose `oc_<uuid>` row already exists).

**PR #4120 comparison:** I cribbed PR #4120's role mapping, reasoning extraction, telegram-prefix stripping, and orphan-detection logic, but rewrote it as a standalone script because the PR has been open since 2026-03-31 with no reviews, was tested only on 4 sessions, *crashes* against the real `SessionDB.create_session()` signature (it passes a non-existent `started_at` kwarg — caught and fixed during this smoke test), and is bundled inside `hermes claw migrate` which would force an all-or-nothing migration. Standalone script lets us run filtered imports without touching the rest of the OC → Hermes migration path.

**Smoke-test target:** the live session at `~/.openclaw/agents/main/sessions/9b3888c2-0d5c-4354-ae99-8ef7b1745f09-topic-1780328402.555399.jsonl` — Slack thread C0ABMV03NJF/1780328402.555399 (Minh's "single-channel guest limits" question, with PNG screenshot + `web_search` tool call + `read`/`edit`/`gateway`/`honcho_search_messages` tool chains).

**Result (snapshot at 2026-06-02 00:04 SGT):**
- 1 session inserted as `oc_9b3888c2-0d5c-4354-ae99-8ef7b1745f09`, source `openclaw-slack`, model `claude-opus-4-7`, started_at = 2026-06-01T15:40:42Z (matches OC header)
- 33 messages (2 user + 15 assistant + 16 tool); `tool_call_count = 14` correctly aggregated by SessionDB triggers
- 1 image file copied to `~/.hermes/image_cache/oc/9b3888c2…/1bd7f006….png` (the inline screenshot reference), inline `[image: <path>]` ref added to the user message content
- FTS5 search verified: `messages_fts MATCH 'single channel guest'` returns the right rows; `messages_fts_trigram MATCH 'F0B7A7DVA9H'` (Slack file id) also hits
- `hermes sessions list --source openclaw-slack` and `hermes sessions list` both show the imported session in CLI output (alongside Lily's native sessions). Lily's runtime `session_search` tool reads the same SQLite/FTS5 indexes — should surface this session for the same queries during a real turn.

**Known limitations / TBD for the batch run:**
1. *Live-file drift:* the smoke-test target was Minh's *currently active* session, so the file kept growing during the import. Count discrepancy (35 source messages → 33 imported) is just snapshot-timing, not data loss. For the batch run, that's not an issue (filtering to closed sessions).
2. *Image dedupe:* the test session has two `MediaPath` entries pointing at the same underlying inbound file (Carnie + a cron echo); my importer copies only once (filename-based dedupe via `dest.exists()` check) but emits the `[image: ...]` ref twice. Cosmetic; FTS still works.
3. *Hermes' `messages_fts` triggers* run synchronously on `INSERT`, so a batch of ~2000 sessions will take noticeable wall time — estimate from this test: ~50ms per session including FTS, so ~1–10 min for the full filtered batch.
4. *No reverse mapping yet:* if Lily wants to *resume* an imported OC session (i.e. continue the conversation), her gateway won't know how to load the `oc_` session. That's by design — OC sessions are archival. If we want resumability later, we'd add a per-session metadata file that maps `oc_<uuid>` → OC `cwd` + thread, but it's not in scope.
5. *Trajectory files (`.trajectory.jsonl`) are NOT imported.* They have richer telemetry (per-event reasoning, billing, latency) but are 14k files. State.db is for conversation content, not raw telemetry. Keep them as cold archive.
6. *Batch ETA:* before triggering the real batch, count Slack-channel sessions in last 90 days: `ls ~/.openclaw/agents/main/sessions/*-topic-*.jsonl | grep -v trajectory | wc -l` gave ~2000 candidates last time we sampled. At ~50ms/session that's ~100s of wall time; image-cache copy adds maybe 5–20 MB depending on attachment rates.

**Next decision for Minh:**
- (a) run the batch (`--slack-channels --days 90`) and call P4 done
- (b) tighten the filter first (smaller window or specific channel filter)
- (c) inspect one or two more imported sessions manually before committing to a batch
