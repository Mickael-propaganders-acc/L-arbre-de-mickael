# Task #00000234: Migrate Commands to Skills

## Prompt

Migrate existing `.claude/commands/` to the official Skills format in `.claude/skills/`.

### Context

**Why:** Skills auto-trigger from description matching, work across Claude Desktop + claude.ai + API, and can bundle executable scripts. Commands are legacy — skills are strictly more powerful.

**Current commands:**
| File | Purpose | Migration Note |
|------|---------|----------------|
| `session-notes.md` | Logging conventions | **High priority** — currently requires manual CLAUDE.md wiring to auto-trigger. Should be a skill. |
| `agent-task-workflow.md` | Agent SOP | Keep as command — explicitly invoked by Desktop for handoff |
| `desktop-create-task.md` | Task delegation guide | Keep as command — Desktop reference, not auto-triggered |
| `desktop-pick-task.md` | Task selection | Keep as command — Desktop reference |
| `daily-review.md` | Daily review checklist | Convert to skill — should auto-trigger on "daily review", "signoff", "end of day" |
| `claudesday.md` | Weekly ritual | Convert to skill — should auto-trigger on "claudesday", "weekly review" |
| `fill-in-forms.md` | Form automation | Convert to skill — should auto-trigger when form filling discussed |
| `project-history.md` | Project context lookup | Keep as command — explicit `/project-history` invocation makes sense |

### Phase 1: Create Skills Directory Structure

```
.claude/skills/
├── session-notes/
│   └── SKILL.md
├── daily-review/
│   └── SKILL.md
├── claudesday/
│   └── SKILL.md
└── fill-in-forms/
│   └── SKILL.md
```

### Phase 2: Migrate Each Command

For each command being converted:

1. Create folder in `.claude/skills/{name}/`
2. Create `SKILL.md` with proper frontmatter:
   ```markdown
   ---
   name: {name}
   description: {What it does + when Claude should auto-invoke it}
   ---
   
   # {Name}
   
   [Rest of content from original command]
   ```
3. The `description` field is critical — this is what Claude uses for auto-matching. Include trigger phrases.

### Phase 3: Update References

Update any files that reference the old command paths:
- `.claude/CLAUDE.md` — navigation pointers
- `Obsidian Vault/Projects/ehoy/README.md` — if referenced
- Any task files that point to commands

### Phase 4: Test Auto-Discovery

After migration, test that Claude Desktop auto-triggers skills:
- Say "let me take session notes" → should load session-notes skill
- Say "daily review" → should load daily-review skill
- Say "it's claudesday" → should load claudesday skill

### Files to Keep as Commands

These stay in `.claude/commands/` because they need explicit invocation:
- `agent-task-workflow.md` — handed to agents explicitly
- `desktop-create-task.md` — Desktop reference
- `desktop-pick-task.md` — Desktop reference
- `project-history.md` — explicit lookup

### Read First

- `.claude/CLAUDE.md` — understand current navigation wiring
- Each command file being migrated
- Simon Willison's skills overview: https://simonwillison.net/2025/Oct/16/claude-skills/
- Daniel Miessler's skills vs commands: https://danielmiessler.com/blog/when-to-use-skills-vs-commands-vs-agents

---

## Verification

- [ ] `.claude/skills/` directory exists with subdirectories for each skill
- [ ] Each skill has proper `SKILL.md` with frontmatter (name + description)
- [ ] Commands kept in `.claude/commands/` are only the explicitly-invoked ones
- [ ] CLAUDE.md updated to reference new skill locations
- [ ] No broken references to old command paths

---

## Progress

### 2026-01-13 15:54
**Session:** 2be9f2d3-a9b3-402f-838a-9879c79c6f27
**Task:** #234 pickup

Read all context files and the 4 command files to migrate:
- session-notes.md (290 lines) - logging protocol
- daily-review.md (100 lines) - EOD checklist
- claudesday.md (27 lines) - placeholder for weekly ritual
- fill-in-forms.md (46 lines) - form automation

Creating skills directory structure now.

### 2026-01-13 16:05
**Completed migration:**
- Created `.claude/skills/` with 4 subdirectories
- Migrated session-notes, daily-review, claudesday, fill-in-forms to SKILL.md format
- Each has proper frontmatter with name + description for auto-triggering
- Updated CLAUDE.md: navigation table, detailed references, session logging pointer, and commands reference (now "Skills & Commands Reference")

**Commands kept in `.claude/commands/`:**
- agent-task-workflow.md (agent SOP)
- desktop-create-task.md (Desktop reference)
- desktop-pick-task.md (Desktop reference)
- project-history.md (explicit invocation)

**Verification:**
✅ `.claude/skills/` directory exists with subdirectories for each skill
✅ Each skill has proper `SKILL.md` with frontmatter (name + description)
✅ Commands kept in `.claude/commands/` are only the explicitly-invoked ones
✅ CLAUDE.md updated to reference new skill locations
✅ No broken references to old command paths (grep confirmed)

**Note:** Old command files still exist in `.claude/commands/`. They can be deleted after confirming skills work correctly in Desktop/API.

**Done — awaiting confirmation.**

### 2026-01-13 16:18
**Extended migration:** Per Minh's request, migrated remaining 4 commands for consistency:
- agent-task-workflow → `.claude/skills/agent-task-workflow/SKILL.md`
- desktop-create-task → `.claude/skills/desktop-create-task/SKILL.md`
- desktop-pick-task → `.claude/skills/desktop-pick-task/SKILL.md`
- project-history → `.claude/skills/project-history/SKILL.md`

Updated CLAUDE.md:
- Renamed "Skills & Commands Reference" → "Skills Reference"
- All 8 items now in unified skills table
- Updated Tasks row in Detailed References table

**Final state:**
- 8 skills in `.claude/skills/`
- 8 old command files still in `.claude/commands/` (can be deleted)
- All CLAUDE.md references updated

**Verification:**
✅ All 8 skill directories have SKILL.md with proper frontmatter
✅ CLAUDE.md references skills paths throughout
✅ No broken references

**Done.**
