# Task #00000569: HUD Trace QA -- Torchtitan Taskset

## Slack Thread

Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1774655602078399
Channel: C08HLS8N831 | thread_ts: 1774655602.078399

## Prompt

Analyze all 9 torchtitan agent evaluation traces (5 runs each, 45 total) from the Grok 4.20 Beta evaluation run. For each trace, determine why the agent succeeded or failed, whether grading criteria are fair, and write structured analysis to the Notion QA database.

### Data Sources

**HUD Telemetry API:**
- Base: `https://api.hud.ai/telemetry/`
- Auth: `Authorization: Bearer $(cat ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/hud_key.txt)`
- `GET /traces/{trace_id}?include_trajectory=true` for full trace with trajectory

**Notion MCP (via OAuth):**
- Token refreshes hourly. Orchestrator handles refresh.
- Database: "Torchtitan trace analysis" (data source: `collection://4881ca0e-a3c4-421c-bc43-36dd7e2e2c83`)

**Task reference file:** `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/TASK.md` (trace IDs, page ID mappings, output format spec)

### Output Format

**NEW Failure Modes** (per run, in the Notion column):
```
✅ `grader_name` (weight): What the agent did right. Cite [Step N], describe action/decision.

❌ `grader_name` (weight): What went wrong. Cite [Step N], quote commands/errors. What agent did vs expected.
```

- Cite every claim with [Step N]
- Enough detail to understand without checking full trace
- If same issue as another run: "Same issue as Run N" + brief recap with this run's step numbers
- No emdashes (use -- instead)
- For 1.0 scores: verify agent actually did the right thing
- If the agent hit a timeout (step limit, wall-clock, or environment timeout), note it explicitly. If the timeout directly caused grader failures (e.g., agent was on track to fix but ran out of steps), flag this in the analysis and assess whether the step/time budget was reasonable for the task complexity.

**NEW Callout** (first row per task, covers all 5 runs):
```
Prompt: [key parts quoted]
Graders: [each grader, weight, what it checks]
Gold fix: [expected fix]
[CRITERIA] Fair / Somewhat vague / Unfair. Assessment of prompt clarity, grader fairness, whether criteria match reasonable agent behavior.
[NOTE] Only if flagging something important.
```

### Workflow Per Task

0. **Prompt + grader check:** Fetch one trace to extract prompt, graders, and gold fix. Show to Minh for quick reasonableness check before spawning subagents. Note any discrepancies (e.g., stale gold patches vs updated graders).
1. Fetch all 5 trace JSONs from HUD API (with trajectory)
2. Spawn 5 subagents (1 per run) to analyze each trajectory
3. Collect results, write callout (criteria + cross-run patterns)
4. Push failure modes + callout to Notion via MCP
5. Move to next task

### Task Order (9 tasks)

| # | Task | Traces Source | Avg Score |
|---|------|--------------|-----------|
| 1 | tt_ds_set_device | edited (new) | 0.40 |
| 2 | tt_ep_memory_leak | edited (new) | 0.16 |
| 3 | tt_sac_save_list | edited (new) | 0.80 |
| 4 | tt_flash_attn_val | edited (new) | 0.64 |
| 5 | tt_val_skip_batch | original job | 0.38 |
| 6 | tt_autocast_tp | original job | 0.46 |
| 7 | tt_flux_exif | original job | 0.32 |
| 8 | tt_moe_grad_tp | original job | 0.85 |
| 9 | tt_rope_ind_cast | original job | 0.18 |

### Constraints

- 5 concurrent subagents max per task batch
- Notion OAuth token expires hourly -- refresh before each task batch
- Properties-only updates -- do not shift/reorder rows

## Verification

- [ ] All 9 tasks have NEW Failure Modes filled for all 5 runs each (45 entries)
- [ ] All 9 tasks have NEW Callout on first row with [CRITERIA] assessment
- [ ] NEW Score and NEW Avg score populated for all rows
- [ ] No rows shifted/reordered in Notion

## Progress

### 2026-03-27 17:00 PDT
**Setup:** Established Notion MCP access (OAuth), HUD telemetry API access. Created database columns (NEW Trace, NEW Score, NEW Avg score, NEW Failure Modes, NEW Callout, NEW QA). Populated all trace links and scores from Google Sheet data.

### 2026-03-27 18:00 PDT
**First pass (old traces):** Completed tt_deepseek_set_device analysis with 5 subagents. Pushed failure modes + callout to Notion. Format iterated with Minh through 3 revisions.

