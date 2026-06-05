# LiveWeb v3 Analysis Task

**Job URL:** https://www.hud.ai/jobs/7a419eb6-d6d3-466d-8fb0-92af9261b75f
**Job ID:** 7a419eb6-d6d3-466d-8fb0-92af9261b75f
**Total traces:** 170
**Focus:** v3 tasks ONLY (listed below)

---

## V3 Task Names (analyze ONLY these)

1. az-insurance-question-lakeside
2. nv-review-credibility-next-gen
3. nv-invoice-line-items-adame
4. az-neighbor-rec-lakeside
5. nv-neighbor-rec-patio-covers
6. az-warranty-claim-lakeside
7. nv-warranty-issue-made-in-shade
8. nv-scheduling-conflict-next-gen
9. nv-dust-concern-adame

---

## Context Files

Read these first:
1. **Task YAML with hypotheses:** `Obsidian Vault/Projects/work/job/hud/liveweb/contractor-recovery-fund-tasks-v2.yaml`
2. **Workflow reference:** `.claude/skills/agent-liveweb-task-workflow/SKILL.md`
3. **CSV export format:** `.claude/skills/agent-liveweb-task-workflow/csv-export.md`

---

## Key Note: Task Grouping

The HUD UI shows traces grouped by task name (visible as "Group" column). The MCP `get_job_traces` doesn't return this field directly.

**Options to identify task-trace mapping:**
1. Check if `hud:get_trace` metadata has a task_id or external_id field
2. Call HUD API directly if MCP doesn't surface the group field
3. Fall back to prompt matching against YAML if needed

Figure out the simplest approach - don't overcomplicate.

---

## Workflow

### Phase 1: Fetch & Group
Get all traces, group by task name (using whatever method works).

### Phase 2: Analyze (use subagents for parallelism)
For each v3 task:
1. Get trace trajectories
2. Compare against hypothesis from YAML
3. Classify failure modes
4. Compute pass rate (reward >= 0.8 = pass)

### Phase 3: Update YAML
Fill in for each v3 task:

```yaml
results: |
  PASS RATE: X% (Y/Z traces)
  OBSERVED: [dominant failure mode]. [key behaviors]
  HYPOTHESIS CHECK: [predicted vs actual]
followup: |
  [KEEP/MAKE HARDER/MAKE EASIER]: [reasoning]
  TEST: [next hypothesis]
```

### Phase 4: Prepare CSV Export
Generate rows for `LiveWeb Pilot - Overview.csv`:
- Category: "Contractor Recovery Fund - v3"  
- Pass Rate: actual percentage
- Notes: hypothesis + observed + followup

---

## Output Files

Write to `.claude/scratchpad/liveweb-analysis/7a419eb6/`:
- `SUMMARY.md` - aggregated results

Update in place:
- `Obsidian Vault/Projects/work/job/hud/liveweb/contractor-recovery-fund-tasks-v2.yaml`

---

## Success Criteria

- [ ] All 9 v3 tasks have `results` + `followup` fields filled
- [ ] SUMMARY.md has per-task pass rates + hypothesis validation
- [ ] CSV rows ready for append

Write `## COMPLETE` at end of SUMMARY.md when done.
