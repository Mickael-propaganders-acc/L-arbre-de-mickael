---
name: agent-path-navigation-reviewer
description: Test whether agents can navigate ehoy documentation to answer real queries. Use when making structural changes to ehoy (file moves, renames, doc reorganization, path changes), after refactors, or when explicitly asked to test navigation/pathing. Also invoked by the daily review cron (Phase 7) when structural changes are detected. Triggers on "test navigation", "check pathing", "nav review", "did I break any paths", "navigation smoke test", or after any commit that moves/renames/archives files.
---

# Agent Path Navigation Reviewer

Tests whether a headless agent — starting from the documented entry point — can resolve real user queries by following the ehoy navigation system. Catches broken paths, stale cross-references, and navigation dead ends that grep alone misses.

## How It Works

1. Load test queries from the query bank (`tasks/reviews/navigation-queries.md`)
2. Optionally auto-generate queries from `git diff` targeting changed/moved files
3. Spawn isolated subagents that navigate from entry point → answer
4. Grade results: pass/fail, hops, dead refs, grep fallback usage
5. Write results to `tasks/reviews/results/YYYY-MM-DD.md`

## Modes

### Manual Invocation

Run after a refactor or when asked to test pathing. Supports:
- **Full run:** All queries from the bank (both cold and warm)
- **Targeted run:** Auto-generate queries from recent git diff, plus 3-5 random bank queries
- **Ad-hoc:** Pass specific queries inline ("can an agent find X?")

### Daily Review Integration (Phase 7)

When the daily review's Phase 7 (Dependency Sweep) detects structural changes:
1. Auto-generate 3-5 queries targeting the changed areas (from diff)
2. Run cold-start only (fast, single mode)
3. Report pass/fail inline in the daily review's Dependency Sweep section
4. If any queries fail, flag as actionable items

## Test Configurations

**Cold start (zero context):** Subagent receives ONLY `.claude/claude.md` as its entry point. No SOUL.md, USER.md, AGENTS.md, or MEMORY.md loaded. Tests pure documentation navigation — can the agent find the answer from scratch?

**Warm start (auto-loaded context):** Subagent receives the full bootstrap (SOUL.md, USER.md, AGENTS.md, TOOLS.md — the normal agent experience). Tests whether the standard agent setup has correct paths.

For daily review integration, cold-start only (saves tokens, is the stricter test).

## Subagent Instructions

Each test subagent receives instructions like this (adapt per query):

```
You are a fresh Claude agent testing documentation navigation.

ENTRY POINT: Read `.claude/claude.md` — this is your only starting context.

USER QUERY: "[the test query]"

TASK: Navigate the documentation to find the answer. Follow cross-references, tables, and documented paths. You MAY use grep/search as a fallback — the navigation docs explicitly allow this — but log whether you used it and why.

REPORT (return as structured text):
- files_opened: [list every file you opened, in order]
- answer_found: yes/no
- answer_location: [file and section where answer was found]
- dead_refs: [any broken paths, missing files, or stale references encountered]
- grep_used: yes/no (and what you searched for, if yes)
- grep_was_necessary: yes/no (could you have found it via documented navigation alone?)
- hops: [number of files opened before finding the answer]
- notes: [any navigation friction, confusing cross-refs, or improvement suggestions]
```

For warm-start mode, prepend: "You also have these files pre-loaded: SOUL.md, USER.md, AGENTS.md, TOOLS.md (symlinked to claude.md)."

## Query Generation from Git Diff

When running after a refactor, generate queries by:

1. Run `git diff --name-status HEAD~N` to identify moved/renamed/deleted files
2. For each structural change, generate 1-2 natural-language queries:
   - Moved file: "Where do I find [thing that was in old location]?"
   - Renamed file: "What happened to [old name]?"
   - Deleted file: "How do I [thing the deleted file documented]?"
   - New cross-ref: "How do I get from [A] to [B]?"
3. Optionally mine real queries: search recent `log/daily/` notes and Slack threads for Minh's actual navigation questions ("where do I find...", "how do I set up...", "what's the path for...") and use those as harder test cases

## Grading

Each query result is graded:

| Result | Criteria |
|--------|----------|
| ✅ PASS | Answer found, ≤3 hops, no dead refs |
| ⚠️ WARN | Answer found but: >3 hops, or grep fallback required when nav path should have worked, or encountered dead refs that didn't block resolution |
| ❌ FAIL | Answer not found, or critical dead ref blocks navigation |

## Result Format

Write results to `tasks/reviews/results/YYYY-MM-DD.md`:

