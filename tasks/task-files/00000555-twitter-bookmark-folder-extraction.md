# Task #555: Twitter Bookmarks Export — Evaluate Options

**Status:** open
**Priority:** medium
**Assignee:** minh (evaluation decisions) + carnie (research/testing)
**Created:** 2026-03-22
**Updated:** 2026-04-04
**Tags:** twitter, bookmarks, data, export

## Objective

Get all Twitter bookmarks (ideally with folder metadata) exported and queryable by agents. Evaluate current options, pick a path.

## Options Comparison

### 1. SuperMemory (browser extension)
- **How:** Open each bookmark folder in Chrome, SuperMemory extension captures page content as you scroll
- **Pros:** Preserves folder structure implicitly (via per-folder URLs). Already subscribed ($9/mo). Knowledge graph + dedup. Agent-queryable via SuperMemory API.
- **Cons:** Manual scroll-through required (~20 folders). Paid third-party dependency. Another tool to manage. Extraction quality depends on extension behavior. Not scriptable.
- **Status:** Original approach. Setup steps documented below.

### 2. bird / birdclaw (session cookies)
- **How:** `bird bookmarks` crawls via session cookies extracted from browser
- **Pros:** Already installed. Local-first. Free.
- **Cons:** ⚠️ Rate limited — uses session cookies, so same ban risk as any unofficial scraping. No folder support. Flat bookmark list only.
- **Status:** Available but risky for bulk pulls.

### 3. X API v2 ($100/month Basic plan)
- **How:** `GET /2/users/:id/bookmarks` — official REST endpoint
- **Pros:** Official, lowest ban risk. Full tweet objects. Scriptable.
- **Cons:** $100/month. ⚠️ No folder metadata (flat list only). Rate limited (official limits). Need to maintain API subscription.
- **Status:** Not subscribed. Would need to justify ongoing cost.

### 4. fieldtheory (`ft`) — NEW (2026-04-04)
- **How:** `ft sync` uses X's internal GraphQL API (same as browser). Stores in `~/.ft-bookmarks/` as JSONL + SQLite FTS5 index.
- **Repo:** github.com/afarah1/fieldtheory (MIT, published today as `fieldtheory@1.2.0`)
- **Pros:** Full historical crawl (author found 6,575 bookmarks over 18 years). Local-first (JSONL + SQLite). FTS5 search built in. LLM classification (`ft classify`). Agent-friendly by design. Free. Also supports OAuth API mode (`ft sync --api`) as fallback.
- **Cons:** ⚠️ Uses X's internal GraphQL API by default — same ban risk as bird. ⚠️ Security concern: `ft classify` passes raw tweet content to codex `--full-auto` without sanitization (prompt injection vector). Very new (published 2026-04-04, 4 versions). macOS-only for Chrome cookie extraction (Linux/Windows need OAuth mode). No folder support mentioned.
- **Status:** Not installed. Worth testing for the FTS5 index + classification layer.

### 5. Hybrid approach
- Combine approaches: e.g. fieldtheory or X API for full tweet data + SuperMemory browser extraction for folder→tweet mapping + cross-reference to get both.

## Decision Criteria

| Factor | Weight | Notes |
|--------|--------|-------|
| Folder preservation | High | ~20 curated folders, losing structure = losing curation value |
| Ban risk | High | Don't want to lose the account |
| Agent queryability | High | Whole point is making bookmarks searchable |
| Cost | Medium | $9/mo acceptable, $100/mo needs justification |
| Maintenance burden | Medium | Fewer moving parts = better |
| Automation | Medium | One-time manual is fine, recurring manual is not |

## Original SuperMemory Approach (preserved)

<details>
<summary>SuperMemory browser extension setup & execution steps</summary>

### Setup Required
- [x] SuperMemory Pro subscription active ($9/month)
- [ ] SuperMemory browser extension installed in Chrome
- [ ] Configure a `twitter-bookmarks` container in SuperMemory
- [ ] Configure per-folder container tags if granularity needed

### Execution Steps
- [ ] Navigate to x.com/i/bookmarks
- [ ] For each folder (~20 total: tools, hornt, asuka, gender-dating, AI society, lol, Design, Health, could be us memes, life, parenting, politics, Startup, Entropixcore, Moneybench, History, Wise, etc.):
  - Open folder → scroll to load all tweets → trigger SuperMemory save
- [ ] After all folders saved:
  - [ ] Run `supermemory search` to verify content is queryable
  - [ ] Check for duplicates across folders
  - [ ] Test: "what did I bookmark about agent memory?" should return relevant results
</details>

## Dependencies

- Related: #90 (review CC best practices from bookmarks), #262 (review Twitter bookmarks for CC patterns)
- Those tasks consume bookmark content — this task is about getting them out

## Notes

- Twitter archive `bookmarks.js` is also flat — no folders
- X API v2 bookmarks endpoint does NOT include folder metadata
- Birdclaw installed on MacBook (`~/local/birdclaw`) but doesn't support bookmark folders
- fieldtheory found via @andrewfarah tweet (2026-04-04) — see Slack thread in #carnie-the-carnifex
