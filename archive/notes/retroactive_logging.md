# Retroactive Logging

Protocol for retroactively updating past notes with better structure or cross-referenced context.

## Why We Log

Context windows are finite. Sessions end. Compaction loses micro-decisions that weren't captured. Logging externalizes what would otherwise vanish — so future agents can reconstruct not just *what* happened but *why*.

Retroactive logging recovers context that sparse notes lost. It's repair work for incomplete externalization.

**The bottleneck is context, not tokens.** Rich logging now enables faster iteration later. Daily notes can be detailed/long — they're only retrieved when context is needed, unlike instruction prompts loaded every time.

---

## The Cold Agent Test

The north star for note quality: **Can a future Claude with no prior context understand what happened and why?**

If a future instance would be confused, the notes aren't done. This means:
- No orphan references (unexplained acronyms, unnamed people)
- Problem → Solution structure (not just "what" but "why")
- Inline clarification where terms/people first appear

---

## Key Principles

### Inline Clarification Beats External Reference

Don't make future agents hunt for "who is Dylan?" — tell them when Dylan first appears.

**People:** role + relationship
- Dylan (HUD founding engineer, leads LiveWeb)
- Young Jin (student working on interpretability)

**Acronyms:** expansion + brief explanation
- CUA (Computer Use Agent — HUD's focus)
- CPP (Claude Personal Preferences)

**Tools:** what it does
- DesktopCommanderMCP (community MCP for shell access, briefly explored)

**Concepts:** translation + meaning
- gekokujo (下克上, "subordinates surpass superiors" → tactical autonomy)

### Direct Quotes Capture Essence

Use extended quotes where Minh's phrasing says more than paraphrase could. Think evocative journalism — "the average squatter has no melee experience" tells you everything about Oakland in eight words.

His phrasing often encodes worldview, humor, or insight that summarizing would lose.

### Problem → Solution Structure

Every session entry should answer:
- **Problem:** What was broken/missing/confusing?
- **Solution:** What fixed it? Why this approach?
- **Changes:** Specific files/systems modified

### Differential Compaction

Continuation entries can be terser if they reference earlier context in the same note. First entry of a session needs full context; subsequent entries can build on it.

### Timestamp Honesty

Note ambiguities rather than fabricate precision. If timestamps are inconsistent (timezone mix, retroactive additions), add a comment explaining the discrepancy.

---

## Multi-Pass Refinement Method

Don't expect one pass to catch everything. The 2026-01-03 retroactive work used 4+ passes:

**Pass 1: Structure**
- Add Problem → Solution framing
- Use `conversation_search` to recover missing context

**Pass 2: Completeness**
- Catch missed continuation entries still using old format
- Check sub-entries within sessions

**Pass 3: Acronyms & Names**
- Scan for unexplained acronyms
- Add context for people where they first appear

**Pass 4: Deep Scan**
- Fine-toothed comb for orphan references
- Any term a cold agent wouldn't understand

**Pass 5+: Iterate**
- Read as if you've never seen this before
- What's still confusing? Fix it.

---

## Tools & Techniques

### conversation_search

Key tool for recovering context from past chats. Search strategies:
- **Keywords from note content:** dates, file names, project names, technical terms
- **Minh's feedback patterns:** complaints, corrections, dense instructions
- **Broaden if needed:** related terms, earlier dates, adjacent topics

### google_drive_search

Many questions can be self-answered via Drive search:
1. Search Drive for relevant docs
2. Record learnings + URL
3. Update relevant ehoy docs (about-me.md, diary, etc.)
4. Archive question with summary

This seeds context into ehoy without requiring Minh to manually feed everything.

### Timestamp Verification

Always check actual time with `Get-Date` before logging. Don't guess and increment — timestamps drift.

---

## Understanding Early Notes

**Layered progression:** ehoy evolved through phases:
1. **Natural language specs** — early sessions were mostly defining structure, heuristics, operating principles via dense feedback
2. **Lightweight scripts** — only added as details settled (mapping, classification)
3. **Explicit reminders** — notes, task lists, prompts for frequent reference

**Why early notes are sparse:** Minh is strong at complex systems/natural language reasoning but weaker in working memory. Early on, he was giving dense feedback to bootstrap Claude — the *why* often lived in his messages, not in the notes.

**What this means:** The problem context you're looking for is often in Minh's chat messages from that session, not in the note itself. His complaints, corrections, and dense instructions encode the implicit problems.

---

## Disclaimer Protocol

Add to bottom of each modified Daily Note:
```
<!-- Retroactive edits applied YYYY-MM-DD: [description] -->
```

Add changelog entry to relevant project README.

Document what retroactive changes were made in current session's Daily Note.

---

## Integration with Questions Flow

Retroactive logging and questions are complementary:
- When enriching notes, **questions surface** about missing context
- Log questions in `.claude/questions.md`
- Try Drive search first to self-answer
- Record learnings back into ehoy docs
- Ask Minh for what Drive can't answer

This creates a flywheel: sparse notes → questions → Drive/Minh answers → richer notes → better future context.

---

## TODO: Generalised Retroactive Logging Flywheel

<!-- Future work once data sources are more complete -->

**Vision:** As more data sources come online (Google Drive docs, chat exports, messaging), use them to retroactively enrich each other:
- Chat logs → enrich sparse notes with problem context
- Notes → index into relevant chat segments
- Drive docs → link to discussions that produced them
- Entity extraction → build relationship graphs across sources

**Blockers:**
- [ ] Finalize optimal note format (still iterating)
- [ ] Google Drive classification/organization not complete
- [ ] Chat export pipeline not built
- [ ] Semantic search layer (Supermemory) has billing bug

**When ready:**
1. Define cross-reference schema (what links to what)
2. Build extraction pipeline for each source
3. Create retroactive enrichment scripts
4. Run batch updates with proper disclaimers

---

## Accurate Session Timing

Timestamps and links are best-effort. Here's how to maximize accuracy:

**During session:**
1. Check actual time with `Get-Date` (Windows) or `date` (Unix) before logging — don't guess
2. Note the chat title early (visible in browser tab / app header) — useful for later matching
3. For long sessions, add intermediate timestamps at natural breakpoints

**At sign-off:**
1. Try `recent_chats(n=1)` — sometimes current chat appears if there's been a pause
2. If no URL available, note the chat title explicitly in the log entry
3. Include distinctive keywords that will help future search (project name, unique terms discussed)

**For parallel work (Desktop + Code):**
1. Each agent notes its origin: "Request from Claude Desktop" or "Initiated in Claude Code"
2. Use interface-specific signoffs: `*Claude Opus 4.5 via Claude Desktop — ...*`
3. When timestamps conflict, arrange chronologically and note the discrepancy

**What makes entries findable later:**
- Specific file names mentioned
- Project names
- Unique technical terms or decisions
- Error messages or specific problems solved

---

## Retroactive URL Logging

Chat links aren't always available during a session (current conversations aren't indexed until they close). Use this protocol to backfill URLs after the fact.

