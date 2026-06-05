# Prompt: Retroactive Chat Recovery

**Goal:** Scan Daily Notes, identify sessions missing chat URLs, use conversation_search and recent_chats to recover them.

**Projects to search:** ehoy, liveweb, claude-preferences

---

## Method

### Step 1: Load Daily Notes

Read each from 2025-12-28 to 2026-01-05.

### Step 2: Identify Gaps

For each entry check:
- Has chat URL?
- Has project attribution?
- Has signature with timestamp?

Flag entries missing URLs.

### Step 3: Search for Missing Chats

Use conversation_search with keywords from entry (file names, project names, technical terms).

Use recent_chats with date filters (after/before for that day).

### Step 4: Update Entries

Add URL when found. Add disclaimer: `<!-- Retroactive URLs added YYYY-MM-DD -->`

Mark when not found: `[Chat: URL not recoverable]`

---

## Cross-Project Limitation

conversation_search only searches current project. Note which entries likely belong to liveweb/HUD.

---

## Output: Report to Minh

- Entries updated with URLs
- Entries still missing and why
- Cross-project candidates
- Recommended actions

---

*Generated 2026-01-05 from chat ef79a517-216a-4279-b4f2-98a46dfbabbf*
