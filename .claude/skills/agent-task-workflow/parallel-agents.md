# Parallel Agents

**Full reference:** `.claude/reference/claude-code.md` → Parallel Agents / Subagents, Worktree Setup

---

## Quick Reference

**Worktree setup:** Symlink gitignored folders:
```bash
cmd /c mklink /D "<worktree>/secrets" "C:\Users\minh1\local\ehoy\secrets"
```

**File ownership:** Each agent owns its task file. Don't touch another agent's file.

**Subagent decision:** Use when embarrassingly parallel, need fault isolation, or checkpointing. Avoid for tight iterative loops or shared state mutation.

**The meta-question:** Every subagent boundary is information loss. Worth it only when isolation/parallelism benefits exceed context cost.
