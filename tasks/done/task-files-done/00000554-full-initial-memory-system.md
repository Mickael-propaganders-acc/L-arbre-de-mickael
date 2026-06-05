# Task #554: Full Initial Memory System Setup

**Status:** open
**Priority:** high
**Assignee:** carnie
**Created:** 2026-03-22
**Deadline:** 2026-03-29
**Tags:** honcho, supermemory, memory, infrastructure

## Objective

Set up the complete memory architecture with clean separation of concerns:
- **Honcho** — chat memory, user modeling, dialectic reasoning ("who is Minh")
- **SuperMemory** — knowledge base, document/bookmark search, external sources ("what did Minh save")
- **grep/find/cat** — local file search, always-current ("what's in the files right now")
- **Brave Search** — public web search
- **Exa** — deep/research web, semantic search

## Architecture

```
┌─────────────────────────────────────────────────┐
│                   Agent (Carnie)                │
├──────────┬───────────┬──────────┬───────┬───────┤
│  Honcho  │ SuperMem  │ grep/fs  │ Brave │  Exa  │
│  (auto)  │  (skill)  │ (native) │(tool) │(tool) │
├──────────┼───────────┼──────────┼───────┼───────┤
│ Chat     │ Embedded  │ Local    │ Web   │ Deep  │
│ memory + │ knowledge │ files    │ pages │ web   │
│ user     │ base      │ on disk  │       │       │
│ model    │           │          │       │       │
└──────────┴───────────┴──────────┴───────┴───────┘
```

### Routing Protocol (for memory-search skill)

| I need to... | Use | Why |
|---|---|---|
| Understand Minh / personalize responses | **Honcho** auto-context + dialectic | Theory of mind, cross-session synthesis |
| Find something Minh saved/bookmarked/noted | **SuperMemory** search | Semantic search across all embedded content |
| Find current file contents | **grep/find/cat** | Always current, zero latency, free |
| Find something on the public web | **Brave Search** | Real-time web results |
| Find research/technical content | **Exa** | Embeddings-based deep web search |

### Anti-patterns
- Do NOT use SuperMemory during coding sessions unless explicitly asked
- Do NOT auto-inject SuperMemory memories — skill-based only
- Do NOT search Honcho for file contents — use grep
- Do NOT search SuperMemory for things that are in the current conversation — use Honcho

## Completed Steps

### Honcho (DONE — 2026-03-22)
- [x] Plugin installed: `@honcho-ai/openclaw-honcho` v1.1.1
- [x] API key stored in 1Password + ~/.openclaw/.env
- [x] Connected to workspace `openclaw`, peer `agent-main`
- [x] Gateway restarted with Honcho as memory slot
- [x] Architecture doc: `architecture/honcho.md`
- [x] Platform reference table updated in `.claude/claude.md`
- [x] Bulk upload: all ehoy files (minus contacts CSV)
- [x] Bulk upload: historical chat logs (sessions 0-450+, continuing)
- [x] Auto-capture running for all new conversations
- [x] Auto-push added to MacBook's daily-usage-export.sh for ehoy-data

## Remaining Steps

### Honcho — Finish Upload
- [ ] Complete chat log upload (sessions 450-625)
- [ ] Upload Carnie workspace files (skills, memory, git log) — Batch 3
- [ ] Verify Deriver processing complete (queue_status)
- [ ] Test Dialectic queries — verify quality of Representation
- [ ] Export and review peer card once Dreaming generates it

### SuperMemory — Setup
- [ ] Install SuperMemory skill (ClawHub: `VVoruganti/supermemory`)
- [ ] Configure API key ($9/month Pro plan — already subscribed)
- [ ] Define custom containers:
  - `ehoy` — ehoy repo files, daily notes, tasks
  - `twitter` — Birdclaw archive, likes (pseudo-bookmarks), DMs
  - `drive` — Google Drive documents
  - `bookmarks` — Twitter bookmarks (from archive export or manual)
  - `browser-history` — Chrome history highlights
- [ ] Bulk embed ehoy repo into `ehoy` container
- [ ] Bulk embed Twitter archive into `twitter` container
- [ ] Test search across containers

### Memory-Search Routing Skill
- [ ] Create `memory-search` skill (SKILL.md) with routing protocol
- [ ] Define "When to Use" triggers for each search surface
- [ ] Add anti-patterns section
- [ ] Test routing across all 5 surfaces

### Daily Sync Cron
- [ ] Build `scripts/honcho-daily-sync.sh`:
  - Sync new git commits to Honcho (git log --since=yesterday)
  - New conversations auto-captured by plugin (no action needed)
- [ ] Build `scripts/supermemory-daily-sync.sh`:
  - Sync new/modified ehoy files to SuperMemory
  - Sync new Chrome history from ehoy-data
  - Sync new app usage data from ehoy-data
- [ ] Add cron entries (run before daily review)

### Future (Mac Mini)
- [ ] When Carnie is on Mac Mini: native access to iCloud Drive, Birdclaw SQLite
- [ ] SSH to MacBook for files that only exist there (Chrome history, app usage)
- [ ] Birdclaw has tweets, DMs, mentions, likes, profiles — NOT bookmarks
- [ ] Twitter bookmarks: import from archive export (bookmarks.js) or manual export

## Related Tasks
- #553: Honcho Phase 2 — expand data sources (peter-bot, ehoy-data, social media)

## References
- architecture/honcho.md — Honcho setup, pricing, tools
- https://docs.honcho.dev — Honcho docs
- https://supermemory.ai/docs — SuperMemory docs
- https://clawhub.ai/VVoruganti/supermemory — SuperMemory ClawHub skill
- https://github.com/steipete/birdclaw — Birdclaw (Twitter local workspace)
