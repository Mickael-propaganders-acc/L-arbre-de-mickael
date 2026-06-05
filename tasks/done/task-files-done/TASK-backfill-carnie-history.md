> [!note] Migrated from carnie-the-carnifex workspace (2026-02-21). Original: workspace/tasks/

# Task: Backfill Carnie Daily Review History

**Status:** ⏸️ AWAITING EXPLICIT APPROVAL  
**Created:** 2026-02-06  
**Updated:** 2026-02-07  
**Priority:** Medium (blocked until format finalized + 1-2 week vibe check)

---

## Goal

Generate enriched daily reviews for all days since Carnie creation using finalized v4.3 format (timeline + campaigns + hot takes).

**Key use case:** EAG SF (Feb 20-22) attendee matching — need rich context on Minh's interests, beliefs, projects to recommend maximally matching people to book meetings with.

---

## Strategy

**Oneshot approach:** Perfect the format FIRST, then backfill once.
- Running backfill with inferior format, then again with improved = disruptive
- Spend ~5 days to 2 weeks iterating on daily review format
- Target: finalize before EAG for attendee matching use case
- Then execute backfill on full history

---

## Prerequisites (MUST complete first)

- [ ] Finalize daily review v4.3+ format with Minh approval
- [ ] Add "Hot Takes" section to format (abstract/esoteric claims)
- [ ] Add inline tags system (non-hierarchical, additive)
- [ ] Implement `daily-review.sh` with auto-Slack-fetch
- [ ] Implement auto-post to #automations
- [ ] Test ~5 days manually to verify output quality
- [ ] Minh satisfaction with format (~1-2 weeks vibe check)

---

## Source Material

### Primary: Slack Export
- Export full workspace history from Slack admin
- Ground truth transcripts (no compression)
- Preserves full context, threading, timestamps

### Secondary: Live API
- `conversations.history` / `conversations.replies` for recent
- GitHub commits via `gh api`
- Memory file git history

**Note:** Slack export gives complete history. API has rate limits and may miss archived channels.

---

## Scope

**Start Date:** Carnie creation (check first Slack message / cron job)  
**End Date:** Day before backfill execution  
**Source:** Slack export + GitHub commits + memory file history  
**Output:** `memory/daily/YYYY-MM-DD.md` for each day

---

## Output Format (v4.3+)

Each daily review includes:
1. **TL;DR** — 2-3 sentence summary
2. **Tags** — Inline, additive, non-hierarchical (#ehoy #hud #agent-architecture)
3. **Chronological Timeline** — Time blocks, message counts, gap inference
4. **Campaign Clusters** — Topic groupings with threads
5. **Hot Takes** — Explicit capture of abstract/esoteric claims
6. **GitHub Commits** — With session/thread context links
7. **System State** — Model, cron jobs, etc.

---

## Approach

1. **Get Slack export** — Request from Slack admin panel
2. **Determine start date** — Find earliest Carnie-related activity
3. **Iterate by day** — For each date:
   - Parse Slack export for that day's messages
   - Query GitHub commits for that day
   - Check memory files modified that day (git log)
   - Generate enriched review with v4.3 format:
     - Timeline reconstruction
     - Campaign clustering
     - Hot takes extraction
     - Dense quote capture
     - Full references
4. **Save to file** — `memory/daily/YYYY-MM-DD.md`
5. **Git commit** — Batch commits (e.g., weekly batches)

---

## Agent Behavior (Archivist/Heuristic)

### Assume Reader Knows
- Minh = AI researcher, founding engineer at HUD, INTJ, ADHD
- ehoy = personal AI infrastructure (Carnie + Desktop + Code)
- Carnie = retrieval daemon, always-on, Slack/Telegram
- OpenClaw = agent platform

### Fill The Gap With
- **Motivations** — Why this change mattered to Minh's workflow
- **Cultural context** — How ehoy philosophy shaped the decision
- **Key interactions** — Direct quotes from Slack threads
- **Dialogue** — Back-and-forth that led to insights
- **Wider context** — How this fits into larger patterns

### Output Characteristics
- **Length:** 1000+ tokens acceptable (detailed > concise)
- **Structure:** Grep-friendly, consistent headings
- **Links:** Direct Slack thread URLs, GitHub commit links
- **Quotes:** Dense with Minh's voice
- **References:** Comprehensive table for traceability

---

## Do Not Execute Until

Minh replies to this thread with: **"Approved — execute backfill"**

---

## Related

- `memory/daily-review.md` — Philosophy and migration notes
- `.claude/reference/daily-review-example-output-v3-enriched.md` — Target format
- `scripts/daily-review.sh` — Implementation script
