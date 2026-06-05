---
name: skill-creator-ehoy
description: Creates new Agent Skills for automating repetitive workflows. Use when asked to create, write, design, or generate a skill, when a repeating workflow pattern should be captured, or after non-obvious debugging/workarounds worth preserving.
---

# Skill Creator

*Audience: Both (Desktop + Claude Code)*

## ⚠️ BEFORE STARTING — Fetch Official Docs

**Always read the current Anthropic spec before creating any skill:**

1. **Overview** — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
2. **Best practices** — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

Use `web_fetch` (Desktop) or `curl` (CC) to read these live. Official docs are source of truth — this file fills gaps and adds ehoy conventions.

---

## The Premise: Kaizen (Continuous Improvement)

Skills are **how the system improves itself**.

The core principle: Both human and Claude evolve together. Every valuable pattern captured benefits all future sessions. Every friction point identified becomes a candidate for automation. The document is plastic — everything iterates.

This is kaizen (改善): continuous, incremental improvement. Not "write docs once and forget" but "observe what works, extract it, refine it, repeat."

**The kaizen loop for skills:**
1. Do the work manually, notice friction
2. Do it again, notice patterns
3. Extract the pattern into a skill
4. Future instances execute automatically
5. Observe how it's used, refine based on failures
6. Repeat

Skills aren't static documentation — they're living artifacts that evolve as understanding deepens.

See also: Kaizen section in CPP (Claude Personal Preferences) for the broader philosophy of mutual adaptation.

---

## Skills vs Subagents

Don't confuse these:

| | **Skills** (`.claude/skills/`) | **Subagents** (`.claude/agents/`) |
|---|---|---|
| What | Knowledge loaded into context | Separate agent instance |
| Context | Shared with main conversation | Isolated |
| Platform | Cross-platform | Claude Code only |
| Use for | "How to do X" | "Delegate X to specialist" |

Skills have `name` + `description` frontmatter only. Subagents add `allowed-tools`, `model`, etc.

When to use which? Claude decides dynamically based on whether context isolation, parallelism, or tool restrictions are needed. See `agent-task-workflow/parallel-agents.md` for subagent guidance.

---

This skill covers two concerns:
1. **When/Why** to create skills (strategic — kaizen principles)
2. **How** to format them (tactical — defer to Anthropic docs, fill gaps)

---

# Part 1: When & Why to Create Skills

## Skills Are Workflow Automation, Not Documentation

Skills are **not reference docs** — they're **automation for repetitive workflows**.

The core question: *"Will a future Claude instance need to do this same thing?"*

If yes, capture the pattern once so it executes automatically. If no, just do the task.

---

## When to Create a Skill

**Create a skill when:**

| Signal | Example |
|--------|---------|
| Done 3+ times with cognitive overhead | Session notes, task management, code review patterns |
| Non-obvious solution required investigation | Error resolution, workarounds, debugging discoveries |
| Project-specific conventions differ from defaults | File structures, naming conventions, approval flows |
| Multi-step process can be streamlined | Build → test → deploy sequences, data pipelines |
| Knowledge would be lost between sessions | Tribal knowledge, undocumented APIs, gotchas |

**Don't create a skill when:**

| Signal | Why Not |
|--------|---------|
| One-off task | No reuse value |
| Claude already knows it well | Redundant, adds context bloat |
| Pure reference with no procedure | Use a doc, not a skill |
| Information changes frequently | Will go stale; link to live source instead |
| Task requires human judgment each time | Can't be automated meaningfully |

---

## Extraction Triggers

Kaizen means always asking: *"What just happened that's worth preserving?"*

After completing any significant task, ask:

1. "Did I just spend meaningful time investigating something?"
2. "Would future-me benefit from having this documented?"
3. "Was the solution non-obvious from documentation alone?"
4. "Will this same pattern recur?"

If yes to 2+, consider extracting a skill.

**Automatic triggers:**
- User says "save this as a skill" / "extract a skill from this"
- Non-obvious debugging took >10 minutes
- Workaround discovered through trial-and-error
- Error message was misleading about root cause

