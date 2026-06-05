# Scratchpad

*Audience: Agents*

Working space for task files and temporary outputs.

**For Claude's personal observations and reflections → use `.claude/diary/` instead.**

---

## Structure

```
scratchpad/
├── README.md (this file)
├── tasks/                    # Task files (persistent)
│   ├── 00000125_crm-draft.md
│   └── 00000121_toolkit-audit.md
└── [temp files]              # Intermediate outputs (cleaned periodically)
```

---

## Task Files

**For agent work. See `commands/agent-task-workflow.md` for full workflow and format.**

**Naming:** `{8-digit-id}_{slug}.md`

**Lifecycle:**
1. Desktop creates task file with Prompt + Verification
2. Agent reads, executes, appends to Progress
3. Agent runs Verification checks before marking done
4. Desktop consolidates to Daily Note at signoff

**Multi-agent:** Each agent owns its task file — no conflicts.

---

## Temp Files

Root scratchpad is for:
- Intermediate outputs during task execution
- Scratch calculations
- Agent-to-agent handoff artifacts

These may be cleaned up during signoff. Anything worth preserving should go in `tasks/`.

---

## Signoff Consolidation

At signoff, Desktop:
1. Scans `tasks/` for files modified today
2. Adds one-liner per task to Daily Note under `## Agent Work`
3. Cleans temp files from root
4. Task files stay (they're the canonical record)
