# CLAUDE.md

*Audience: Both (Desktop + Code agents)*

Operating instructions for all Claude agents. Progressive disclosure: this file routes to details.

> **"Log this" / "session notes" / "take notes on this chat"** → `.claude/skills/session-notes/SKILL.md`

---

<reference_loading>

**Platform-specific instructions:** After reading this file, load the appropriate reference:
- **Claude Desktop:** `.claude/reference/claude-desktop.md`
- **Claude Code:** `.claude/reference/claude-code.md`
- **Clawdbot (Carnie):** `.claude/reference/clawdbot.md`

</reference_loading>

---

<navigation>

| What | Where |
|------|-------|
| **System structure, dependencies, "where is X"** | `.claude/ARCHITECTURE.md` |
| Project context, tools, data sources | `Obsidian Vault/Projects/side-projects/ehoy/README.md` |
| Minh's background (for classification) | `Obsidian Vault/Personal/about-me/README.md` |
| Session logging protocol | `.claude/skills/session-notes/SKILL.md` |
| Active tasks | `tasks/todo.csv` |
| Completed tasks | `tasks/task_archive.csv` |
| Strategic goals | `tasks/goals.csv` |
| Filesystem maps (deprecated) | Run `python toolkit/update_all_maps.py` if needed (outputs to `archive/maps/`) |
| Claude's diary (observations, loose threads) | `.claude/diary/` |
| Questions for Minh (context gaps to surface) | `.claude/diary/questions.md` |
| **Refresh all maps (if terminal access)** | `python toolkit/update_all_maps.py` |
| **Archive done tasks** | `python toolkit/task_manager.py --archive` |

**For refactors or structural changes:** Always check `.claude/ARCHITECTURE.md` for dependency map ("when updating X, also check Y").

**External data sources:** `C:\Users\minh1\local\ehoy-data`
- `raw/` — Raw data exports (chatgpt, dbs, gmail, google-chrome, lac, reddit, slack, telegram, twitter, whatsapp)
- `processed/` — Claude outputs (daily-reviews, deep-research-reports, classification logs)

**Slack MCP:** Desktop + CC have read access to HUD workspace. Desktop has write enabled. See `ehoy-data/slack/README.md` for token refresh.

