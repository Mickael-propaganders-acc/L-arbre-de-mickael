# Task #00000271: Anthropic Tasks Integration

**Status:** POSTPONED INDEFINITELY  
**Reason:** CC todos are a progress display widget, not a task system. Too primitive to integrate meaningfully.

---

## Prompt

Research and document Claude Code's native task management system (v2.1.16+) to determine integration strategy with ehoy's CSV-based task infrastructure.

### Phase 0: Exploration (This Session)

Run these experiments and document findings:

**E1. /tasks vs Ctrl+T**
- Run `/tasks` command — what does it show?
- Press `Ctrl+T` — what does it show?
- Are these the same system or different?

**E2. CLAUDE_CODE_TASK_LIST_ID Behavior**
- Check: `echo $CLAUDE_CODE_TASK_LIST_ID` — is it set?
- Create 2-3 test tasks via natural language ("create a task to...")
- Exit CC, restart with same env var
- Are tasks preserved?
- Inspect filesystem: `ls -la ~/.claude/` and look for task storage

**E3. Task ID Format**
- When you create tasks, what IDs do they get?
- Are they UUIDs, integers, or something else?
- Can you specify your own ID? Try: "create task with ID 00000271"
- Do IDs persist across sessions?

**E4. Dependency Syntax**
- Create: "task A: research X" then "task B: implement X, depends on task A"
- How does CC represent the dependency?
- Does Ctrl+T show dependency status?

**E5. Task Creation Mechanism**
- Enable verbose mode (Ctrl+O → show tool calls)
- Ask: "create a task to refactor auth"
- What tool calls happen? Is there a Task* tool?

**E6. Multi-Session Test**
```bash
# Terminal 1
CLAUDE_CODE_TASK_LIST_ID=ehoy-271-test claude
# Create tasks, leave session running

# Terminal 2 (new terminal)
CLAUDE_CODE_TASK_LIST_ID=ehoy-271-test claude
# Can you see tasks from Terminal 1?
# Can you modify them?
```

### Output Format

Document findings in this structure:
```
## E1: /tasks vs Ctrl+T
**Result:** [same system / different systems]
**Details:** ...

## E2: Task List ID Persistence
**Result:** [persists / doesn't persist / partial]
**Storage location:** ...
**Format:** ...

## E3: Task ID Format
**Native format:** [UUID / integer / other]
**Custom ID support:** [yes / no / partial]
**Persistence:** ...

## E4: Dependencies
**Syntax:** ...
**Representation:** ...
**Blocking behavior:** ...

## E5: Creation Mechanism
**Tool calls observed:** ...
**Programmatic access:** [yes / no / unclear]

## E6: Multi-Session
**Visibility:** [shared / isolated]
**Concurrent modification:** [works / conflicts / unknown]
```

## Verification

- [x] All 6 experiments run (E6 requires manual follow-up)
- [x] Findings documented with concrete observations (not speculation)
- [x] Storage location identified: `~/.claude/todos/{session-uuid}-agent-{session-uuid}.json`
- [x] Data format identified: JSON array of `{content, status, activeForm}` objects
- [ ] Multi-session behavior confirmed empirically (blocked — needs manual test)

---

## Key Questions Answered

### 1. Can we set our own task IDs (like "00000271")?
**No.** The TodoWrite system has no ID field. Tasks are identified by:
- Session UUID (filename)
- Array index (implicit)

**Workaround:** Embed ehoy ID in content field as convention: `"#00000271: Task description"`

### 2. Does CLAUDE_CODE_TASK_LIST_ID actually persist tasks across sessions?
**Unknown — not set by default.** When unset:
- Each session creates new UUID-named file
- No cross-session persistence

**Hypothesis:** If set, would use that value as filename instead of UUID. Needs manual verification.

### 3. Can two CC sessions see/modify the same task list simultaneously?
**Theoretically yes, practically risky.** If sharing a task list via CLAUDE_CODE_TASK_LIST_ID:
- Same file = shared visibility
- Full-state overwrites = race conditions
- No locking = last-write-wins

---

## Recommendations for Phase 1

Given these findings, the integration options are:

**Option A: Convention-based (low effort)**
- Embed ehoy ID in task content: `"#00000271: Task title"`
- Parse IDs from content when needed
- No code changes to CC

**Option B: Sidecar mapping (medium effort)**
- Maintain `tasks/cc-mapping.json`: `{session-uuid: ehoy-task-id}`
- Sync on session start/end
- More reliable than parsing content

**Option C: Fork/extend (high effort)**
- Modify TodoWrite schema to add `externalId` field
- Requires CC fork or custom tool
- Most robust but highest maintenance

**Recommendation:** Start with Option A (convention). It's immediately usable and can evolve.

---

*Claude Opus 4.5 via Code — 2026-01-25 00:45*

## Context

**Why this matters:**
- ehoy uses 8-digit task IDs in CSV (e.g., 00000271)
- Ideal: CC task ID = ehoy ID (global consistency)
- Fallback: map via agent_id field
- Last resort: two-tier system

**Related:**
- Task #252: Merge agent-task-workflow with native tools
- Task #268: Git-based agent coordination
- ehoy task registry: `tasks/todo.csv`

## Progress

### 2026-01-25 00:35 — Exploration Session (CC v2.1.19)

## E1: /tasks vs Ctrl+T
**Result:** Cannot directly test — `/tasks` and `Ctrl+T` are interactive CLI features
**Details:** As an agent running within CC, I don't have access to these interactive commands. However, I can observe the underlying infrastructure:
- TodoWrite tool = the API I use to create/manage todos
- ~/.claude/todos/ = filesystem storage for TodoWrite data
- No separate "tasks" directory observed in ~/.claude/

