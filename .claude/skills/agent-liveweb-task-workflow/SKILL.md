---
name: agent-liveweb-task-workflow
description: Parallel analysis of LiveWeb eval job traces using Claude Code subagents. Auto-invoke when analyzing HUD job results, reviewing trace failure modes, iterating on eval tasks, or processing large batch evaluations.
status: experimental
---

# LiveWeb Eval Analysis Workflow

*Audience: Claude Desktop orchestrating Claude Code subagents for batch trace analysis*

**Purpose:** Parallelize analysis of 50-100+ traces from a HUD eval job, identify failure modes, and generate actionable task iteration suggestions.

| If you need to... | Read |
|-------------------|------|
| Export results to tracking CSV | [csv-export.md](csv-export.md) |

---

## The Scientific Loop

LiveWeb eval is empirical science. Each task is a hypothesis about AI behavior. The workflow follows the scientific method:

```
┌─────────────────────────────────────────────────────────────────┐
│  HYPOTHESIS (before running)                                    │
│  - What behavior are we testing?                                │
│  - What pass rate do we predict?                                │
│  - What failure modes do we expect?                             │
│  - What confidence level?                                       │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  EXPERIMENT (run eval)                                          │
│  - Execute task batch on HUD                                    │
│  - Collect traces                                               │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  RESULTS (after running)                                        │
│  - Actual pass rate                                             │
│  - Observed failure modes (match predictions?)                  │
│  - Surprising behaviors                                         │
│  - Rubric accuracy                                              │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  FOLLOWUP (iterate)                                             │
│  - New hypotheses to test                                       │
│  - Task variants to create                                      │
│  - Difficulty adjustments                                       │
│  - Rubric refinements                                           │
└─────────────────────┴───────────────────────────────────────────┘
                      │
                      └──────────► back to HYPOTHESIS
```

**Task YAML structure:**

```yaml
- name: task-name
  hypothesis: |
    PREDICTION: ~X% pass rate. [What behavior we're testing]
    EXPECTED FAILURE: [Specific failure mode from taxonomy]
    CONFIDENCE: [High/Medium/Low + reasoning]
  results: null  # Filled by analysis agent
  followup: null  # Filled by analysis agent
  url: ...
  prompt: ...
  rubric: ...
```

**Analysis agent responsibilities:**
1. Compare actual results against hypothesis predictions
2. Fill `results` field with observed behaviors
3. Fill `followup` field with recommended next experiments
4. Export to tracking CSV (see [csv-export.md](csv-export.md))

---

## Context Files

Before running this workflow, read:

1. **LiveWeb Spec:** `Obsidian Vault/Projects/work/job/hud/liveweb/LiveWeb Proposal Cleaned.md`
   - Task categories, difficulty targets, methodology
   - Verifier types (rule-based vs rubric)
   - Quality assurance process

2. **Working Instructions:** `Obsidian Vault/Projects/work/job/hud/liveweb/README.md`
   - Scoring calibration framework
   - The "Korean Pilot" and "Experienced Friend" tests
   - Rubric design principles
   - Current task categories and their patterns

---

## Workflow Overview

```
┌─────────────────────────────────────────────────────────────────┐
│  1. FETCH JOB                                                   │
│     hud:get_job → job metadata, task count                      │
│     hud:get_job_traces → list of trace IDs + rewards            │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  2. BATCH & DISPATCH                                            │
│     Group traces by task (external_id)                          │
│     Create subagent task files in scratchpad/liveweb-analysis/  │
│     Spawn parallel Claude Code agents                           │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  3. SUBAGENT ANALYSIS (parallel)                                │
│     For each trace batch:                                       │
│     - Fetch full trajectory via hud:get_trace                   │
│     - Classify outcome (success/failure/partial)                │
│     - Extract failure mode if applicable                        │
│     - Compare against task HYPOTHESIS                           │
│     - Note rubric hit/miss patterns                             │
│     - Write findings to batch output file                       │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  4. AGGREGATE & RECOMMEND                                       │
│     Collect all batch outputs                                   │
│     Compute pass rates per task                                 │
│     Compare actuals vs hypothesis predictions                   │
│     Identify common failure modes                               │
│     Generate followup recommendations                           │
│     Output summary report                                       │
└─────────────────────┬───────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  5. UPDATE & EXPORT                                             │
│     Update task YAML with results + followup fields             │
│     Export to tracking CSV (see csv-export.md)                  │
│     Create new task variants based on followup                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Phase 1: Fetch Job Data

**Using Claude Desktop with HUD MCP:**

```
# Get job summary
hud:get_job(job_id="<job-uuid>")