### 2026-03-27 18:55 PDT
**Trace replacement:** 4 edited tasks (tt_ds_set_device, tt_ep_memory_leak, tt_sac_save_list, tt_flash_attn_val) had traces replaced with new re-run data from Google Sheet. Old failure modes cleared.

### 2026-03-27 19:05 PDT
**Task file created.** Format approved by Minh. Ready to begin systematic analysis starting with tt_ds_set_device.
# HUD Trace QA Analysis Task

## Objective
Analyze agent traces from HUD evaluation runs. For each trace, determine why the agent succeeded or failed, whether grading criteria are fair, and write structured analysis for the Notion QA database.

## Output Format

### NEW Failure Modes (per run)
One entry per grader, with checkmark or red X:

```
✅ `grader_name` (weight): What the agent did right. Cite specific [Step N] and describe the action/decision.

❌ `grader_name` (weight): What went wrong. Cite specific [Step N], quote commands or errors where relevant. Describe what the agent did vs what was expected.
```

Rules:
- Cite every claim with [Step N]
- Give enough detail that a reader understands what happened without checking the full trace
- If the same issue as another run, write "Same issue as Run N" + brief recap with this run's specific step numbers
- No emdashes (use -- instead)
- For agents that scored 1.0/100%, verify the agent actually did the right thing (not just lucky grading)

### NEW Callout (first row only, covers all 5 runs)

```
Prompt: [quote the key parts of the prompt]

Graders: [list each grader, weight, what it checks]

Gold fix: [describe the expected fix]

[CRITERIA] Start with fairness assessment: Fair / Somewhat vague / Unfair. Then explain why.
Assess whether:
1. The prompt clearly communicates what the agent should do
2. The graders match what a reasonable agent would attempt given the prompt
3. Any grader is too narrow (e.g., file-specific when multiple files are valid)
4. If execution is expected, does the prompt indicate that?
Suggestion: concrete recommendation for prompt or grader improvement if needed.

[NOTE] Only if something important to flag. High variance patterns, grader edge cases, etc.
```

## Data Sources

### HUD Telemetry API
- Base: `https://api.hud.ai/telemetry/`
- Auth: `Authorization: Bearer $HUD_KEY`
- Key file: `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/hud_key.txt`
- Endpoints:
  - `GET /traces/{trace_id}?include_trajectory=true` -- full trace with trajectory
  - `GET /job/{job_id}/trace-ids` -- list all trace IDs for a job

### Notion MCP (via OAuth)
- Token refreshes every hour. Parent orchestrator handles refresh.
- Database: "Torchtitan trace analysis" (data source: `collection://4881ca0e-a3c4-421c-bc43-36dd7e2e2c83`)
- Columns to write:
  - `NEW Failure Modes` (text) -- per-run analysis
  - `NEW Callout` (text) -- task-level analysis (first row only)
  - `NEW QA` (text) -- unused for now

### Trace Data Files
- Raw traces: `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/trace_{trace_id}.json`
- Trace summaries: `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/trace_summary_{trace_id}.txt`
- All traces for current job: `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/hud_traces.json`

## Task-to-Notion Page ID Mapping

### tt_deepseek_set_device (tt_ds_set_device)
| Run | Page ID | 
|-----|---------|
| 1 | 3300ab86437b80f5be97e4f6a6860974 |
| 2 | 3300ab86437b804696f0d9cf06c5975f |
| 3 | 3300ab86437b80599367f182a6de0d79 |
| 4 | 3300ab86437b8052ae72e55fcaacf331 |
| 5 | 3300ab86437b8061acecfed1d39f8680 |

### tt_ep_memory_leak
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b80f19017cd114ef22cca |
| 2 | 3300ab86437b805894abdf201b94abef |
| 3 | 3300ab86437b80dda1a3cdf9eb2e1c59 |
| 4 | 3300ab86437b80ee950bf131487b0371 |
| 5 | 3300ab86437b80b49ae6f281b3fa73b2 |

### tt_sac_save_list
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b80119fc2e185a9fa308e |
| 2 | 3300ab86437b8071b79bdfac463a5e85 |
| 3 | 3300ab86437b80aba4a6fdf59b284bc7 |
| 4 | 3300ab86437b80cdbc4df4b04118ed28 |
| 5 | 3300ab86437b803891dee8b2abfc7f38 |

### tt_val_skip_batch
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b80c4b76ec146859b8382 |
| 2 | 3300ab86437b8015977cfdf4ce713495 |
| 3 | 3300ab86437b801ab8d6e29e0bc64c19 |
| 4 | 3300ab86437b80df82d2fecf2b47c4be |
| 5 | 3300ab86437b80fd86a6e4586379c325 |

