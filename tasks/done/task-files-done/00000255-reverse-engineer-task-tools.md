# Task #255: Reverse-Engineer Native Task* Tools

**Status:** ready
**Created:** 2026-01-19
**Related:** #252 (merge native task tools)

---

## Objective

Exhaustively document the hidden Task* multi-agent orchestration tools in Claude Code by reverse-engineering cli.js. Output: complete specification that lets us enable and use them.

---

## Agent Prompt

```
You are reverse-engineering Claude Code's hidden multi-agent Task* tools (TaskCreate, TaskGet, TaskUpdate, TaskList). These tools exist but are gated behind a boolean function that returns false.

**Target file:** 
~/.npm/lib/node_modules/@anthropic-ai/claude-code/cli.js (legacy Windows: C:\Users\minh1\AppData\Roaming\npm\...)

**What we know:**
- Tools exist: createTask, getTask, storeTaskResult, updateTaskStatus found in file
- _taskStore infrastructure exists (13 references)
- Gate pattern: `function XX(){return!1}` where XX is a short minified name
- CC-Mirror patches this to `return!0` to enable team mode
- In version 2.1.9, function names changed from earlier versions (was sU, now different)

**Your mission — adaptive parallel search:**

### Strategy: Find one, use it to find the rest

1. **Spawn subagents in parallel** to search for ANY of these targets:
   - TaskCreate tool definition
   - TaskGet tool definition  
   - TaskUpdate tool definition
   - TaskList tool definition
   - _taskStore conditional gates
   - "team" or "orchestrat" related code

2. **The moment ANY subagent finds something:**
   - Document the pattern immediately (tool structure, gate function, naming convention)
   - Share the pattern with other subagents
   - Use discovered patterns to find remaining tools

3. **Iterate until all 4 Task* tools are fully documented**

4. **Once tools found, identify the master gate:**
   - What function gates isEnabled() for these tools?
   - Verify it's not used for unrelated features (we found Lv() is keybindings, au() is TodoWrite)
   - Document how to identify it across versions (by context, not name)

5. **Write the patch** — version-agnostic command that finds gate by behavior

### Search hints from prior investigation:
- `function [A-Za-z]{1,3}(){return!1}` — 4 matches found: Lv, au, Jg, ne
- Lv() = keybindings (confirmed by log message)
- au() = TodoWrite tool gate (isEnabled(){return!au()})
- _taskStore at position ~6223667
- getTask, storeTaskResult, updateTaskStatus exist in file
- Tool registration pattern: `isEnabled(){return XX()}` where XX is gate function

**You have autonomy to try different approaches if the above strategy isn't working.**

**Output format:**
Log all findings to the **Progress section below**. Structure:
1. Gate function identification (name, position, surrounding context)
2. All Task* tool schemas
3. Task storage location and format
4. Patch command that works across versions
5. Verification steps

Use GroupChat for subagent coordination if needed.

**Constraints:**
- cli.js is ~11MB minified — use targeted searches, not full file reads
- Function names change between versions — identify by behavior/context, not name
- Document your search strategy so we can reproduce
```

---

## Progress

*Agent fills this section as work proceeds.*

---

## Notes

- Can run overnight if needed
- Findings go in Progress section above
- Related CC-Mirror docs: https://github.com/numman-ali/cc-mirror/blob/main/docs/features/team-mode.md