```markdown
# Navigation Review — YYYY-MM-DD

**Trigger:** [manual / daily-review / post-refactor]
**Queries tested:** N (M cold, K warm)
**Pass/Warn/Fail:** X / Y / Z

## Results

### ✅ PASS — "How do I restart Peter's gateway?"
- **Mode:** cold
- **Hops:** 2
- **Files:** claude.md → architecture/openclaw/peter-mac-mini.md
- **Grep used:** no
- **Notes:** Found via Platform Reference table, clean 2-hop path

### ⚠️ WARN — "Where are the EV calculation templates?"
- **Mode:** cold
- **Hops:** 4
- **Files:** claude.md → Skills table → expected-value-calculation/SKILL.md → references/
- **Grep used:** yes (searched for "ev-calculations" after skill didn't mention exact path)
- **Notes:** Skill references the folder but doesn't document the full path

### ❌ FAIL — "Where is the old carnie.md reference file?"
- **Mode:** cold
- **Hops:** 3
- **Files:** claude.md → architecture/carnie.md (redirect stub) → tried listed paths
- **Dead refs:** architecture/carnie.md references `reference/openclaw/` but actual path is `architecture/openclaw/`
- **Notes:** Redirect stub has wrong path prefix

## Summary

[Prose summary of findings, patterns, and recommended fixes]
```

## Query Bank

The persistent query bank lives at `tasks/reviews/navigation-queries.md`. See `references/query-bank-format.md` for the format spec. Categories:

- **infra** — SSH, gateway, restart, config, Tailscale
- **credentials** — 1Password, secrets, API keys
- **cron** — scheduling, daily review, reminders
- **skills** — finding, invoking, creating skills
- **tasks** — todo.csv, task files, archival
- **people** — contacts, relationships
- **architecture** — file structure, where things live
- **logging** — daily notes, diary, memory

## Deep Investigation Mode (Optional)

When the smoke test surfaces significant issues (multiple FAILs, or WARNs that suggest systemic problems rather than one-off gaps), escalate to a deeper investigation cycle. This is borrowed from the Anthropic skill-creator's iterate-and-improve loop, adapted for navigation testing.

**When to trigger:**
- 2+ FAILs in a single run
- 3+ WARNs in a single run
- A FAIL on a query that previously passed (regression)
- Explicit request from Minh ("dig deeper", "investigate the nav failures")

**The investigation loop:**

1. **Diagnose root causes.** For each FAIL/WARN, spawn an analyzer subagent that:
   - Re-runs the failed query with verbose logging (every file considered, every cross-ref evaluated, every dead end hit)
   - Identifies the *category* of failure: dead ref, missing cross-ref, ambiguous routing, undocumented migration, wrong file opened first
   - Checks if the failure is isolated (one bad link) or systemic (whole section of docs has stale paths)

2. **Propose fixes.** For each root cause, generate a specific fix:
   - Dead ref → exact file + line to update, with the correct replacement path
   - Missing cross-ref → which file needs a new pointer and where it should point
   - Undocumented migration → draft the migration note (file, section, text)
   - Ambiguous routing → suggest restructuring (rename section, add disambiguation, improve table entry)

3. **Apply and re-test.** Apply the proposed fixes, then re-run the failed queries to verify:
   - Query now passes (regression fixed)
   - Fix didn't break other queries (no side effects)
   - Hop count improved or stayed the same

4. **Expand test surface.** Generate 3-5 *new* queries adjacent to the failures — nearby queries that might have the same underlying issue. Run those too. This catches problems the original query bank missed.

5. **Report.** Append a "Deep Investigation" section to the results file:
   ```markdown
   ## Deep Investigation

   **Triggered by:** 2 FAILs in smoke test
   **Root causes found:** 3
   **Fixes applied:** 2 (1 needs human review)
   **Re-test results:** 5/5 pass after fixes

   ### Root Cause 1: Stale path prefix in carnie.md redirect
   - **Affected queries:** "Where is carnie.md?", "How do I check Carnie config?"
   - **Cause:** Redirect stub references `reference/openclaw/` but actual path is `architecture/openclaw/`
   - **Fix applied:** Updated carnie.md redirect table paths
   - **Re-test:** ✅ both queries now pass in 2 hops

   ### Root Cause 2: ...
   ```

6. **Update query bank.** Add the newly generated adjacent queries to `tasks/reviews/navigation-queries.md` so they're tested in future runs. Mark them as `source: deep-investigation`.

**For daily review integration:** Deep investigation is NOT run automatically. If the Phase 7 smoke test has significant failures, it flags them as "recommend deep investigation" in the daily review. Minh or a manual invocation triggers the deep dive.

**For manual invocation:** If you're running a post-refactor review and see significant issues, offer to run deep investigation. Something like: "3 queries failed — want me to dig deeper and try to fix the root causes?"

## When to Run

- **Always run** after commits that move, rename, delete, or archive files
- **Always run** after changes to claude.md, AGENTS.md, TOOLS.md, or architecture/ docs
- **Run on request** when asked to test navigation or pathing
- **Daily review** runs a subset when Phase 7 detects structural changes
- **Deep investigation** when smoke test surfaces significant issues (optional, manual trigger)
