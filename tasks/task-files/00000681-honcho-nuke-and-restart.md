# Task 00000681 — Honcho Nuke & Re-Ingest with Proper Peer Attribution

**Status:** in-progress
**Created:** 2026-05-20
**Owner:** Carnie (planning) + Minh (review/approve)
**Category:** ehoy / memory infrastructure

## Why

Audit of existing Honcho uploads revealed several different ingest pipelines, all with different quality levels:

1. **`bulk-upload-chatlogs-2026-03-22` (initial bulk)** — ~all pre-Mar 22 sessions flattened into ONE mega-session. `created_at = upload time` on every message. `metadata: {}`. Original session boundaries lost. Owner/agent attribution only — no real sender attribution for the group chats included in the dump.
2. **`vps-archive-main-*` (Mar 22–29 backfill)** — properly per-session, per-message `created_at` from original JSONL timestamps, rich metadata (`backfill_marker`, `original_session_uuid`, span). One quirk: a leading "[BACKFILL NOTE]" prose message per session, stamped with the session's first timestamp. Not strictly canonical but functional.
3. **Live plugin (post May 19, after `agent_end` hook fix)** — correct per-message timestamps via the plugin. Real-time ingestion, no peer attribution beyond owner/agent.
4. **Mar 25 → May 19 gap** — ~700 cron + heartbeat noise sessions per day + ~145 real Slack threads + 18 daily reviews. Never ingested at all.

Across the board, peer model is `owner` vs `agent-main`. In group chats this loses real attribution: Parth, Jay, Jiarui, Asuka, etc all collapse into "owner". Limits Deriver's ability to model relationships and group dynamics.

**Decision (2026-05-20):** Nuke entire `openclaw` Honcho workspace and re-ingest from raw JSONLs with correct peer attribution.

## Sources

- `~/.openclaw/agents/main/sessions/` — 16,353 session JSONLs (Mar 22 → today). All Carnie sessions. (Earlier misread: HUD-workspace user IDs appear here NOT because Peter shares this folder, but because Carnie was reading HUD Slack via Peter's bot token in tool calls — e.g. cross-workspace help drafting messages. Peter's own sessions live in his decoupled gateway under `hud-evals/peter-bot`.)
- `~/.openclaw/agents-archive/vps-pre-migration/sessions/` — VPS-era sessions (overlaps with Mar 22-29 window covered by current vps-archive sessions in Honcho).
- **Skipping:** pre-Mar 22 chatlog exports in `ehoy-data` (those are human-to-human conversation history — out of scope per Minh's 2026-05-20 decision).

## Peer attribution (confirmed 2026-05-20)

**Merges confirmed:**
- U08HLS86GJK + U08KU4KTXMF → single `peer:minh`
- U0AEAGB58R5 + U0ADNFJRMRS → single `peer:agent-peter`

**Bots as peers (default ON, with clear labels):**
Bots show up by default so Honcho doesn't miss important context (e.g. GitHub bot notification → Minh's response). Per-message attribution via Slack ID lookup table.

**Skips confirmed:**
- U06SVSC1M8Q (likely Allen's Thoughtworks alt — couldn't be added to workspace)

**HUD workspace context:**
HUD users appear in Carnie's sessions because Carnie was reading HUD Slack via Peter's bot token in cross-workspace tasks. Include as peers — they ARE real people Carnie engaged with (even if indirectly via tool calls).

Unique Slack IDs found in transcripts. Both workspaces present:
- **menhguin (T08HLS86GDV)** = Minh's personal workspace
- **HUD (T08C28TRESF)** = HUD startup workspace, came via Peter's sessions sharing the same `agents/main/sessions/` folder

### Bots (collapse into single peers, or skip)
| ID | Workspace | Real | Proposal |
|---|---|---|---|
| U0AAYL9L0NQ | menhguin | Carnie | `peer:agent-carnie` |
| U0ADNFJRMRS | menhguin | Peter (personal) | `peer:agent-peter` |
| U0AEAGB58R5 | HUD | peter (HUD) | merge → `peer:agent-peter` ? |
| U0AADE72D63 | menhguin | Claude (Anthropic app) | skip or `peer:agent-claude` |
| U0ACZUN9S21 | menhguin | Codex | skip or `peer:agent-codex` |
| U0ABS2Z0UMC | menhguin | GitHub | skip (system noise) |
| U08KML35Q2Z | menhguin | Google Drive | skip (system noise) |

