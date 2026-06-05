# Task #252: Merge agent-task-workflow with Native Anthropic Task* Tools

## Context

CC-Mirror discovered that Claude Code has native multi-agent orchestration tools (TaskCreate, TaskGet, TaskUpdate, TaskList) hidden behind `sU() { return !1 }` in cli.js. These tools are functionally identical to what we independently built in agent-task-workflow.

**Goal:** Merge our implementation with native Anthropic tooling to reduce maintenance overhead and benefit from future first-party updates.

**Key insight:** The implementations are ~90% identical. The delta is small but needs precise mapping to avoid silent failures.

---

## Phase 0: Enable Native Task* Tools via CC-Mirror

**Objective:** Enable hidden team mode using CC-Mirror (handles minifier name changes automatically).

**Decision:** Use CC-Mirror instead of manual patch because:
- Function name changes between versions (was `sU()`, now `Lv()` in 2.1.9)
- CC-Mirror auto-detects and patches correctly
- Bonus: can experiment with other providers later
- Clean isolation from main Claude Code install

**Installation:**
```powershell
# Create patched variant with team mode (uses Anthropic API, just enables hidden tools)
npx cc-mirror quick --provider mirror --name mclaude
```

**Verification:**
- [ ] `mclaude` command works
- [ ] Can invoke `TaskCreate` without error
- [ ] Can invoke `TaskList` and see created task
- [ ] Understand where task JSON files are stored

**Storage location:**
```
~/.cc-mirror/mclaude/config/tasks/<team>/
├── 1.json
├── 2.json
└── 3.json
```

**Team naming:** Based on project folder name (e.g., `mclaude-ehoy` for this repo).

**Deprecation note:** If Anthropic officially releases team mode, we can:
1. Switch back to stock `claude` command
2. Remove CC-Mirror dependency
3. Update agent-task-workflow to use native tools directly

---

## Phase 1: Field-by-Field Mapping

### Native Task* Schema (from CC-Mirror docs)

```json
{
  "id": "1",
  "subject": "Implement user authentication",
  "description": "Add login/logout with JWT tokens...",
  "status": "open",
  "owner": "worker-001",
  "blockedBy": [],
  "blocks": ["2", "3"],
  "comments": [{ "author": "team-lead", "content": "Priority: high" }]
}
```

### Our Current Schema

**todo.csv columns:**
```
id, title, status, category, project, created, due, leverage, notes
```

**Task file sections:**
```markdown
# Task #{id}: {title}
## Prompt
## Verification
## Progress
```

### Mapping Table

| Our Field | Native Field | Notes |
|-----------|--------------|-------|
| `id` (8-digit) | `id` (string) | ✅ Compatible — native accepts any string |
| `title` | `subject` | ✅ Rename only |
| `status` (ready/active/done/blocked) | `status` (open/in_progress/done) | ⚠️ Map: ready→open, active→in_progress |
| `category` (human/agent) | — | ❌ No native equivalent — keep in CSV only |
| `project` | — | ❌ No native equivalent — keep in CSV only |
| `created` | — | ❌ No native equivalent — keep in CSV only |
| `due` | — | ❌ No native equivalent — keep in CSV only |
| `leverage` | — | ❌ No native equivalent — **our unique value-add** |
| `notes` | `description` | ✅ Rename only |
| `blocked_by` | `blockedBy` | ✅ Identical semantics, camelCase rename |
| `blocks` | `blocks` | ✅ Identical |
| `owner/assignee` | `owner` | ✅ Identical |
| `Prompt` section | `description` | ⚠️ Native has single description; we have Prompt + Verification |
| `Verification` section | — | ❌ No native equivalent — **our unique value-add** |
| `Progress` section | `comments` array | ⚠️ Different format: markdown vs JSON array |

### Key Differences

1. **Status values:** Our `ready` → native `open`, our `active` → native `in_progress`
2. **Progress/Logging:** We use markdown Progress section, native uses `comments` array
3. **Verification:** Native has no equivalent — we keep this
4. **Leverage rationale:** Native has no equivalent — we keep this
5. **CSV metadata:** category, project, created, due — native doesn't track these

---

## Phase 2: Logging Architecture Question

**The big unknown:** Where does native logging go?

**CC-Mirror approach (from SKILL.md):**
- Tasks stored as JSON files in `~/.cc-mirror/<variant>/config/tasks/<team>/`
- Comments are part of the task JSON
- No separate Progress section — comments serve this purpose

**Our approach:**
- Task file markdown in `scratchpad/tasks/{id}_{slug}.md`
- Progress section with timestamped entries
- Human-readable, git-trackable

**Options:**

### Option A: Keep our logging, use native for orchestration only
- Use native `TaskCreate`, `TaskGet`, `TaskUpdate`, `TaskList` for state management
- Keep our markdown task files for human-readable logging
- Sync layer: agent writes to both (native JSON + our markdown)

