# Task #285: Rename Clawdbot to Carnie-the-Carnifex

## Source

Chat: Claude Desktop session (task #284 follow-up)
Date: 2026-01-29

## Context

Clawdbot was recently forced by Anthropic to rename to Moltbot. The new name is cringe. Since we're already doing infrastructure changes (Slack setup), rename our instance to **Carnie-the-Carnifex** (or just "Carnie").

**Dependency:** Complete after task #284 (Slack setup) so we have working infra first, then rename.

## Scope

### ehoy side
- [ ] Update references in `.claude/reference/clawdbot.md` → `carnie.md`
- [ ] Update any CLAUDE.md or skill files that reference "clawdbot" or "Carnifex"
- [ ] Update cron jobs / heartbeat references if any

### Clawdbot/Carnie side
- [ ] Rename workspace folder if needed
- [ ] Update IDENTITY.md with new name/branding
- [ ] Update Telegram bot name if possible (@carnifex_ehoy_bot → ?)
- [ ] Slack app already named "carnie-the-carnifex" (done during #284)

### Breaking changes to watch
- Moltbot migration may have breaking changes from Clawdbot
- Check docs.molt.bot for migration guide
- Test all channels (Telegram, Slack) after rename

## Notes

- "Carnie" for short, "Carnie-the-Carnifex" for full name
- Uses Moltbot under the hood (the actual framework)
- This is cosmetic + future-proofing, not urgent

## Status

**Blocked by:** Task #284 (Slack setup)
**Priority:** Low — do after #284 is complete

---

## Progress

### 2026-01-29
- Task created, marked as blocked by #284
