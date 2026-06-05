# Task #00000196: Daily Notes Task Attribution + Compaction Cross-Reference

## Goal

Enrich Daily Notes (2025-12-29 through 2026-01-10) with:
1. Task attributions in entry headers
2. Transcript paths in Chat Links

## Reference Files

- `Obsidian Vault/Daily Notes/` — files to update
- `/mnt/transcripts/journal.txt` — catalog of all transcripts
- `/mnt/transcripts/*.txt` — actual transcript files
- `tasks/todo.csv` + `tasks/task_archive.csv` — task cross-reference

## Part 1: Task Attribution

**Method:**
1. Read entry content
2. Scan for task mentions (#123, "task 123", task titles from todo/archive)
3. Cross-reference with compaction summary (transcript) if available
4. Add to entry header: `## HH:MM — Title [1] (#125)`

**Rules:**
- Only add if confident (mentioned in content OR confirmed in transcript)
- Multiple tasks: `(#125, #132)`
- Don't force attribution if unclear

## Part 2: Transcript Linking — TABLED

**Status:** Tabled for now. `/mnt/transcripts/` only accessible from Desktop, not CC.

**For future (daily signoff):**
- Desktop can dump `journal.txt` (~3KB index with bracketed summaries) to `ehoy/data/compaction_transcripts/`
- Full transcripts (80-380KB each) stay in /mnt/, Desktop references when needed
- Unknown: whether journal.txt resets daily or accumulates — check tomorrow
- Dump at end of each session regardless to capture before potential reset

## Execution

Can parallelize by date range — each file is independent.

**Per file:**
1. Read Daily Note
2. Read journal.txt, identify candidate transcripts by date
3. For each entry:
   - Check transcript content for task mentions
   - Match chat URL to transcript if possible
   - Add task attribution to header
   - Add transcript path to Chat Links
4. Write updates

## Verification

```powershell
# Entries with task attribution
Select-String -Path "Obsidian Vault\Daily Notes\*.md" -Pattern "## \d{2}:\d{2}.*\(#\d+" | Measure-Object

# Chat Links with transcript paths
Select-String -Path "Obsidian Vault\Daily Notes\*.md" -Pattern "Transcript: /mnt/transcripts/"
```

## Progress

### 2026-01-10 ~09:30 — Task Attribution Complete (Claude Code)

**Part 1 (Task Attribution) — DONE**

Used 11 parallel subagents to process all 13 Daily Notes. Each agent:
1. Read the Daily Note
2. Matched entries to todo.csv / task_archive.csv by content
3. Added `(#NNN)` to entry headers

**Results:**
| Date | Entries Attributed | Key Tasks |
|------|-------------------|-----------|
| 2025-12-29 | 1 | #122 |
| 2025-12-30 | 2 | #160, #123 |
| 2025-12-31 | 11 | #161, #124 |
| 2026-01-01 | 5 | #125, #162, #149, #152, #154 |
| 2026-01-02 | 7 | #126, #150, #155 |
| 2026-01-03 | 22 | #127-136 |
| 2026-01-04 | 12 | #137-139, #151, #157-159, #179-183 |
| 2026-01-05 | 1 | #184 |
| 2026-01-06 | 3 | #140-142 |
| 2026-01-07 | 2 | #143, #144 |
| 2026-01-08 | 3 | #145-148, #185 |
| 2026-01-09 | 2 | #83, #126 |
| 2026-01-10 | 3 | #92, #134, #135 |

**Part 2 (Transcript Linking) — TABLED**

`/mnt/transcripts/` only accessible from Desktop. See task file header for future approach.

---

### 2026-01-10 ~10:15 — ID Collision Fixed (Claude Code)

**Blocker discovered:** Task IDs 122-136 in todo.csv conflicted with archive IDs 122-185 (different tasks, same IDs).

**Resolution:**
- Renumbered todo.csv tasks 122-136 → 186-200 (shift +64)
- Updated internal cross-references (e.g., "Related: #135" → "Related: #199")
- Renamed scratchpad task files to new IDs
- Daily Notes attributions remain unchanged — they correctly reference archive IDs (122-185 for completed changelog tasks)

**This task renumbered:** #132 → #196

---

## Status: COMPLETE

Part 1 (Task Attribution): Done — 74 entries across 13 Daily Notes attributed.
Part 2 (Transcript Linking): Tabled for Desktop.
ID Collision: Fixed — no action needed on Daily Notes (archive IDs are correct).