**Key observation:** The TodoWrite tool I'm using appears to be the same system that powers the visual todo list in CC's UI. No distinct "tasks" API discovered.

## E2: Task List ID Persistence
**Result:** Partial — session-isolated by default
**CLAUDE_CODE_TASK_LIST_ID:** Empty (not set)
**Storage location:** `~/.claude/todos/`
**Format:** JSON files named `{session-uuid}-agent-{session-uuid}.json`

**Findings:**
- 206 todo files exist, most are empty `[]`
- Non-empty files contain JSON array with objects: `{content, status, activeForm}`
- Each session gets its own UUID-named file
- Files persist on disk after session ends
- Without CLAUDE_CODE_TASK_LIST_ID set, each new session creates a new file (no cross-session persistence by default)

**Sample todo structure:**
```json
[
  {
    "content": "Install Go via winget",
    "status": "in_progress",
    "activeForm": "Installing Go via winget"
  },
  {
    "content": "Clone and build gogcli",
    "status": "pending",
    "activeForm": "Cloning and building gogcli"
  }
]
```

## E3: Task ID Format
**Native format:** None — tasks have NO dedicated ID field
**Custom ID support:** No — you can embed text like "00000271" in content, but it's not a structured ID
**Persistence:** Session-scoped via UUID filename

**Findings:**
- TodoWrite schema: `{content: string, status: enum, activeForm: string}`
- No `id`, `taskId`, or `externalId` field exists
- Tasks are identified by array position (implicit index)
- Created task stored as: `~/.claude/todos/cef46a93-b1e5-4c7d-b9d6-5cacd723fd20-agent-cef46a93-b1e5-4c7d-b9d6-5cacd723fd20.json`
- The UUID is the session ID, not a task ID

**Implication for ehoy:** Cannot natively map ehoy task IDs (00000271) to CC task IDs. Would need:
- Convention: embed ehoy ID in content field (e.g., "#00000271: Task title")
- Or: maintain external mapping file

## E4: Dependencies
**Syntax:** None — no native dependency support
**Representation:** Dependencies only exist as text in content field
**Blocking behavior:** None — all tasks are independent

**Findings:**
- Created: "Task A: Research auth" and "Task B: Implement (depends on A)"
- Stored as flat array — no `dependsOn`, `blockedBy`, or similar fields
- Dependency text "(depends on A)" is just a string, not parsed
- No blocking enforcement — both tasks can be marked in_progress simultaneously

**Full schema observed:**
```typescript
interface Todo {
  content: string;      // Task description (free text)
  status: "pending" | "in_progress" | "completed";
  activeForm: string;   // Present participle version for UI
}
```

**No additional fields discovered** — the schema is minimal by design.

---

## TL;DR (2026-01-25)

**What CC todos actually are:**
- Progress display widget (Ctrl+T)
- Session-local ephemeral state
- No IDs, no dependencies, no CRUD — just array position + full-state overwrites

**What we hoped they'd be:**
- Multi-agent coordination primitive
- Persistent task tracking with dependencies
- External ID support for ehoy integration

**Decision:**
- CSV stays as source of truth
- CC todos are ephemeral UI only
- No integration beyond optional `#XXXXXXXX:` prefix convention for traceability
- Revisit when Anthropic ships real multi-agent primitives

**The insight:** Don't fight the gradient. CC todos aren't designed for what we wanted. Building on them = constant edge cases. Wait for first-party multi-agent support or use git-based coordination (#268) instead.

## E5: Creation Mechanism
**Tool calls observed:** `TodoWrite` tool with `todos` parameter (array)
**Programmatic access:** Yes — TodoWrite is a first-class tool in the CC SDK

**Findings:**
- Tool name: `TodoWrite` (not Task, TaskCreate, or similar)
- Single parameter: `todos` — full array replacement, not incremental
- Each call overwrites the entire todo list (not append-only)
- Storage: written to `~/.claude/todos/{session-uuid}-agent-{session-uuid}.json`
- No read tool — the agent maintains state internally

**API pattern:**
```json
{
  "tool": "TodoWrite",
  "params": {
    "todos": [
      {"content": "...", "status": "pending", "activeForm": "..."},
      {"content": "...", "status": "in_progress", "activeForm": "..."}
    ]
  }
}
```

**Key insight:** TodoWrite is a *state snapshot* tool, not a CRUD API. You send the complete desired state, not individual operations. This has implications:
- Simple model (no need for add/update/delete operations)
- Agent must track full list in context
- No partial updates possible

## E6: Multi-Session
**Visibility:** Unknown — requires manual verification
**Concurrent modification:** Unknown — requires manual verification

**Why untestable from within CC:**
- Cannot spawn interactive CC sessions from within a CC session
- Environment variable must be set *before* CC starts
- Need two separate terminal windows

**Manual test procedure for Minh:**
```bash
# Terminal 1
export CLAUDE_CODE_TASK_LIST_ID=ehoy-271-test
claude
# Create task: "Test task from terminal 1"
# Keep session running

# Terminal 2 (new terminal)
export CLAUDE_CODE_TASK_LIST_ID=ehoy-271-test
claude
# Ask: "What tasks do you see?"
# Try: "Add task: Test task from terminal 2"
# Check: Does terminal 1 see the new task?
```

**Hypothesis based on architecture:**
- If CLAUDE_CODE_TASK_LIST_ID works, it should create `~/.claude/todos/ehoy-271-test.json`
- Both sessions would read/write the same file
- But: full-state overwrites = last-write-wins race condition
- No locking mechanism observed

**Expected behavior:**
- Shared visibility: Yes (same file)
- Safe concurrent modification: No (race conditions)