See also: [Claudeception SKILL.md](file:///Users/minh1/local/Claudeception/SKILL.md) for detailed extraction criteria.

---

## Skill Quality Gate

Before creating, verify:

- [ ] **Reusable** — Will this help with future tasks?
- [ ] **Non-trivial** — Requires discovery, not just documentation lookup?
- [ ] **Specific** — Can describe exact trigger conditions?
- [ ] **Verified** — Solution actually worked, not just theoretical?
- [ ] **Procedural** — Has steps to execute, not just facts to know?

> **TODO (#260):** Add concrete examples comparing workflow automation vs pure documentation. Show the kaizen loop in action with a real skill's evolution history. Link to self-improving-agents/ patterns.

---

# Part 2: How to Format Skills

## ⚠️ Documentation Gaps Warning

Official Anthropic docs are **not comprehensive**. Key behaviors are underdocumented:
- Split file referencing patterns (see [below](#split-files-critical-pattern))
- Platform-specific loading differences (Desktop vs CC vs API)
- Edge cases in description parsing

The docs say *what* to do but often not *how* or *where*. When behavior doesn't match expectations, the issue is often undocumented nuance, not user error.

---

## Quick Spec Reference

From official docs (fetch for full details):

| Field | Rules |
|-------|-------|
| `name` | lowercase, numbers, hyphens only. Max 64 chars. No "anthropic" or "claude". |
| `description` | Max 1024 chars. No XML tags. Third-person, when-focused. |
| Body | Under 500 lines recommended. Markdown headers for structure. |

**Description must include:**
- *What* the skill does
- *When* to use it (trigger conditions)

---

## ehoy Conventions

**Storage:** `.claude/skills/[skill-name]/SKILL.md`

**Naming:** Gerund form preferred (`processing-pdfs`, `creating-reports`)

**Body format:** Markdown headers (`## Section Name`). XML tags reserved for system prompts (CPP, CLAUDE.md) — skills are docs agents read from disk, not instructions injected into prompts.

**Audience header:** Add `*Audience: Desktop | Claude Code | Both*` after H1 title.

**Frontmatter template:**
```yaml
---
name: lowercase-with-hyphens
description: Third-person description. Use when [specific trigger conditions].
---
```

---

## Split Files: Critical Pattern

The docs say "split content into separate files and reference them" but don't specify **where**.

**The rule:** Reference subfiles **inline at point of use**, not in a directory listing at bottom.

Claude reads top-to-bottom. If it hits a section without a file reference, it won't scroll down to discover subfiles exist. A bottom listing is inventory, not a trigger.

### ✗ Wrong
```markdown
## Daily Note Updates
When logging chats, format links properly.

[...200 lines later...]

## Files in this skill
- chat-link-format.md
```

### ✓ Correct
```markdown
## Daily Note Updates
When logging chats, format links properly. **For formatting rules, see [chat-link-format.md](chat-link-format.md).**
```

### Optional: Quick reference table at top
For 2+ subfiles, add after H1:
```markdown
| If you need to... | Read |
|-------------------|------|
| Format chat links | chat-link-format.md |
| Handle compaction | compaction-handling.md |
```

---

## After Creating (The Loop Continues)

Creating a skill isn't the end — it's the start of the refinement cycle.

1. **Register** — Add to CLAUDE.md skills table if it should auto-invoke
2. **Test** — Does it trigger when expected? Does it NOT trigger when irrelevant?
3. **Cite provenance** — If inspired by external source (blog post, docs, tool, paper), add to skill's notes or README:
   - URL + brief description
   - Related task ID if one exists (e.g. "See #256 for creation context")
   - Log source in Daily Note under References section
4. **Observe** — Watch how future instances use it. Note failures, edge cases, confusion.
5. **Refine** — Update based on observations. Skills are living artifacts, not frozen docs.

The goal: each iteration makes the skill more reliable and more useful. This is kaizen in practice.