### Option B: Migrate to native logging (comments array)
- Use native `comments` array for Progress
- Lose markdown formatting, gain native integration
- Would need to parse JSON to read progress

### Option C: Hybrid — native for blocking/status, ours for everything else
- Use native `blockedBy`/`blocks` for dependency graph
- Use native `status` for state machine
- Keep our markdown for Prompt, Verification, Progress
- Essentially: native as "orchestration layer", ours as "execution layer"

**Recommendation:** Option C — native handles what it's good at (dependency graph, status, multi-agent coordination), we keep what we're good at (human-readable logging, verification checks, leverage rationale).

---

## Phase 3: Dedup Instructions

**Files to audit:**

1. `.claude/skills/agent-task-workflow/SKILL.md` — main agent SOP
2. `.claude/skills/agent-task-workflow/groupchat-coordination.md` — GC commands
3. `.claude/skills/agent-task-workflow/parallel-agents.md` — worktrees, subagents
4. `.claude/skills/agent-task-workflow/session-identification.md` — JSONL correlation

**Questions for each file:**
- Does native tooling replace any of this?
- What's unique to our workflow that we must keep?
- What's redundant with native and can be removed?

**Likely outcomes:**

| File | Verdict |
|------|---------|
| SKILL.md | ⚠️ Heavy edit — replace task lifecycle with native tools, keep logging/verification |
| groupchat-coordination.md | ✅ Keep — native has no messaging equivalent |
| parallel-agents.md | ⚠️ Light edit — native has `run_in_background=True`, may simplify |
| session-identification.md | ✅ Keep — native doesn't solve JSONL correlation |

---

## Phase 4: Implementation Plan

### Step 4.1: Enable Native Task* Tools
- [ ] Choose method (CC-Mirror vs manual patch)
- [ ] Verify tools work
- [ ] Document storage location

### Step 4.2: Update SKILL.md
- [ ] Replace manual task pickup with `TaskGet`
- [ ] Replace status updates with `TaskUpdate`
- [ ] Add native tool invocation examples
- [ ] Keep Verification and Progress sections

### Step 4.3: Update todo.csv Schema (if needed)
- [ ] Ensure `blocked_by` column exists (it does)
- [ ] Consider adding `native_id` column if native IDs differ from ours

### Step 4.4: Test Workflow
- [ ] Create task via native `TaskCreate`
- [ ] Pick up task via native `TaskGet`
- [ ] Log progress (our way + native `TaskUpdate` with comment)
- [ ] Mark done via native `TaskUpdate`
- [ ] Verify dependency unblocking works

### Step 4.5: Document Hybrid Approach
- [ ] Update CLAUDE.md with native tool availability
- [ ] Add "Native Task* Tools" section to SKILL.md
- [ ] Clarify when to use native vs our markdown

---

## Verification

- [ ] Native `TaskCreate` works and creates task
- [ ] Native `TaskList` shows created task
- [ ] Native `TaskUpdate` can change status and add comments
- [ ] Dependency unblocking works (complete task A, task B becomes unblocked)
- [ ] Our Progress logging still works alongside native
- [ ] Our Verification section still works
- [ ] No breaking changes to existing workflow

---

## Progress

### 2025-01-19 17:XX SGT — Discovery & Pivot Decision

**Confirmed:** Native Task* tools exist in Claude Code 2.1.9
- `createTask` appears 6 times in cli.js (task store infrastructure)
- `_taskStore` referenced 13 times
- Gate function exists but name changed: was `sU()`, now `Lv()` in current build

**Finding:** Manual patching is fragile — minifier changes function names between versions.

**Decision:** Use CC-Mirror for Phase 0:
```powershell
npx cc-mirror quick --provider mirror --name mclaude
```

Benefits:
1. Auto-handles minifier name changes
2. Clean isolation from main install
3. Option to experiment with other providers later
4. Easy deprecation path if Anthropic releases team mode publicly

**Next:** Install CC-Mirror and verify `TaskCreate` works.

---

## Open Questions

1. **Storage location without CC-Mirror:** If we patch cli.js directly (no CC-Mirror), where do native tasks store?
2. **Team isolation:** Native uses `<team>` folders for project isolation. How does this map to our per-project approach?
3. **ID format:** Native uses simple integers ("1", "2"). We use 8-digit (`00000252`). Compatible?
4. **Subagent spawning:** Native has `Task(run_in_background=True)`. Does this replace our worktree approach?
5. **TodoWrite blocking:** CC-Mirror "blocks TodoWrite to encourage use of team tools". Do we want this?

---

## References

- CC-Mirror repo: https://github.com/numman-ali/cc-mirror
- Team mode docs: https://github.com/numman-ali/cc-mirror/blob/main/docs/features/team-mode.md
- Orchestrator skill: https://github.com/numman-ali/cc-mirror/blob/main/src/skills/orchestration/SKILL.md
- Our agent-task-workflow: `.claude/skills/agent-task-workflow/`
- This discovery chat: (current session)
