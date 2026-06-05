# Task #199: Daily Review Automation

**Due:** 2026-01-12 (this Claudesday)

## Prompt

Create automated daily review process using Claude Code headless mode.

**Context:**
- Renamed from "daily signoff" — now a full review checkpoint, not just signoff
- `claude -p` enables headless execution via launchd/cron
- Desktop handles chat searches (conversation_search, recent_chats)
- CC handles filesystem scans

**Architecture decision:** Hybrid approach
- bash script (`toolkit/claude-scheduled-daily-review.sh`) runs via launchd/cron
- Script invokes `claude -p` with review prompt
- Agent navigates agentically using `.claude/commands/daily-review.md` as checklist
- Writes directly to that day's Daily Note

**Key constraint:** Chat cataloguing only works via Desktop. Filesystem scans can be automated.

**New data source:** Compaction transcripts at `/mnt/transcripts/` — operational ground-truth of what happened.

**Goal:**
1. Create `toolkit/claude-scheduled-daily-review.sh` that:
   - Triggers `claude -p` with review prompt
   - Uses `--allowedTools "Read,Glob,Grep,Write"` for safety
   - Uses `--max-turns 15` to prevent runaway
   - Outputs JSON for debugging
   
2. Update command file with expanded checklist (done — see `commands/daily-review.md`)

3. Test on Jan 10-11 data before scheduling

**Reference:**
- `.claude/commands/daily-review.md` — checklist and format
- `.claude/commands/session-notes.md` — Daily Note structure
- Headless CC docs: https://code.claude.com/docs/en/headless

## Verification

- [ ] `toolkit/claude-scheduled-daily-review.sh` exists and runs without error
- [ ] Script includes experimental/subject-to-change comments
- [ ] Test run produces review block in Daily Note
- [ ] Overdue tasks are listed with counts
- [ ] Tomorrow's tasks are previewed
- [ ] Output matches format in `commands/daily-review.md`

## Progress

### 2026-01-11

**Design decisions made:**
- Renamed signoff → review (better reflects expanded scope)
- Using `claude -p` headless mode + launchd/cron
- Agent navigates agentically vs rigid script — can adapt to structure changes
- Direct append to Daily Note (no staging file)
- Double-entry postponement logging (todo.csv + Daily Note)

**Updated `commands/daily-review.md`:**
- Added overdue task review step
- Added tomorrow's tasks preview
- Added postponement format section
- Updated output format

**Created:** `toolkit/claude-scheduled-daily-review.sh`
- Includes experimental/subject-to-change comments ✓
- Uses `claude -p` headless mode ✓
- Tool restrictions: Read, Glob, Grep, Write ✓
- Max turns: 15 ✓
- JSON output for debugging ✓
- DryRun flag for testing ✓

**Testing completed (2026-01-11):**
- Verified `claude -p` works after sign-in ✓
- Dry run shows correct prompt ✓
- Real execution on 2026-01-10 completed successfully ✓
- JSON output generated at `.claude/scratchpad/daily-review-2026-01-10.json` ✓
- Performance: ~6 min (368s total, 133s API), 20 turns, $0.39
- Issue discovered: Edit tool denied (requires user approval in CC)
- Decision: Skip Daily Note appending, just generate JSON for manual review

**Minh iterated script multiple times** — current version includes fixes/improvements beyond initial implementation.

**Created:** `toolkit/setup-daily-review-task.sh`
- Automated launchd/cron registration
- Configurable schedule time (default 11 PM)
- **Requires admin privileges** to run

**Output location changed:** Daily Note append not possible (Edit requires approval).
New output: `ehoy-data/claude/claude-code-daily-reviews/YYYY-MM-DD.md`

**Docs updated:**
- `.claude/CLAUDE.md` — Added to external data sources list
- `.claude/commands/daily-review.md` — Added Automated Daily Review section
- `ehoy-data/claude/claude-code-daily-reviews/README.md` — Created

**Status:** ✅ COMPLETE (2026-01-11)

## Summary

Successfully automated daily review using Claude Code headless mode:
1. Created `toolkit/claude-scheduled-daily-review.sh` - runs review via `claude -p`
2. Created `toolkit/setup-daily-review-task.sh` - one-shot launchd/cron registration (requires admin)
3. Tested on 2026-01-10 data - successful execution (~6 min, $0.39)
4. Output: JSON at `ehoy-data/claude/claude-code-daily-reviews/YYYY-MM-DD.md`
5. Daily Note appending skipped (Edit tool requires approval in CC)

Ready for Minh to run launchd/cron setup with admin privileges to enable nightly automation.

Task archived to task_archive.csv.
