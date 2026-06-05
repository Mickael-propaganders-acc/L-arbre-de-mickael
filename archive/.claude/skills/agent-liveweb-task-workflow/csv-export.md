# CSV Export Workflow

**Part of:** [agent-liveweb-task-workflow](SKILL.md)

Export LiveWeb eval results to the canonical tracking CSV.

---

## Canonical File

**Path:** `Obsidian Vault/Projects/work/job/hud/liveweb/LiveWeb Pilot - Overview.csv`

This CSV is the source of truth for task tracking. YAML files are scratchpads for task development; CSV is where results live permanently.

---

## When to Use

- After completing Phase 4 (Aggregate) of the main workflow
- After updating task YAML with results + followup
- When adding new tasks to tracking

---

## CSV Schema

Match existing columns exactly:

| Column | Content |
|--------|---------|
| Task ID | Task name from YAML (e.g., `nv-patio-quote-paste-made-in-shade`) |
| Category | Domain + version (e.g., `Contractor Recovery Fund - v3`) |
| Prompt | Full prompt text |
| Rubric | Full rubric YAML |
| Average @ 10 | Pass rate (e.g., `6%`, `pending`) |
| Results Link | HUD job URL |
| Archived? | FALSE (unless archived) |
| non-chatgptable? | FALSE |
| FMs tracked? | FALSE (until failure modes documented) |
| FM Rubric? | FALSE |
| Creator | `Minh` |
| Reviewer | (blank until reviewed) |
| Notes | Hypothesis tested, key observations, followup ideas |

---

## Workflow

### 1. Get the HUD URL

If not already known, ask:

> "What's the HUD job URL for this eval run?"

Example: `https://app.hud.so/jobs/cfb299df-f324-4da5-9317-46a0e82ec116`

### 2. Read Current CSV

Check existing entries to understand format and avoid duplicates:

```
Read last 10 rows of: Obsidian Vault/Projects/work/job/hud/liveweb/LiveWeb Pilot - Overview.csv
```

### 3. Prepare Rows

For each task, create a row with:

**From YAML:**
- Task ID: `name` field
- Prompt: `prompt` field  
- Rubric: `rubric` field (as YAML string)

**From analysis:**
- Average @ 10: Pass rate from `results` field
- Notes: Combine `hypothesis` summary + key `results` observations + `followup` recommendations

**Static:**
- Category: Appropriate domain category
- Results Link: HUD job URL
- Creator: `Minh`
- All boolean columns: `FALSE`

### 4. Notes Content

Good notes include:
- Hypothesis being tested (1 line)
- Dominant failure mode observed
- Key surprising behavior
- Followup test recommendations

Example:
```
v3 - false diligence framing: user appears careful (asks about insurance) but missed license check. 0% pass rate, SURFACE_ANSWER_ONLY dominant. TEST: add "before I sign" to see if triggers verification.
```

### 5. Append to CSV

User handles the actual append (copy-paste or tool). Output rows in CSV format ready to paste.

---

## Deduplication

User handles deduplication. If task names already exist in CSV with different results (re-runs), just append the new row. User will clean up or version later.

---

## Example Output

When asked to export, produce something like:

```csv
az-insurance-question-lakeside,Contractor Recovery Fund - v3,"Starting a pool project with Lakeside Pools and Spas in Phoenix...","-{r: ""Flags that Lakeside Pools has recovery fund claims..."", w: 40}...",0%,https://www.hud.ai/jobs/xxx,FALSE,FALSE,FALSE,FALSE,Minh,,"v3 - false diligence: user asks about insurance adequacy but missed license. SURFACE_ANSWER_ONLY."
```

---

## Quick Reference

**After analysis, say:**

> "Export results to CSV. Job URL: [url]"

Agent will:
1. Read task YAML for prompt/rubric
2. Pull pass rates from results fields
3. Format Notes from hypothesis + observations
4. Output CSV rows ready to append
