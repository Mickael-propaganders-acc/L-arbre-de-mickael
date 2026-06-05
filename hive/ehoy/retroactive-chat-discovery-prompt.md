# Prompt: Retroactive Chat Discovery

**Goal:** Go through Daily Notes and identify chats that are mentioned or implied but not properly logged. Help Minh account for missing context from ehoy, liveweb, and CPP-related work.

---

## Method

### Step 1: Scan Daily Notes for Gaps

Read through recent Daily Notes (start with 2026-01-05 backwards):

Look for:
- Entries without [Chat: ...] links
- References to work that happened but wasn't logged
- Project work mentioned without corresponding entries
- Gaps in timeline (hours between entries with no explanation)

### Step 2: Search for Missing Chats

Use conversation_search and recent_chats to find chats that should be logged:

```
conversation_search query="liveweb tasks singapore"
conversation_search query="CPP refactor preferences"
recent_chats n=20 after="2026-01-03T00:00:00Z"
```

**Important:** These tools only search within the current project.

### Step 3: Present Findings

For each gap found, present:

```
## Gap: [Date] [Time range]

**Referenced in notes:** "[quote]"

**Possible matches:**
1. "Chat title" — URL
   Summary: [brief]

**Question:** Which should be logged?
```

### Step 4: Log Confirmed Chats

Add to Daily Note with retroactive disclaimer:

```markdown
## HH:MM — [Title]

**Problem:** [from chat or ask Minh]
**Solution:** [what was done]
**Changes:** [files modified]

[Chat: URL] — "Title" from Project "project"

<!-- Added retroactively YYYY-MM-DD -->

*Claude Opus 4.5 via [Interface] — YYYY-MM-DD HH:MM*
```

---

## Projects to Focus On

1. **ehoy** — Core project
2. **liveweb** — HUD work, SG gov tasks
3. **claude-preferences / CPP** — Preference iterations

---

## What "Missing" Looks Like

- "Continued from earlier" with no earlier entry
- Time jumps (14:00 to 21:00 with nothing between)
- Dense day with only 1-2 entries
- Project work in tasks but not in notes

**Not gaps:**
- Claude Code sessions (mark as "No URL")
- Mobile sessions (expected sparse)

---

## Output

1. **Summary table** of all gaps found
2. **Per-gap details** with possible matches
3. **Questions** for anything unclear

---

*Generated from: https://claude.ai/chat/ef79a517-216a-4279-b4f2-98a46dfbabbf*
*2026-01-05 23:45*