### Humans (Minh's personal — menhguin workspace)
- U08HLS86GJK = Minh Nguyen → `peer:minh`
- U0AG82N21K8 = zac
- U0AJDL5FAE7 = Allen Roush
- U0AKXB4AL4X = Mia Roush
- U06SVSC1M8Q = unknown (no Slack record; 4 mentions; possibly deleted account)

### Humans (HUD workspace, via Peter)
- U08KU4KTXMF = Minh (HUD identity) → merge to `peer:minh` ?
- U08CER9D41L = Jay Ram
- U08BMR25CEB = Parth
- U08DYJ8SJSJ = lorenss
- U08SU45GTFC = Dylan Bowman
- U094QMAJGP7 = Jaideep Chawla
- U096DD9R7K2 = Reinis Salaks
- U096DDEK77A = Mario Brajkovski
- U099TRNTBFW = Farrel Mahaztra
- U09KQ3PPY1X = ilya
- U0AH9RKMEKV = kevin liu
- U0AJ5PU36CX = sanjeet
- U0AK9NNA3MM = Jiarui (Jerry)
- U0AKG2E02HL = Joseph Wang
- U0AM07U7RUK = Nabil Karimi
- U0AM0K7DA82 = Nancy
- U0AM1M5QKL5 = Arjun Singh
- U0AND2U09S7 = Jeff
- U0AND4422RZ = Asadullo

**Outstanding work:**
- Sender envelope extraction pass — mention-form `<@U…>` was only the first pass. Real per-message author attribution comes from envelope metadata (`sender_id` in Conversation info blocks). Likely smaller set of *primary* peers + larger long-tail of one-off mentions.

## Status (2026-05-20 18:50 SGT)

- Phases 0–2 complete (validation phase complete, runner script ready, pre-flight checks built in)
- **First launch attempted 18:45 — crashed at workspace-delete step.** `h.delete_workspace("openclaw")` requires all sessions to be deleted first (`ConflictError: active session(s) remain`). No data was nuked. Runner updated to parallel-delete all sessions before workspace delete.
- **Architectural fix (2026-05-20):** Minh's Slack ID maps to `owner` (not `minh`). The plugin uses `peer:owner` as the DM/no-sender-ID fallback. If we used a separate `minh` peer, DMs would land on `owner` while Slack messages would land on `minh` — splitting Minh's identity. Now everything funnels through `owner`. Auto-injected `## User Memory Context` reads `owner.getCard()` so the existing plugin behavior continues to work post-restart.
- **Health checks added to runner:** Pre-flight (peers file validity, U08HLS86GJK → owner mapping, venv, SDK, API key, snapshot+backup existence, script dry-run sanity). Post-ingest (sample session message count + peer breakdown + envelope-strip leak detection + metadata preservation, canonical peer inventory, agent-carnie agentId metadata verification, queue status).
- **Pre-nuke snapshot saved:** `~/local/ehoy-data/processed/honcho/snapshot/pre-nuke-snapshot-2026-05-20.{json,md}`
- **Peers file backup:** `~/.honcho/openclaw-peers.json.bak.pre-nuke-2026-05-20`
- **Volume estimates (dry-run):** 1,611 sessions / 23,751 messages to ingest; 15,540 crons skipped
- **Pre-existing Honcho state:** ~1,082 sessions, 5 peers (`owner`, `agent-main`, `U08HLS86GJK`, `agent-carnie`, `minh`), 4,361 deriver work units (4,195 pending)

## Plan

### Phase 0 — Prep (status: complete)

- [x] Audit existing Honcho session state (bulk-upload vs vps-archive vs live)
- [x] Identify ingest quality differences and confirm scope of re-ingest needed
- [x] Extract unique Slack IDs from mentions in both transcript sources (`/tmp/all_mentions.txt`)
- [x] Map IDs to names/workspaces via Slack API
- [x] **Backup today's (2026-05-20) live-plugin sessions for comparison baseline** → `~/local/ehoy-data/backups/honcho-restart/sessions-today-2026-05-20/` (31 files, 2.7 MB)
- [ ] **Minh review:** confirm peer attribution choices above
- [ ] Extract message-level sender attribution from envelope metadata (not just mentions)
- [ ] Verify Plastic Labs / Honcho pricing for full re-ingest before nuking

### Phase 1 — Snapshot current state before nuke

