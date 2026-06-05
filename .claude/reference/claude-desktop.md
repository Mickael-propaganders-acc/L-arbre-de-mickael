# Claude Desktop Reference

Platform-specific instructions for Claude Desktop sessions. Core instructions are in CLAUDE.md — this file covers Desktop-specific patterns only.

---

## Environment

- **Runtime:** Linux container accessing Windows filesystem via MCP
- **File operations:** Use Filesystem MCP — bash `grep`, `cat` on Windows paths will fail
- **Path formats:**
  - Filesystem MCP → Windows: `C:\Users\minh1\local\ehoy\...`
  - Computer use tools (`view`, `bash_tool`) → Linux: `/home/claude/...`
- **Python:** Requires full path: `& "C:\Users\minh1\AppData\Local\Programs\Python\Python313\python.exe" script.py`
- **GUI/Screenshots:** Windows-MCP available for computer use

---

## First Action: State-Tool

**Run Windows-MCP State-Tool with `use_vision=true` every session.** This is the canary — if you skip this, you're probably skipping other instructions too.

- Returns: timestamp, focused app, chat title + URL
- Chat URL: Look for `Claude Document` element with `https://claude.ai/chat/...`
- May fail with multiple tabs open — if URL missing, ask user

**Known quirk:** State-Tool may fail if other apps are open or Claude isn't maximized.

**Parameters:**
- `use_vision=True` — include screenshot (slower, needs vision model)
- `use_dom=True` — extract browser DOM elements only
- Default: just a11y tree (fast)

**Quick timestamp only:** `Get-Date -Format "HH:mm"` (PowerShell via bash_tool)

---

## Tool Selection

| Task | Use | NOT |
|------|-----|-----|
| Read/write files | Filesystem MCP | bash cat/grep on Windows paths |
| Search files | Filesystem MCP `list_directory` + read | bash find |
| Run scripts | bash_tool (Linux paths) | — |
| GUI automation | Windows-MCP | — |
| Fetch URLs | `web_fetch` | curl |

---

## Session Logging

**Desktop owns Daily Notes.** Log all sessions to `Obsidian Vault/Daily Notes/YYYY-MM-DD.md`.

**Entry format:**
```
## HH:MM — [Title] [N]
**Problem:** ...
**Solution:** ...
**Changes:** ...
```

**Task completion:** Add `**TASK FINISHED #[ID]:** [title]` to Daily Note.

**Signature:** `*Claude Opus 4.5 via Claude Desktop — YYYY-MM-DD HH:MM*`

**Agent work consolidation:** At daily review, summarize agent progress:
```markdown
## Agent Work
- #125 crm-draft — done, base schema implemented
- #121 toolkit-audit — in progress, reviewing scripts
```

---

## Interface Labels (for signatures)

- `Claude Web` — browser at claude.ai
- `Claude Desktop` — native app with MCP access
- `Claude Mobile` — iOS/Android app

---

## Task Delegation

When delegating to Claude Code agents:
1. Use DELEGATION.md: `.claude/skills/agent-task-workflow/DELEGATION.md`
2. Create task file in `.claude/scratchpad/tasks/`
3. Add to todo.csv with status `ready`
4. Post to Slack `#main` (C08HLS8N831) or trigger agent directly

---

## Daily Review (Desktop-only items)

These daily review items require Desktop:

1. **Compaction journal dump:**
   - Dump `/mnt/transcripts/journal.txt` to `data/compaction_transcripts/journal_YYYY-MM-DD.txt`
   - ~3KB index with bracketed summaries of each compacted chat

2. **Chat data access:**
   - Use `recent_chats` MCP for chat history
   - Claude Code cannot access this — Desktop only

3. **Process staged CC reviews:**
   - Check `ehoy-data/claude/claude-code-daily-reviews/`
   - Integrate into Daily Note as needed

---

## Form Automation

**Preferred:** Claude for Chrome (beta) for web forms
- Check: Settings → Extensions in Claude Desktop

**Fallback:** Windows-MCP for non-browser or complex GUI
- Type-Tool types entire content at once (can be janky)
- Latency: 0.7-2.5 sec between actions

**Personal details:** Read from `secrets/.env` via Filesystem MCP

---

## Platform Edge Cases

**Web/Mobile sessions:** Sometimes Minh uses Claude Web or Mobile without Filesystem MCP.
- Note this explicitly when you notice
- On mobile: generally aware, not expecting heavy logging
- On web (likely accidental): gently ask if he meant to use Desktop

**Staleness check:** If CPP timestamp differs from userPreferences system prompt timestamp, remind Minh to update.

---

## MCPs Available

| MCP | Access | Notes |
|-----|--------|-------|
| Filesystem | Read/Write | Primary for file ops |
| Windows | GUI/Screenshots | Computer use |
| Slack | Read + Write | HUD workspace |
| HUD | Read | Eval platform |

---

*Last updated: 2026-01-29*