### tt_autocast_tp
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b807eaf80f76bfe45fde9 |
| 2 | 3300ab86437b8091aae4caf5563a7ef9 |
| 3 | 3300ab86437b804aba24d160ad7f3e52 |
| 4 | 3300ab86437b80f7b694cfc3d5a4e3a6 |
| 5 | 3300ab86437b806ebd16fb24fe98be64 |

### tt_flash_attn_validation (tt_flash_attn_val)
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b800184d0d4025fe94a35 |
| 2 | 3300ab86437b807094ddd02467b53eb0 |
| 3 | 3300ab86437b8072ac7fc727252b0636 |
| 4 | 3300ab86437b800fbe7ecbdbefb098b5 |
| 5 | 3300ab86437b8045acbff079e77de035 |

### tt_flux_exif
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b80bd8056d22430b4c9de |
| 2 | 3300ab86437b801a8cd8e82d1b66f729 |
| 3 | 3300ab86437b802480fcda9aa8270e19 |
| 4 | 3300ab86437b807db5c5e61bb65e0fcb |
| 5 | 3300ab86437b800bbf61c7fc0c03956d |

### tt_moe_grad_tp
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b80b093a5e7525be72b40 |
| 2 | 3300ab86437b800ca046fae30abf4473 |
| 3 | 3300ab86437b80aea033e04cff9e0e58 |
| 4 | 3300ab86437b80b6b0bbe192198d49ab |
| 5 | 3300ab86437b8047b52ffb8b592bb98e |

### tt_rope_inductor_cast (tt_rope_ind_cast)
| Run | Page ID |
|-----|---------|
| 1 | 3300ab86437b809ba6e9fa9297569410 |
| 2 | 3300ab86437b805b84e2d60dbb27a8f6 |
| 3 | 3300ab86437b80df9971e75c4254e5d9 |
| 4 | 3300ab86437b809ba3eae340098920ea |
| 5 | 3300ab86437b8094bb16d18ae9940431 |

## Current Trace Links (from Google Sheet, "edited" tasks use new traces)

### Edited tasks (new traces from re-runs):
- tt_ds_set_device: 9fed3587, 2c4ddd18, 51cb93ea, ab93e5c4, 13bb38e6 (scores: 0, 0, 1, 1, 0)
- tt_ep_memory_leak: 4932bb73, 64678a8e, 58dcd5b8, fd64a0c7, b1af996c (scores: 0, 0.2, 0.2, 0.2, 0.2)
- tt_sac_save_list: 88002157, eadfe206, 8406d9fa, 69e5cd22, c17fcd53 (scores: 1, 1, 0, 1, 1)
- tt_flash_attn_val: 850292f6, 88cc593b, e7abfdbb, 8cf039fb, 69fd1071 (scores: 0.4, 1, 1, 0.4, 0.4)

### Non-edited tasks (traces from original job 9956afef):
- tt_val_skip_batch: cc629b8f, 9e66a798, 2db581fa, ff2b9bf6, c2ceee5f (scores: 0, 0, 0.45, 1, 0.45)
- tt_autocast_tp: ba5bc5fc, 27d4cdd3, b45efbac, e406a8d1, 295c57ea (scores: 0.1, 0.4, 0.7, 0.4, 0.7)
- tt_flux_exif: 0bd91054, 1b48e53a, b0330e68, e8496825, 56f513c2 (scores: 0.4, 0.4, 0, 0.4, 0.4)
- tt_moe_grad_tp: bf9ac24e, a2bb7098, ff29623a, 4d26a55e, e18e041d (scores: 0.75, 0.75, 1, 0.75, 1)
- tt_rope_ind_cast: 550d99ff, aa17d334, 367bc993, fa4683ce, b54ba7fd (scores: 0.9, 0, 0, 0, 0)

## Workflow

1. Orchestrator fetches trace data from HUD API and saves to `ehoy/tasks/task-files/00000569-hud-trace-qa-torchtitan/trace_{id}.json`
2. Orchestrator spawns 5 subagents (1 per run) with trace file path
3. Each subagent:
   a. Reads the trace JSON
   b. Extracts trajectory steps, grader results, prompt, gold fix
   c. Writes failure mode analysis following the format above
   d. Returns the analysis text
4. Orchestrator:
   a. Collects all 5 results
   b. Writes the callout (criteria assessment + cross-run patterns)
   c. Pushes all to Notion via MCP
5. Move to next task, repeat