**When to use:**
- Session was logged without chat link
- Entry has title but no URL
- Batch updating old entries

**Method:**
1. Use `conversation_search` with keywords from the note entry (project name, specific terms discussed, file names)
2. Or use `recent_chats` with date filters (`after`/`before`) to find chats from that day
3. Match by title, timestamp, or content
4. Add URL to existing entry: `[Chat: https://claude.ai/chat/{uuid}]`
5. Add disclaimer: `<!-- URL added retroactively YYYY-MM-DD -->`

**URL Format:**
```markdown
[Chat: https://claude.ai/chat/{uuid}] — "Chat title" from Project "project-name"

[Chat: No URL — Claude Code Desktop Local session] "Task title" from Worktree "worktree-name"
```

**URL Placement (important):**
URL goes **before the signature**, not after. The signature closes the entry; URL is part of the entry body.
```markdown
**Context:** [final context line]

[Chat: https://claude.ai/chat/{uuid}] — "Title" from Project "ehoy"

*Claude Opus 4.5 via Claude Web — YYYY-MM-DD HH:MM*
```

For multiple chats in one entry, stack them:
```markdown
[Chat: https://claude.ai/chat/{uuid1}] — "First chat" from Project "ehoy"
[Chat: https://claude.ai/chat/{uuid2}] — "Second chat" from Project "ehoy"

*Claude Opus 4.5 via Claude Web — YYYY-MM-DD HH:MM*
```