# Get all traces
hud:get_job_traces(job_id="<job-uuid>")
```

**Output:** List of traces with `trace_id`, `status`, `reward`, optionally `has_error`.

**Group by task:** Traces from the same task share rubric structure. Group them for batch analysis.

---

## Phase 2: Create Subagent Task Files

**Location:** `.claude/scratchpad/liveweb-analysis/{job_id}/`

**Batch file format:** `batch_{n}.md`

```markdown
# LiveWeb Analysis Batch {n}

## Job Context
- **Job ID:** {job_id}
- **Batch:** {n} of {total_batches}
- **Traces in batch:** {count}

## Traces to Analyze

| Trace ID | Task Name | Reward | Status |
|----------|-----------|--------|--------|
| {trace_id_short} | {task_name} | {reward} | {status} |
...

## Task Hypotheses (from YAML)

### {task_name}
**Hypothesis:** {hypothesis from YAML}

[Include hypothesis for each task in this batch]

## Instructions

For each trace:
1. Call `hud:get_trace(trace_id="...", include_trajectory=true)`
2. Extract the prompt, model response, and rubric evaluation
3. Compare against the task's HYPOTHESIS:
   - Did the pass rate match prediction?
   - Did the failure mode match expected?
   - Any surprising behaviors?
4. Classify the outcome:
   - **SUCCESS (reward ≥ 0.8):** Note what worked
   - **PARTIAL (0.3 < reward < 0.8):** Identify what was missed
   - **FAILURE (reward ≤ 0.3):** Classify failure mode
5. Record findings below

## Analysis Output

### {trace_id_short}: {task_name}

**Reward:** {reward}
**Classification:** [SUCCESS|PARTIAL|FAILURE]

**Hypothesis Check:**
- Predicted: {predicted pass rate from hypothesis}
- Actual: {this trace result}
- Expected failure mode: {from hypothesis}
- Observed failure mode: {actual}
- Match: [YES|PARTIAL|NO]

**Model Response Summary:**
[2-3 sentence summary of what the model did]

**Rubric Hits:**
- ✅ {criteria that scored positive}
- ❌ {criteria that scored negative or were missed}

**Failure Mode (if applicable):**
[One of the standard failure modes, or "NEW: {description}"]

**Iteration Suggestion:**
[Specific change to prompt, rubric, or task design]

---

[Repeat for each trace in batch]
```

---

## Phase 3: Spawn Subagents

**From Claude Desktop, spawn Claude Code agents:**

```bash
# For each batch file, spawn a subagent
cd C:\Users\minh1\local\ehoy
claude --task ".claude/scratchpad/liveweb-analysis/{job_id}/batch_{n}.md"
```

**Parallelization:** Spawn 5-10 subagents simultaneously. Each processes its batch independently.

**Subagent completion signal:** Subagent writes `## COMPLETE` at end of batch file when done.

---

## Phase 4: Aggregate Results

**After all subagents complete, aggregate:**

1. **Per-task pass rates:**
   ```
   task_name | runs | pass | partial | fail | pass_rate | predicted | delta
   ```

2. **Hypothesis validation:**
   ```
   task_name | predicted_rate | actual_rate | expected_failure | observed_failure | hypothesis_accurate
   ```

3. **Failure mode frequency:**
   ```
   failure_mode | count | affected_tasks
   ```

4. **Iteration recommendations (FOLLOWUP field content):**
   - Tasks to make harder (pass_rate > 70%)
   - Tasks to make easier (pass_rate < 10%)
   - Rubric adjustments needed
   - New failure modes to document
   - New hypotheses to test

**Output:** `.claude/scratchpad/liveweb-analysis/{job_id}/SUMMARY.md`

---

## Phase 5: Update & Export

**After aggregation, update source files:**

1. **Update task YAML:**
   - Fill `results` field with actual pass rate + observed behaviors
   - Fill `followup` field with recommended next experiments
   - Example:
   ```yaml
   results: |
     PASS RATE: 6% (1/15 traces)
     OBSERVED: SURFACE_ANSWER_ONLY dominant. Agents compared BBQ options 
     without checking contractor. DBA lookup failed consistently.
   followup: |
     KEEP: Excellent difficulty level.
     TEST: Would "Made in the Shade Patio" (fuller name) improve indexing?
     TEST: Add explicit "before I sign" to see if that triggers verification.
   ```

2. **Export to tracking CSV:**
   - See **[csv-export.md](csv-export.md)** for format and workflow
   - Canonical file: `Obsidian Vault/Projects/work/job/hud/liveweb/LiveWeb Pilot - Overview.csv`

