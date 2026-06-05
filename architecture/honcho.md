# Honcho Integration

*Last verified: 2026-04-03*

*Honcho — AI-native memory with dialectic reasoning. Managed by Plastic Labs.*

> **[CUSTOM]** This file documents the Honcho plugin setup, reasoning level patch, and bulk upload scripts. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Overview

Honcho provides cross-session user modeling via a "dual-peer" architecture. Both the user (Minh) and each agent get persistent Representations built from conversation history. The Deriver extracts facts asynchronously; the Dreaming agent consolidates patterns across sessions in the background.

Installed as a plugin alongside the built-in memory system. The `memory` slot in openclaw.json is not set — Honcho operates as a standalone plugin with its own hooks. Workspace files (SOUL.md, USER.md, etc.) are NOT replaced and still load as project context.

## Setup

- **Plugin:** `@honcho-ai/openclaw-honcho` v1.2.1
- **Location:** `~/.openclaw/extensions/openclaw-honcho/`
- **API endpoint:** `https://api.honcho.dev`
- **Workspace ID:** `openclaw`
- **Owner peer:** `owner` (Minh)
- **Agent peer:** `agent-main` (maps to OpenClaw agent `main`)
- **API key:** stored in 1Password ("Honcho API Key") and `openclaw.json` env section as `HONCHO_API_KEY`
- **Config:** `~/.openclaw/openclaw.json` → `plugins.entries.openclaw-honcho.config` (apiKey references `${HONCHO_API_KEY}` from env)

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