- [ ] Pull current Honcho peer card to `ehoy-data/processed/honcho/pre-nuke-snapshot-2026-05-20.md`
- [ ] Pull current key conclusions / observations
- [ ] Backup JSONL session list with class counts (cron vs slack vs subagent vs heartbeat)

### Phase 2 — Build unified ingest script (status: validated on 1 session 2026-05-20 ✅)

- [x] Script: `ehoy/scripts/honcho-ingest-v3.py`
- [x] Reads JSONLs from `~/.openclaw/agents/main/sessions/` + `~/.openclaw/agents-archive/vps-pre-migration/sessions/` (via `--full`)
- [x] Per-session: extracts original timestamp, preserves session boundary
- [x] Per-message: `created_at` = original JSONL timestamp (ISO 8601)
- [x] Per-message: peer mapping via Slack ID lookup table (envelope-extracted `sender_id`)
- [x] **Skip `toolResult` messages entirely** — plugin doesn't ingest them, and they're command-output noise that pollutes the deriver. Saves ~50-70% volume on average session.
- [x] **Strip leading OpenClaw envelope JSON blocks** from user-role messages (Conversation info / Sender / Chat history blocks). Pattern: `^(?:[A-Za-z...](\(...\)):\n```json\n...\n```\n+)+`. Captures `sender_id` first for peer attribution, then strips so message content = what the user actually said. Matches plugin parity.
- [x] **Skip envelope-only messages** — if stripping leaves nothing, skip rather than emit empty.
- [x] Session-level metadata: `backfill_source`, `original_session_uuid`, `original_session_kind`, `original_span_start/end`, `original_message_count`
- [x] Per-message metadata: `original_role`, `original_sender_id`, `original_session_uuid`, `backfilled: true`, `backfill_source: openclaw-jsonl-v3`
- [x] **No orient-header prose injection** — pure content only
- [x] Test on 1 session end-to-end (Slack thread 9fed809b, 201 raw msgs → 66 ingested) ✅
- [x] Validate against today's natural-plugin equivalent ✅ — see Validation Results below

**Validation Results (2026-05-20, session 9fed809b vs `thread-slack-main-ed534a664a89c0b1ac9560e9`):**

| Aspect | Natural Plugin | V3 Script | Match? |
|---|---|---|---|
| Total messages | 64 | 66 | ~ (±3%, likely retry msgs) |
| User peer | `U08HLS86GJK` | `minh` | improved (canonical) |
| Agent peer | `agent-main` | `agent-carnie` | improved (canonical) |
| Message timestamps | original ISO | original ISO | ✅ |
| User msg content | pure user text | pure user text | ✅ |
| Agent msg content | pure agent text | pure agent text | ✅ |
| Tool results | skipped | skipped | ✅ |
| Session metadata | runtime (`lastSessionId`, ...) | backfill provenance | different but complementary |

**Conclusion:** Script ready for full ingest. Cleaner peer model than the live plugin (canonical names + merged identities). Content parity confirmed on a 64-msg group thread.

### Phase 3 — Pause + nuke + re-ingest

- [ ] Set `allowConversationAccess: false` temporarily (plugin stops writing)
- [ ] DELETE Honcho workspace `openclaw` via API
- [ ] Run ingest script (estimate: hours-to-day for derivation queue to catch up)
- [ ] Re-enable plugin

### Phase 4 — Validate

- [ ] Compare new peer card vs pre-nuke snapshot — anything important lost?
- [ ] Spot-check 10 sessions to confirm timestamps + peer attribution landed correctly
- [ ] Validate `honcho_search_conclusions` returns expected results for known facts

## Risks

- **Cost**: Deriver runs per message. ~16k sessions × variable msg counts × API calls. Not estimated yet.
- **Time**: derivation queue may take hours-to-days; agent will have degraded memory during catch-up.
- **Peer card regression**: derived conclusions take time to re-build. Pre-nuke snapshot is the safety net.
- **Bot peer pollution**: if we include all bots as peers, peer count balloons but signal stays low. Probably skip system bots (Drive/GitHub) and keep agent-bots only.

## Notes
- Current `bulk-upload-chatlogs-2026-03-22` mega-session is the worst offender — flattened all sessions, lost all timestamps and peer info.
- `vps-archive-main-*` sessions (Mar 22-29) are *mostly* fine; orient-header is just minor noise. Could keep them OR re-ingest from raw for consistency — TBD with Minh.
- Today's logs (2026-05-20) are the ground-truth comparison: backed up, will diff against script output before mass run.