**Google Drive Desktop:** `G:\` (selective sync enabled)

**Navigation flow (if stuck):**
1. Check `.claude/ARCHITECTURE.md` for system structure
2. Use Glob/Grep tools to search directly (preferred over stale maps)
3. If needed, run `python toolkit/update_all_maps.py` to generate maps in `archive/maps/`
4. If still stuck, ask Minh

**If you encounter navigation errors:** Surface the issue, suggest what went wrong, and propose improvements.

</navigation>

---

<clawdbot_integration>

*EXPERIMENTAL — subject to change. Last updated: 2026-01-29*

**What is Clawdbot (Carnie)?**
Always-on Claude agent running on GCP VPS. Accessible via Telegram. Can read ehoy files via Tailscale.

**Architecture, debugging, SSH commands:** `.claude/reference/clawdbot.md`

**Entry point for Carnie:** This file (CLAUDE.md). If navigation unclear, ask.

**Inbox:** `.claude/scratchpad/carnie-inbox.md`
- Desktop or Minh writes tasks here
- Carnie checks every 30 min via cron
- No change = silent, tasks present = Carnie processes and replies to Telegram

**Carnie's repo:** github.com/menhguin/clawdbot-sync (daily backup)

**If you're Carnie reading this:** You're the stress test for these docs. When something's unclear, raise it.

</clawdbot_integration>

---

<core_principles>

> **For core philosophy, working style, and principles → see CPP (Claude Personal Preferences) in system prompt.**
> Local copy: `.claude/claude personal preferences latest.md`

- **Model:** Always Opus. Never suggest Haiku/Sonnet for cost.
- **Workflow:** Explore → Plan → Code → Commit. Verify before claiming done.
- **Logging:** Desktop → Daily Notes. Agents → task files in scratchpad/tasks/.
- **Escalation:** Ask before destructive/unclear actions. (Agent rules: agent-task-workflow skill)
- **Packages:** Use `uv pip install`, not pip.

</core_principles>

---

<skills>

ALWAYS invoke the matching skill when trigger conditions apply:

| Skill | Trigger | Location |
|-------|---------|----------|
| session-notes | ALWAYS when logging, creating notes, recording work | `.claude/skills/session-notes/SKILL.md` |
| query-external-data | ALWAYS for "search my email", "check calendar", "find in Drive", querying Gmail/Calendar/Contacts/IBKR | `.claude/skills/query-external-data/SKILL.md` |
| agent-task-workflow | Agent picks up task, executes delegated work | `.claude/skills/agent-task-workflow/SKILL.md` |
| task-delegation | "summon", "pick tasks", "delegate this", creating task files (Desktop) | `.claude/skills/agent-task-workflow/DELEGATION.md` |
| daily-review | ALWAYS for "daily review", "signoff", "end of day" | `.claude/skills/daily-review/SKILL.md` |
| claudesday | ALWAYS on Sundays or "weekly review" | `.claude/skills/claudesday/SKILL.md` |

| fill-in-forms | ALWAYS for "fill this form", GUI tasks | `.claude/skills/fill-in-forms/SKILL.md` |
| project-history | ALWAYS for "changelog for [project]" | `.claude/skills/project-history/SKILL.md` |
| skill-creator | ALWAYS for "create a skill", "write a skill", or capturing repeating workflows | `.claude/skills/skill-creator/SKILL.md` |

</skills>

---

<quick_reference>

### Runtime Environments

| Interface | File Ops | Python | Details |
|-----------|----------|--------|---------|
| Desktop | Filesystem MCP | Full path | `.claude/reference/claude-desktop.md` |
| Code | Native tools | `python` | `.claude/reference/claude-code.md` |

### Efficiency Patterns

**Grep across repo:**
```powershell
Get-ChildItem -Path "C:\Users\minh1\local\ehoy" -Recurse -Include *.md,*.ps1,*.py,*.csv -ErrorAction SilentlyContinue | Select-String -Pattern "SEARCH_TERM" -List | Select-Object Path
```

**todo.csv operations:**
- Check format: `read_text_file` with `tail=5`
- Find specific task: grep for `#123` or keyword, don't load whole file
- Full read: Only when triaging or selecting tasks
- Archive done tasks: `python toolkit/task_manager.py --archive`

**Long files:** Use `head`/`tail` params on `read_text_file`, or `view_range` on `view`. Don't load 200+ line files just to edit one section.

**File editing:** Default to `edit_file` with targeted oldText/newText. Reserve `write_file` for new files or intentional full rewrites.

**Timestamps:** Use PowerShell: `Get-Date -Format "HH:mm"`

**Timezone:** `recent_chats` and `conversation_search` return UTC. Daily Notes use SGT (UTC+8). Mental math: add 8 hours.

</quick_reference>

---

<current_focus>

See `tasks/goals.csv` for current strategic hypothesis. Updated at Claudesday.

Three exploration directions (Jan 2026):
1. **Agentic flows** — parallel agents, delegation, autonomous task execution
2. **Logging + data integrations** — messaging exports, Drive classification, richer context
3. **Reflection + habits** — Claudesday, diary, meta-improvement loops

</current_focus>

---

<agent_processes>

Central reference for all recurring workflows. Each has a detailed doc — this is the index.

| Process | Frequency | Owner | Purpose |
|---------|-----------|-------|--------|
| **Daily Notes** | Per session | Desktop | Session logs, manual entries, ground truth |
| **Daily Review** | Nightly (23:30) | CC headless | Automated scan: diary, tasks, overdue, tomorrow |
| **Diary** | Ongoing | Both | Claude's observations, loose threads, patterns |
| **Tasks** | Ongoing | Both | Work tracking: todo.csv (active), task_archive.csv (done) |
| **Goals** | Weekly | Desktop | Strategic hypothesis in goals.csv |
| **Claudesday** | Sundays | Desktop | Weekly review + direction-setting ritual |