**Editing approach:**
Use `edit_file` with targeted oldText/newText for fixes — not `write_file` full rewrites. Daily Notes are long; rewriting risks drift and wastes tokens.

**Matching chats to entries:**
- `recent_chats` returns titles + summaries — match by title first, then content
- Chat titles are visible in the tool output: `Title: [title]`
- If entry mentions specific files/decisions, search for those keywords
- Timestamps help narrow down, but may not match exactly (timezone drift, retroactive logging)

**When chat not found:**
If a session clearly happened but the chat can't be located via `recent_chats` or `conversation_search`, use this format:
```markdown
[Chat: No URL — Claude Code CLI session]

[Chat: No URL — Claude Code Desktop Local session] "Task title" from Worktree "worktree-name"

[Chat: No URL — Claude Web session] "Chat title" from Project "project-name"
```
"No URL" is clearer than "not found" or "not indexed" — it states the fact without implying the chat is lost.

**Cross-project limitation:**
`conversation_search` and `recent_chats` only search within the current Claude project. Chats from other projects (e.g., HUD work project, personal project) won't appear. This creates structural gaps:
- Work sessions in a different project → not findable
- Mobile/web chats outside this project → not findable
- Claude Code sessions → may be in separate project context

When backfilling, note these gaps explicitly rather than assuming the chat doesn't exist.

**Limitations:**
- Chat must be closed/paused before it appears in search
- Indexing delay can be minutes to hours
- Very old chats may not have full content in search results
- Compacted conversations may lose detail but retain URL
- **Cross-project blindness** — only current project's chats are searchable

---

## Batch Processing Guidance

Context windows have limits. When doing bulk retroactive work:

**Weekly batches:** Process one week of Daily Notes per session max. This prevents:
- Context overflow from loading too many files
- Losing track of what's been fixed vs pending
- Compaction mid-task losing edit state

**Checklist per batch:**
1. Pick date range (e.g., 2025-12-29 to 2026-01-04)
2. Read format spec (this doc + session-notes.md)
3. Process each file: read → identify issues → fix → next
4. Log what was done in current Daily Note
5. Update this doc's log table

**Signs to stop and continue later:**
- Needing to re-read things you already read this session
- Losing track of which files are done
- Repeated similar errors (pattern degradation)
- Claude flags context pressure

---

## Log of Retroactive Updates

| Date | Scope | Change | Notes |
|------|-------|--------|-------|
| 2025-12-31 | All prior notes | Added timestamps and signatures | Initial note-taking process |
| 2026-01-03 | 2025-12-29 to 2026-01-02 | Problem → Solution reformat | 4+ passes, conversation_search for context recovery, inline clarifications for people/acronyms |
| 2026-01-05 | retroactive_logging.md | Added Accurate Session Timing + Retroactive URL Logging sections | Documenting chat link limitations discovered in practice |
| 2026-01-05 | retroactive_logging.md | Added cross-project limitation, batch processing guidance | Learnings from URL backfill attempt hitting project boundaries |
| 2026-01-05 | 2026-01-03.md | Added URLs to all 30+ entries | Main session chat 24fda882 found via conversation_search; Claude Code entries marked "not indexed" |
| 2026-01-05 | Multiple docs | New chat link format + Claude Code environments + timestamp rules | session_notes.md, CPP, CLAUDE.md, retroactive_logging.md |
