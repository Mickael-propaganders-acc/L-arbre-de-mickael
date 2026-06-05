# Honcho Integration

*Last verified: 2026-05-20*

Honcho — AI-native memory with dialectic reasoning. Managed by Plastic Labs.

> **[CUSTOM]** This file documents the Honcho plugin setup, reasoning level patch, and bulk upload scripts. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Known Bugs & Workarounds

### `agent_end` hook silently blocked → no conversation ingestion (2026-05-19) — RESOLVED

**Status:** resolved (config fix applied; backfill in flight via task 681)
**Symptom:** Gateway log on every startup spammed `typed hook "agent_end" blocked because non-bundled plugins must set plugins.entries.openclaw-honcho.hooks.allowConversationAccess=true (plugin=openclaw-honcho)`. Twice per restart (once per `agent_end` hook registered by the plugin). Honcho peer card and observations stopped updating from new conversations — silent ingestion failure.
**Affects:** OpenClaw 2026.5.x (since #71221 landed) + `@honcho-ai/openclaw-honcho` 1.4.1 (any version of the plugin that registers `agent_end` hooks). Originally caught 2026-05-19 while investigating peer card staleness during hermes-agent migration analysis.

**Mechanism:** OpenClaw 2026.5.x added a security gate (PR #71221) requiring non-bundled plugins to explicitly opt in to read raw conversation content via the `agent_end` hook. Without `plugins.entries.openclaw-honcho.hooks.allowConversationAccess=true`, the gateway registers the plugin but silently blocks its conversation-reading hooks. Plugin loads, peer-create still works (no conversation needed), but `agent_end` (the hook that persists each completed turn to Honcho) is dropped — meaning every new conversation since the gate landed has been writing nothing to Honcho. The auto-injected `## User Memory Context` block stayed populated from old conclusions, masking the silent failure.

**Workaround:** Added `"hooks": { "allowConversationAccess": true }` to `~/.openclaw/openclaw.json` → `plugins.entries.openclaw-honcho`. Config-only fix, no patch needed. Backup at `~/.openclaw/openclaw.json.bak.pre-honcho-hook-fix`.

**Obsolescence signal:** When the plugin is reinstalled or upstream sets `hooks.allowConversationAccess` in its plugin manifest by default (i.e. when `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/openclaw.plugin.json` declares the hook as a manifest field rather than requiring user opt-in), drop the config entry. Check by removing the field, restarting gateway, and verifying no `agent_end blocked` errors in `/tmp/openclaw/openclaw-*.log`.

**Downstream effect:** Conversations between approximately gateway version 2026.5.x adoption (~weeks ago) and 2026-05-19 16:32 SGT did not flow into Honcho. Combined with the earlier `buildSessionKey()` overflow (resolved separately), the cumulative ingestion gap runs roughly *late March → May 19 2026*. OpenClaw session JSONLs in `~/.openclaw/agents/main/sessions/` retain the full record.

**Backfill (task 681):** `scripts/honcho-ingest-v3.py` reads JSONLs, ports the live plugin's content-cleaning verbatim, classifies sessions (cron / subagent / thread / slack-topic / slack-cron / chat / openclaw-session) and re-ingests with canonical peer names (`minh`, `agent-carnie`, etc. via `~/.honcho/openclaw-peers.json`). Default skips `cron` (15,540 noise sessions); keeps `slack-cron` (133 daily-reviews / nudges where the agent actually posted). Full run target: ~1,611 sessions / ~23,722 messages. See [Full Re-Ingest from JSONLs (v3)](#full-re-ingest-from-jsonls-v3--) section.

---

### Honcho context fetch returns malformed JSON in gateway only (2026-05-10 → 2026-05-20) — RESOLVED

**Status:** resolved. No occurrences in gateway logs for 2026-05-19 or 2026-05-20. Plugin upgraded to 1.5.0 (and SDK to ^2.0.0) sometime between 2026-05-10 and 2026-05-20 — the bug went silent in that window. Believed-cause: SDK 2.1.1 → newer was the noisy actor; the fetch/brotli interaction no longer surfaces after upgrade.
**Original symptom (now gone):** Gateway log spammed `Failed to fetch Honcho context: SyntaxError: Unexpected token '', "@\u0080{"id":""... is not valid JSON` every ~2 min on `pocket-webhook-processor` cron ticks.
**Verification 2026-05-20:** `grep -c 'is not valid JSON' /tmp/openclaw/openclaw-2026-05-{19,20}.log` → 0 / 0. Cron is still firing every 2 min, so the absence of errors is meaningful, not just lack of triggering load.

**Replaced by:** A *new* symptom appears in current logs — `Failed to fetch Honcho context: TimeoutError: Request timed out after 30000ms` on `before_prompt_build` (15s budget) and `agent_end` (30s budget) hooks. ~21 occurrences 2026-05-19, ~11 already today by 12:00 SGT. This is upstream Honcho API latency, not a parse/encoding bug — `curl` direct to the API returns in ~0.8s, so most calls succeed, but the long-tail >30s exceeds the hook budgets. Distinct from the resolved JSON bug; tracked separately if it gets worse.

---

### buildSessionKey() overflows 100-char SDK validator (2026-05-10 → 2026-05-20) — RESOLVED

**Status:** resolved upstream in plugin 1.5.0. Local patch archived to `~/.openclaw/patches/archive/openclaw-honcho-1.4.1-session-key-truncate.patch` on 2026-05-20.
**Resolution:** Plugin 1.5.0 rewrote `buildSessionKey()` entirely. New impl deterministically hashes `agentId\0normalizedSessionKey` to a 24-char SHA-256 digest and assembles `<sessionClass>[-<provider>]-<agentId>-<digest>` — bounded length by construction (typical ~30-40 chars, well under 100). Different approach than PR #76 / closed PR #94 (which preserved a head segment), but same goal: bounded session IDs. PR #76 still shows OPEN against the old 1.4.1 codebase but is effectively superseded.
**Verification 2026-05-20:** Test against the longest realistic cron sessionKey (`cron:e0a3b909-...:scheduled:2026-05-10`) → output `unknown-main-4379e4e6c0c8465c6de97164` (37 chars). Confirmed Honcho ingest is live: most recent session in workspace was created 2026-05-20 03:01 UTC (~2h ago).

**Historical detail below preserved for context.**

**Status (historical):** active (local patch applied)
**Symptom:** Gateway log spams `Failed to fetch Honcho context: [{"code": "too_big", "maximum": 100, "message": "Session ID can be at most 100 characters"}]` every ~2 min. No new sessions written to Honcho since ~2026-03-25 — auto-injected `## User Memory Context` block has been silently empty for ~6 weeks.
**Affects:** `@honcho-ai/openclaw-honcho` 1.4.1 (and earlier with same `buildSessionKey` impl), `@honcho-ai/sdk` >=2.x with `RESOURCE_NAME_PATTERN` enforcing `max(100)`.

**Mechanism:** `dist/helpers.js → buildSessionKey()` returns `${sessionKey}-${messageProvider}` with no length cap. OpenClaw cron sessions are formatted `agent:main:cron:<uuid>:run:<uuid>` = 93 chars. After dash-substitution + `-${provider}` (e.g. `-unknown` = 8 chars), result = 101 chars. Subagent-nested keys (`...:subagent:<uuid>`) overflow further. Honcho SDK's client-side Zod validator rejects the request before it goes out, so peer-create succeeds (no session_id) but every session/message/context call fails silently.

**Workaround:** Local patch at `~/.openclaw/patches/openclaw-honcho-1.4.1-session-key-truncate.patch`, applied directly to `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/dist/helpers.js`. When sanitized output >100 chars, truncate to 83-char head + `-` + 16-char SHA-256 hash of full sanitized key. Deterministic, collision-resistant, preserves leading lineage. Mirrors upstream PR #76 / closed PR #94.

**Upstream tracking:**
- [Issue #87](https://github.com/plastic-labs/openclaw-honcho/issues/87) (open) — same bug filed by another user
- [Issue #86](https://github.com/plastic-labs/openclaw-honcho/issues/86) (open) — also same bug, complementary detail
- [Issue #89](https://github.com/plastic-labs/openclaw-honcho/issues/89) (open) — companion: `/new` and `/reset` don't propagate `messageProvider`, fallback to `"unknown"` (longer string, worsens overflow)
- [PR #76](https://github.com/plastic-labs/openclaw-honcho/pull/76) (open) — fix by clifton (sha1+truncate, same approach)
- [PR #94](https://github.com/plastic-labs/openclaw-honcho/pull/94) (closed without merge, 2026-05-08) — fix by astra-openclaw. Closed because @ajspig is doing a broader refactor of session construction.

**Obsolescence signal (historical, now triggered):** Reinstall plugin via `openclaw plugins install @honcho-ai/openclaw-honcho`. If `dist/helpers.js → buildSessionKey()` already enforces a length cap (look for `HONCHO_SESSION_ID_MAX`, `createHash`, or `slice(0, 100)`), drop the local patch. ✅ Triggered 2026-05-20 — `SESSION_ID_DIGEST_LEN = 24` constant + `createHash('sha256')` now present in 1.5.0.

---

### contracts.tools manifest missing (2026-05-10 → 2026-05-20) — RESOLVED

**Status:** resolved upstream in plugin 1.5.0. Local patch archived to `~/.openclaw/patches/archive/openclaw-honcho-1.4.1-contracts-tools.patch` on 2026-05-20.
**Symptom (historical):** OpenClaw 2026.5.2+ rejected plugin tools at registration because plugin manifest didn't declare `contracts.tools`. The 7 agent-callable tools (5 `honcho_*` + `memory_search` + `memory_get`) were silently unavailable until manifest was patched in-place.
**Resolution:** Plugin 1.5.0 ships manifest with `contracts.tools` listing all 7 tools.
**Verification 2026-05-20:** `cat ~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/openclaw.plugin.json` → `contracts.tools: [honcho_session, honcho_context, honcho_search_conclusions, honcho_ask, honcho_search_messages, memory_search, memory_get]`. Upstream PR #90 still shows OPEN but is effectively superseded by a different fix path.

## Overview

Honcho provides cross-session user modeling via a "dual-peer" architecture. Both the user (Minh) and each agent get persistent Representations built from conversation history. The Deriver extracts facts asynchronously; the Dreaming agent consolidates patterns across sessions in the background.

Installed as a plugin alongside the built-in memory system. The `memory` slot in openclaw.json is not set — Honcho operates as a standalone plugin with its own hooks. Workspace files (SOUL.md, USER.md, etc.) are NOT replaced and still load as project context.

## Setup

- **Plugin:** `@honcho-ai/openclaw-honcho` v1.5.0 (upgraded from 1.4.1 between 2026-05-10 and 2026-05-20)
- **SDK:** `@honcho-ai/sdk` ^2.0.0 (per plugin's package.json)
- **Location:** `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/`
- **API endpoint:** `https://api.honcho.dev` (server is on `/v3/...` paths; API has migrated from /v2 — plugin handles routing internally)
- **Workspace ID:** `openclaw`
- **Owner peer:** `owner` (the human side; auto-created)
- **Agent peer:** `agent-main` (maps to OpenClaw agent `main`)
- **Agent peer:** `agent-carnie` (Carnie's accumulated AI-side representation; canonical OpenClaw agent peer)
- **Agent peer:** `lily-the-lictor` (Hermes-side agent peer, registered 2026-05-23 for OpenClaw→Hermes migration soak; metadata: kind=ai_agent, surface=hermes, slack_user_id=U0B5W4653RS, slack_bot_id=B0B5UARJK6V, slack_app_id=A0B5L1XMH19, created_via=openclaw-to-hermes-migration-task-693)
- **Slack-user peer:** `U08HLS86GJK` (Minh's Slack user id; auto-seeded on inbound Slack messages with `autoSeeded: true, channelPeerId: U08HLS86GJK`)
- **Group-chat human peers:** `zac`, `jayden`, `allen`, `mia` (other humans who appear in shared channels)
- **API key:** stored in 1Password ("Honcho API Key") and `openclaw.json` env section as `HONCHO_API_KEY`
- **Config:** `~/.openclaw/openclaw.json` → `plugins.entries.openclaw-honcho.config` (apiKey references `${HONCHO_API_KEY}` from env)

**Per-host status (2026-05-10):**

| Host | Plugin installed | Slot | Status |
|------|------------------|------|--------|
| Carnie Mac mini | v1.5.0 (no local patches) | `openclaw-honcho` | active, all 3 prior bugs resolved upstream as of 2026-05-20 |
| Peter Mac mini | NOT installed (uninstalled 2026-05-10) | none | intentionally memory-less; uninstall removed plugin dir, install record, allowlist entry, `op-honcho-api` provider, and `HONCHO_API_KEY` from `.env.op` |

**Direct API check (bypasses plugin):**
```bash
# List peers
curl -sS -X POST "https://api.honcho.dev/v3/workspaces/openclaw/peers/list" \
  -H "Authorization: Bearer $HONCHO_API_KEY" -H "Content-Type: application/json" -d '{}'
# Search
curl -sS -X POST "https://api.honcho.dev/v3/workspaces/openclaw/search" \
  -H "Authorization: Bearer $HONCHO_API_KEY" -H "Content-Type: application/json" \
  -d '{"query":"YOUR_QUERY","limit":5}'
# Get peer card
curl -sS -X GET "https://api.honcho.dev/v3/workspaces/openclaw/peers/U08HLS86GJK/card" \
  -H "Authorization: Bearer $HONCHO_API_KEY"
```

## What's Ingested

### Automatic (every conversation)
Every message (user + agent) passing through OpenClaw's gateway is persisted to Honcho after each AI turn. Platform metadata is stripped.

### Bulk Upload (initial + periodic sync)
Bulk upload was done via `scripts/honcho-bulk-upload.py` and `scripts/honcho-upload-batch.cjs`. No automated sync script exists yet.

**User/Owner peer** (content about Minh):
- `USER.md` — identity, preferences, context
- `log/daily/*.md` — 103 files, ~1 MB of Desktop session logs (richest signal)
- `log/diary/*.md` — 18 files, Claude's diary entries
- `tasks/todo.csv` + `tasks/done/todo-done.csv` — task history
- `tasks/task-files/` + `tasks/done/task-files-done/` — task execution logs

**Agent/Self peer** (content about the agent ecosystem):
- `SOUL.md` — agent identity and philosophy
- `AGENTS.md` — workspace conventions
- `architecture/*.md` — platform references, infra docs

### Not Uploaded
- `archive/` — legacy/deprecated content, low signal
- Binary files, images
- `ehoy-data/` — separate repo with LFS, too large

## Pricing

- **Ingestion:** $2/million tokens
- **get_context():** Free, unlimited, ~200ms (called every turn)
- **Dialectic .chat() queries:** $0.001 (minimal) to $0.50 (max) per query
- **Dreaming:** Currently free
- **Free credits:** $100 on signup

Initial ehoy upload: ~2.9M tokens ≈ $5.80 one-time.
Ongoing daily sync: ~5k tokens/day ≈ $0.01/day.

## Tools Available to Agents

| Tool | Type | Cost | Use For |
|------|------|------|---------|
| `honcho_context` | Data | Free | Quick peer card (`detail='card'`) or full representation (`detail='full'`) |
| `honcho_search_conclusions` | Data | Free | Semantic vector search over derived conclusions about the user |
| `honcho_search_messages` | Data | Free | Hybrid semantic + full-text search across ALL session messages |
| `honcho_session` | Data | Free | Current session history + summary (not cross-session) |
| `honcho_ask` | Q&A | ~$0.001–$0.50 | Dialectic reasoning — `depth='quick'` (medium reasoning) or `depth='thorough'` (max reasoning) |

**Reasoning levels (patched 2026-04-01):** `quick` maps to Honcho `medium`, `thorough` maps to `max`. Patch location: `~/.openclaw/extensions/openclaw-honcho/dist/tools/ask.js`.

## Architecture: What Gets Auto-Injected

On every turn, the `context` hook fires and appends to the system prompt (~2000 token budget):
1. **Agent's peer card of the owner** — key facts list (agent-main's local card of owner peer)
2. **Agent's representation of the owner** — broader context from derived conclusions
3. **Session summary** — compressed earlier messages in current conversation

This is the "User Memory Context" block agents see every session. It's a lossy summary — the on-demand tools (search, ask) access the full depth.

**Two separate peer cards exist:**
- `owner.getCard()` — Honcho's global card of the owner (28 entries)
- `agent.getCard(owner)` — the agent's local card of the owner (35 entries) — **this is what gets auto-injected**

## Troubleshooting: Wrong Conclusions

Honcho's reasoning has multiple layers, and they can disagree:
- **Explicit observations** — direct facts extracted from messages
- **Deductive conclusions** — logical inferences from premises
- **Inductive conclusions** — patterns across multiple messages
- **Abductive conclusions** — simplest explanations for behavior
- **Peer card** — summary layer that agents see every turn

**The peer card can be stale even when deeper reasoning is correct.** Example (2026-04-01): The peer card had a wrong priority hierarchy ("Social Urgency > Intellectual Interest") while the deductive/inductive layers correctly identified it as threshold-gated with intellectual interest as the real default driver.

**To fix wrong peer card entries:**
```js
// Node.js with the Honcho SDK
const h = new Honcho({ apiKey, baseURL: 'https://api.honcho.dev', workspaceId: 'openclaw' });
const owner = await h.peer('owner');
const agent = await h.peer('agent-main');

// Get the agent's card of the owner (what gets auto-injected)
const card = await agent.getCard(owner);
console.log(card); // find the wrong entry index

// Fix and write back
card[INDEX] = 'CORRECTED TEXT';
await agent.setCard(card, owner);
```

**To fix wrong owner peer card entries:** Same pattern but `owner.getCard()` / `owner.setCard(card)`.

**Snapshots:** Periodic snapshots of cards and representations are stored in `ehoy-data/processed/honcho/snapshot/` for auditing drift.

## Architecture Notes

- Honcho is additive — SOUL.md/USER.md/AGENTS.md still load as project context
- The plugin handles subagent awareness: parent agents observe subagent sessions
- Config: `ownerObserveOthers: false` — controls whether the owner peer observes subagent sessions (currently disabled)
- Self-hosted option available via `docker compose up` from the Honcho repo
- Data is exportable via SDK (conclusions, peer cards, representations)
- Token batching: reasoning triggers after ~1000 tokens of pending messages per peer, not per-message

## Peer Naming (Slack ID → canonical name) <!-- [CUSTOM] -->

By default the plugin uses raw Slack user IDs (e.g. `U08HLS86GJK`) as peer IDs in Honcho. To get human-readable peers (`minh` instead of `U08HLS86GJK`, `agent-carnie` instead of `agent-main`), the plugin reads two override surfaces — both are first-party, no patches:

### Participant peers — `~/.honcho/openclaw-peers.json`

The plugin reloads this file on restart (`peers.js` → `resolveParticipantPeerId`). The file maps `sender_id → peer_id`:

```json
{
  "version": 1,
  "defaultUnknownPolicy": "per-sender",
  "peers": {
    "U08HLS86GJK": "owner",
    "U08KU4KTXMF": "owner",
    "U0AJDL5FAE7": "allen",
    "U0AKXB4AL4X": "mia"
  }
}
```

**Critical: Minh maps to `owner`, not a separate `minh` peer.** The plugin uses `peer:owner` as its DM/no-sender-ID fallback. If Minh's Slack ID mapped to a separate `minh` peer, Slack messages would land on `minh` while DMs/TUI would land on `owner` — splitting Minh's identity across two peers. The plugin's auto-injected `## User Memory Context` block reads from `owner.getCard()`, so everything funnels there. Other humans (Allen, Mia, etc.) get their own canonical peers.

- `defaultUnknownPolicy: "per-sender"` — unknown senders get their own peer (sender_id sanitized). `"owner"` would collapse them all into the owner peer (legacy contract; only used if you want everyone to merge).
- Same Slack ID maps to one peer_id. Different sender_ids can map to the *same* peer_id (e.g. `U08HLS86GJK` and `U08KU4KTXMF` both → `owner`), which is how cross-workspace identity merging works.
- Restart is needed to pick up file changes (`openclaw gateway restart`).
- File location override: `$OPENCLAW_HONCHO_PEERS_FILE`.

### Agent peer — workspace metadata `agentPeerMap`

The plugin's `getAgentPeer(agentId)` (in `state.js`) resolves the agent's peer ID in this order:

1. `state.agentPeerMap[agentId]` (in-memory + persisted in workspace metadata)
2. Search all peers, find one whose `metadata.agentId === agentId`
3. Fallback: `agent-${id}` (e.g. `agent-main`)

To rename `agent-main` → `agent-carnie` without touching the plugin: create the peer manually with metadata `{agentId: "main"}`, and the plugin will discover it on next turn via step 2:

```python
from honcho import Honcho
h = Honcho(api_key=..., workspace_id="openclaw")
p = h.peer("agent-carnie")
p.set_metadata({"agentId": "main"})
```

Future turns will route through `agent-carnie` automatically.

### Original sender ID is preserved

When a message is ingested, the plugin's `extractSenderId()` extracts the Slack U-ID from the `Conversation info` envelope block *before* `cleanMessageContent()` strips that block. The peer attribution uses the mapped name (e.g. `minh`), but the raw `sender_id` is still inside Honcho:

- *Session metadata* — `participantSenderId: "U08HLS86GJK"` (last active sender on the session)
- *Participant peer metadata* — `channelPeerId: "U08HLS86GJK"` (set on first contact)
- *Per-message metadata* — the v3 ingest script also records `original_sender_id` on each Honcho `Message.metadata`

So we get both: queryable canonical names *and* reverse-lookup to raw Slack IDs when needed.

## Full Re-Ingest from JSONLs (v3) <!-- [CUSTOM] -->

`scripts/honcho-ingest-v3.py` is a full re-ingest script for nuking the Honcho workspace and replaying OpenClaw session JSONLs with proper peer attribution.

**Why this exists:** ~Mar 25 → May 19 2026 had two overlapping ingest bugs (`buildSessionKey()` overflow + `agent_end` hook gated by `allowConversationAccess`). Conversations during that window never landed in Honcho. The v3 script does a clean re-ingest from the raw OpenClaw session JSONLs.

**Plugin parity:** Cleaning / extraction logic is ported verbatim from `@honcho-ai/openclaw-honcho/dist/helpers.js`:

- Skip everything except `role: user` / `role: assistant` (no `toolResult`, no `system`, no `model_change`).
- Strip leading timestamp prefix injected by `injectTimestamp`.
- Strip 6 sentinel block types: `Conversation info`, `Sender`, `Thread starter`, `Replied message`, `Forwarded message context`, `Chat history since last reply` (all `(untrusted metadata)` variants).
- Strip Honcho's self-injected `<honcho-memory>...</honcho-memory>` tags + HTML comments (prevent feedback loops).
- Strip leading reply directive tokens (`[[reply_to_current]]`, `[[reply_to:xxx]]`).
- Strip trailing `Untrusted context (metadata...)` blocks containing `<<<EXTERNAL_UNTRUSTED_CONTENT>>>` / channel metadata.
- Apply `DEFAULT_NOISE_PATTERNS` filter: `HEARTBEAT_OK`, `A scheduled reminder has been triggered`, `Execute your Session Startup sequence now`, `Queued messages from`.

**Session classification:** Reads canonical `sessionKey` from the sibling `<id>.trajectory.jsonl` file (where the plugin gets it from `data.sessionFile` event). Falls back to content sniffing when no trajectory exists (older sessions): `[cron:` prefix → cron, `[Subagent Task]` → subagent, `Conversation info` sentinel → slack-topic.

**Buckets:** `cron`, `subagent`, `thread`, `slack-topic`, `chat`, `slack-cron`, `openclaw-session`. `slack-cron` is a v3-specific class: any cron session where the agent posted to Slack (detected via `"name":"message"` tool call, `slack.com` URL, or `"action":"send"`). These are kept by default because they're daily-reviews, post-flight nudges, and reminders Minh actually reads & responds to.

**Default skip:** `--skip-classes cron` (15,540 sessions, mostly pocket-webhook-processor and heartbeat noise). Override with `--skip-classes none` to include everything, or extend with `--skip-classes cron,subagent`.

**Volume (as of 2026-05-20 dry-run):**

| Class | Count | Default Action |
|-------|-------|----------------|
| `cron` | 15,540 | **SKIPPED** |
| `slack-topic` | 585 | kept |
| `subagent` | 488 | kept |
| `openclaw-session` | 281 | kept (small free-form sessions) |
| `slack-cron` | 133 | kept |
| `thread` | 113 | kept |
| `chat` | 11 | kept |
| **Total kept** | **1,611 sessions / 23,722 msgs** | |

**Run:**

```bash
cd ~/local/ehoy
source .venv-honcho/bin/activate
op run --env-file=$HOME/.openclaw/.env.op -- python3 scripts/honcho-ingest-v3.py --full
```

Flags:
- `--dry-run` — don't write to Honcho, print stats
- `--file <path>` — ingest one JSONL
- `--dir <path>` — ingest a directory of JSONLs
- `--full` — ingest both `~/.openclaw/agents/main/sessions/` and `~/.openclaw/agents-archive/vps-pre-migration/sessions/`
- `--skip-classes <list>` — comma-separated classes to skip (default `cron`, use `none` to keep everything)

**Validated against natural-plugin output** on Slack thread `9fed809b` (2026-05-20): 0 plugin messages missing from v3 output, 2 messages in v3 missing from plugin (real Minh messages dropped by plugin during `agent_end` errors — v3 is actually more complete). Cleaned content byte-identical.

### Backfill peer mapping table (canonical)

The v3 script ships with a hardcoded `SLACK_ID_TO_PEER` table. To sync the plugin to use the same names going forward, edit `~/.honcho/openclaw-peers.json` to match. Source of truth lives in `tasks/task-files/00000681-honcho-nuke-and-restart.md` — keep both files in sync when adding new people.

## Dependencies

- Requires network access to `api.honcho.dev`
- Plugin depends on `@honcho-ai/sdk` (installed in plugin's node_modules)
- No impact on existing Tailscale node access, cron, or other OpenClaw features

## References

- Honcho docs: https://docs.honcho.dev
- Plugin repo: https://github.com/plastic-labs/openclaw-honcho
- Honcho SDK: https://github.com/plastic-labs/honcho
- Dashboard: https://app.honcho.dev
- Plastic Labs blog: https://blog.plasticlabs.ai