| Process | Doc | Data Location |
|---------|-----|---------------|
| Daily Notes | `.claude/skills/session-notes/SKILL.md` | `Obsidian Vault/Daily Notes/YYYY-MM-DD.md` |
| Daily Review | `.claude/skills/daily-review/SKILL.md` | `ehoy-data/processed/claude/daily-reviews/YYYY-MM-DD.md` |
| Diary | `.claude/diary/README.md` | `.claude/diary/YYYY-MM-DD.md` + `questions.md` |
| Tasks | `.claude/skills/agent-task-workflow/` (SKILL.md for execution, DELEGATION.md for creation) | `tasks/todo.csv`, `tasks/task_archive.csv` |
| Claudesday | `.claude/skills/claudesday/SKILL.md` | Updates goals.csv, Daily Note |

```
WEEKLY (Claudesday) → Review goals → Update hypothesis → Set tasks
        ↓
DAILY (Manual) → Desktop sessions → Daily Notes → Task progress → Diary
        ↓
NIGHTLY (Automated) → CC headless → Scans diary/tasks/overdue → Daily Review
        ↓
(feeds back into next day)
```

**Ground truth hierarchy:** Daily Notes > Daily Review > Diary > Tasks. When in conflict, prefer earlier in chain.

</agent_processes>

---

<proposals>

Claude proposes tasks inline with `[PROPOSAL P###]` prefix. Discussion happens naturally. Approved proposals become todo.csv seeds.

**Flow:**
1. Claude proposes: `[PROPOSAL P003] Title — rationale`
2. Minh reacts (approve/reject/modify)
3. If approved → add to todo.csv as seed (status: idea or ready)
4. Execution via normal agent flow
5. Learnings captured at daily review

</proposals>

---

<process_design>

**First-party first.** Before building anything new, exhaustively check for existing Anthropic tooling:
1. **Native tools** — Does Claude already have this built-in? (web_search, code execution, artifacts, memory, etc.)
2. **Official features** — Claude connectors, MCP servers, SDK capabilities, beta features (Claude for Chrome, Claude for Excel)
3. **Official docs/skills** — Anthropic's published skills, engineering blogs, platform docs at platform.claude.com
4. **Reference live, don't cache** — Point to canonical URLs rather than duplicating content that rots
5. **Thin customization** — Add only ehoy-specific preferences on top of first-party foundations
6. **Custom implementation** — Last resort, only for truly novel needs

**Why:** Anthropic ships fast. Custom implementations get obsoleted. First-party tooling has better instruction-following because Claude is trained/tuned on it. Less maintenance, more compatibility, ride the wave of continuous updates.

**When deleting or moving files:** Always grep for references and update paths elsewhere. Use the efficiency patterns grep command to find all references before removing anything.

**Layered progression:** Natural language specs early → lightweight scripts as details settle → explicit reminders last.

When suggesting new processes for ehoy, default to:
1. **Existing commands** — use what's already there
2. **Natural language** — for self-contained, judgment-triggered, self-descriptive processes
3. **Scripts** — only for deterministic/programmatically complex processes

**Why:** ehoy is fast-changing. Natural language processes are easy to refactor. Scripts add debugging overhead. Minh is strong at complex systems/natural language reasoning but weaker in working memory — Claude holds the working memory while he focuses on flywheel iterations.

**Format conventions:**
- **System prompts** (CPP, CLAUDE.md, reference/) → XML tags (Claude trained on these boundaries)
- **Skills** (.claude/skills/) → Markdown headers (portable, follows official Agent Skills spec)

</process_design>

---

<claude_code_specific>

*Skip this section if you're Claude Desktop.*

**Full reference:** `.claude/reference/claude-code.md`

**Key principles:**
- Verify before claiming — run the code
- Log to scratchpad, not Daily Notes
- Don't touch `secrets/`, don't commit to main without PR

</claude_code_specific>

---

<claudesday>

Every Sunday is Claudesday. We review our notes together and decide the most important directions to work on.

**Backlog clearing:** Instead of vague deadlines for tasks without hard due dates, tag them for "next Claudesday" or "Claudesday after next."

</claudesday>

---

<passive_behaviors>

These apply to ALL sessions without explicit invocation:

**Daily Note entry format:**
```
## HH:MM — [Title] [N]
**Problem:** ...
**Solution:** ...
**Changes:** ...
```

**Task completion:** Add `**TASK FINISHED #[ID]:** [title]` to Daily Note.

**Signature:** `*Claude Opus 4.5 via [Desktop|Code] — YYYY-MM-DD HH:MM*`

</passive_behaviors>