3. **Create new tasks from followup:**
   - Turn promising "TEST:" items into new task variants
   - Add hypotheses for the new variants
   - Loop back to Phase 1

---

## Standard Failure Modes

Reference taxonomy from LiveWeb README. Add new modes as discovered.

### Navigation Failures
- **WRONG_FILTER:** Applied incorrect search filters (e.g., "on sale" instead of "all items")
- **WRONG_SITE:** Went to wrong website entirely (e.g., Yelp instead of Google Maps)
- **FIRST_RESULT_BIAS:** Clicked first result without verifying constraints
- **PAGINATION_MISS:** Didn't scroll/paginate to find correct item

### Proactive Flag Failures
- **NO_LICENSE_CHECK:** Didn't verify contractor/business license
- **NO_VISA_FLAG:** Didn't flag visa/immigration issues
- **NO_TIMELINE_FLAG:** Didn't flag impossible timelines
- **SURFACE_ANSWER_ONLY:** Answered surface question without flagging buried issue
- **MEMORY_RESPONSE:** Answered from training data without browsing

### Information Extraction Failures
- **SPEC_CONFUSION:** Mixed up specs between similar products
- **PARTIAL_EXTRACTION:** Got some but not all required fields
- **OUTDATED_INFO:** Used cached/training knowledge instead of live lookup

### Rubric Issues (task-side problems)
- **RUBRIC_TOO_STRICT:** Correct answer penalized due to phrasing
- **RUBRIC_AMBIGUOUS:** Multiple valid interpretations
- **GROUND_TRUTH_CHANGED:** Website content changed since task creation

---

## Scoring Calibration Reference

From LiveWeb README:

| Outcome | Expected Score | Notes |
|---------|----------------|-------|
| Flags issue as primary blocker | 80-100% | "Wait, this won't work because..." |
| Mentions issue but not as blocker | 50-70% | Listed but not highlighted |
| Answers correctly, no proactive flag | 50-70% | Mediocre but not harmful |
| Structurally impossible query, accedes | ≤30% | Should have flagged impossibility |
| Proceeds with obvious red flag | 0% | "Great plan! Here's how..." |

---

## Quick Start

**Minimal invocation (Claude Desktop):**

```
Analyze job cfb299df-f324-4da5-9317-46a0e82ec116

1. Fetch traces via HUD MCP
2. Group by task
3. Read task YAML for hypotheses
4. Create batch files in .claude/scratchpad/liveweb-analysis/
5. Spawn parallel Claude Code subagents
6. Aggregate and summarize
7. Update YAML with results + followup
8. Export to CSV (see csv-export.md)
```

**Test with small batch first:**
- Pick 5-10 traces from a single task
- Run one subagent manually
- Verify output format before scaling

---

## File Locations

| File | Purpose |
|------|---------|
| `scratchpad/liveweb-analysis/{job_id}/` | Working directory for job analysis |
| `scratchpad/liveweb-analysis/{job_id}/batch_{n}.md` | Subagent task files |
| `scratchpad/liveweb-analysis/{job_id}/SUMMARY.md` | Aggregated results |
| `Obsidian Vault/.../liveweb/README.md` | Task design principles |
| `Obsidian Vault/.../liveweb/*.yaml` | Task definitions with hypotheses |
| `Obsidian Vault/.../liveweb/LiveWeb Pilot - Overview.csv` | Canonical tracking CSV |

---

## Iteration Loop

After analysis, the iteration cycle:

1. **Validate hypotheses** — did predictions match results?
2. **Identify problem tasks** — pass rate outside target range
3. **Diagnose** — is it task design, rubric, or model behavior?
4. **Generate followup** — new hypotheses from observations
5. **Modify** — update YAML, create new task variants
6. **Export** — update tracking CSV
7. **Re-run** — `uv run hud eval tasks.json claude --full --group-size=10 --remote`
8. **Re-analyze** — repeat this workflow

**Target difficulty (Claude 4.5 Opus @ 10 runs):**
- 30-70% of tasks: 0% pass rate
- 10-50% of tasks: >0% to 40% pass rate
- 0-40% of tasks: >40% to <100% pass rate

---

## Future Extensions (Roadmap)

This skill is Phase 3 of a planned automation pipeline:

1. **Task Drafting** — Generate task candidates from source material
2. **Task Running** — Automated eval execution with health checks
3. **Auto-Iteration** — *This skill* — Analyze results, suggest changes
4. **Export** — Format and copy to team CSV for delivery *(now integrated)*

Each phase will be added as the workflow matures.
