# Compaction and Transcripts

Reference for handling conversation compaction and transcript files. Look up when compaction happens or when recovering context from past sessions.

---

## Transcript Location

When a conversation compacts, the full transcript is saved to `/mnt/transcripts/` on Claude's container. The transcript contains complete JSON with all messages, thinking blocks, and tool I/O.

---

## What to Log in Daily Note

```markdown
## HH:MM — Session title [N]

**Problem:** ...
**Solution:** ...
**Changes:** ...

**Compacted:** `/mnt/transcripts/2026-01-10-...txt`
- Pre-compaction covered: [1-2 sentence summary of what was in earlier context]

*Claude Opus 4.5 via Claude Desktop — 2026-01-10 11:45*
```

**Why:** Future agents can recover full detail from transcript if needed. The summary tells them whether it's worth looking.

---

## Resources

- **Journal:** `/mnt/transcripts/journal.txt` — catalog of all transcripts with descriptions
- **View transcript:** `view /mnt/transcripts/{filename}` or `bash: head -200 /mnt/transcripts/{filename}`

---

## Linking Chat URLs ↔ Transcripts

Transcripts don't contain the conversation's chat ID (the UUID in claude.ai/chat/{uuid}). Link them by logging both together:

1. At session start → log chat URL
2. When compaction happens → log transcript path in same Daily Note entry
3. The co-location creates the link

---

## Retroactive Linking (If Needed)

When you need to link an old transcript to its chat:

- **Match by timestamp:** transcript filename `2026-01-10-02-54-27-...` → first message timestamp in JSON → find Daily Note entry near that time
- **Match by content:** grep for distinctive phrases from first message
- **Match by description:** journal.txt has brief descriptions that may correspond to Daily Note entry titles

---

## Retroactive Changes to Past Notes

When applying retroactive edits to past notes:

1. Add disclaimer at bottom: `<!-- Retroactive edits applied YYYY-MM-DD: [brief description] -->`
2. Current session's Daily Note documents what retroactive changes were made and why
