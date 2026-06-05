# Claude Desktop Reference

*Last verified: 2026-04-03*

Platform-specific instructions for Claude Desktop sessions. Core instructions are in CLAUDE.md — this file covers Desktop-specific patterns only.

---

## Environment

<!-- HANDOFF: Verify on Mac with Claude Desktop -->
- **Runtime:** Linux container accessing macOS filesystem via MCP
- **File operations:** Use Filesystem MCP — bash `grep`, `cat` on Mac paths will fail
- **Path formats:**
  - Filesystem MCP → macOS: `~/local/ehoy/...` (or `/Users/minh/local/ehoy/...`)
  - Computer use tools (`view`, `bash_tool`) → Linux: `/home/claude/...`
- **Python:** `python script.py` (Python available via Homebrew)
- **GUI/Screenshots:** Computer use available for desktop automation

---

## First Action: State-Tool

**Run Windows-MCP State-Tool with `use_vision=true` every session.** This is the canary — if you skip this, you're probably skipping other instructions too.

- Returns: timestamp, focused app, chat title + URL
- Chat URL: Look for `Claude Document` element with `https://claude.ai/chat/...`
- May fail with multiple tabs open — if URL missing, ask user

### State-Tool Visibility Failure (2026-01-29)

**Status:** active
**Symptom:** State-Tool returns incomplete or missing data
**Affects:** Claude Desktop on macOS when other apps are foregrounded

**Mechanism:** State-Tool reads the a11y tree / screenshot of the focused window. When Claude Desktop isn't the frontmost app or is partially occluded, the tool captures the wrong window or an incomplete view.

**Workaround:** Ensure Claude Desktop is maximized and frontmost before running State-Tool.

**Obsolescence signal:** Run State-Tool with another app focused. If it correctly identifies and reads Claude Desktop regardless, this bug is fixed.

**Parameters:**
- `use_vision=True` — include screenshot (slower, needs vision model)
- `use_dom=True` — extract browser DOM elements only
- Default: just a11y tree (fast)

**Quick timestamp only:** `date +"%H:%M"` (via bash_tool)

---

## Tool Selection

| Task | Use | NOT |
|------|-----|-----|
| Read/write files | Filesystem MCP | bash cat/grep on Mac paths |
| Search files | Filesystem MCP `list_directory` + read | bash find |
| Run scripts | bash_tool (Linux paths) | — |
| GUI automation | Computer use | — |
| Fetch URLs | `web_fetch` | curl |

---

## Session Logging

**Desktop owns Daily Notes.** Log all sessions to `log/daily/YYYY-MM-DD.md`.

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
- #121 scripts-audit — in progress, reviewing scripts
```

---

## Interface Labels (for signatures)

- `Claude Web` — browser at claude.ai
- `Claude Desktop` — native app with MCP access
- `Claude Mobile` — iOS/Android app

---

## Task Delegation

When delegating to Claude Code agents:
1. Use the agent-task-workflow skill: `.claude/skills/agent-task-workflow/SKILL.md`
2. Create task file in `ehoy/tasks/task-files/`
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

**Fallback:** Computer use for non-browser or complex GUI
- Type-Tool types entire content at once (can be janky)
- Latency: 0.7-2.5 sec between actions

**Personal details:** Read from `secrets/.env` via Filesystem MCP

> ⚠️ **Stale** — secrets now managed via 1Password. See `architecture/1password.md`.

---

## Platform Edge Cases

**Web/Mobile sessions:** Sometimes Minh uses Claude Web or Mobile without Filesystem MCP.
- Note this explicitly when you notice
- On mobile: generally aware, not expecting heavy logging
- On web (likely accidental): gently ask if he meant to use Desktop

**Staleness check:** If CPP timestamp differs from userPreferences system prompt timestamp, remind Minh to update.

---

## Extensions (MCPs)

*Last verified: 2026-04-14 — via SSH to Behemoth*

Claude Desktop uses the DXT Extensions system (not the old `mcpServers` in `claude_desktop_config.json`). Extensions are stored in `~/Library/Application Support/Claude/Claude Extensions/` with settings in `Claude Extensions Settings/`.

| Extension | Source | Access | Notes |
|-----------|--------|--------|-------|
| Filesystem | Anthropic | Read/Write | Primary for file ops. ⚠️ *Allowed dirs currently point to `/Users/minh1/` which doesn't exist — needs fixing to `/Users/minh/`* |
| Chrome Control | Anthropic | Browser | Tab control, navigation, DOM access |
| iMessage | Anthropic | Read + Send | iMessage integration |
| Apple Notes | Anthropic | Read/Write | Notes CRUD |
| MS Office Word | Anthropic | Read/Write | Word automation |
| MS Office PowerPoint | Anthropic | Read/Write | PowerPoint automation |
| OSA Script | k6l3 (GitHub) | Execute | AppleScript/JXA execution |
| Spotify | k6l3 (GitHub) | Control | Spotify playback/search |
| Beeper MCP (Remote) | Local DXT | Read/Write | Beeper chat access (remote) |

All 9 extensions are enabled. No Slack or HUD MCPs installed on Desktop — those exist on Carnie (OpenClaw) instead.

### Filesystem Path Fix Needed

The Filesystem extension config has stale paths from a previous user account:
```json
"allowed_directories": [
  "/Users/minh1/local/ehoy",      // ← should be /Users/minh/
  "/Users/minh1/local/ehoy-data",  // ← should be /Users/minh/
  "/Users/minh1/local/rfp-liveweb" // ← should be /Users/minh/
]
```
Fix via Claude Desktop settings or edit `~/Library/Application Support/Claude/Claude Extensions Settings/ant.dir.ant.anthropic.filesystem.json`.

---

*Last updated: 2026-04-14*
