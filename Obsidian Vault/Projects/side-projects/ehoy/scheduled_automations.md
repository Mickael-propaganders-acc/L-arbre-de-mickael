# Scheduled Automations

Registry of recurring sync scripts and scheduled tasks.

## Current Schedule

| Task | Trigger | Script/Action | Status | Notes |
|------|---------|---------------|--------|-------|
| Claudesday | Manual (Sundays) | Review notes, set weekly priorities | Active | `.claude/commands/claudesday.md` |
| Daily signoff | Manual (~midnight or first new entry) | Daily Note consolidation + diary check | Active | `.claude/commands/daily-signoff.md` |
| Telegram sync | Daily (not scheduled yet) | `telegram/telegram_export.py --sync` | Pending #115 | Wait for backup protocol |
| Gmail cleanup | TBD | `gmail/gmail_cleanup.py` | Not started | Token needs Gmail scopes |

## Future Automation Candidates

| Task | Frequency | Complexity | Notes |
|------|-----------|------------|-------|
| Auto daily recap | Daily midnight | Medium | Summarize day's work, prep next day |
| Telegram real-time | Always-on | High | Telethon event listener, needs service |
| Drive classification | Weekly | Medium | Batch process new unclassified docs |

## Setup Notes

**Windows Task Scheduler (when ready):**
```powershell
# Example: daily Telegram sync at 3am
schtasks /create /tn "TelegramSync" /tr "python C:\Users\minh1\local\ehoy-data\telegram\telegram_export.py --sync" /sc daily /st 03:00

# List scheduled tasks
schtasks /query /tn "TelegramSync"

# Delete task
schtasks /delete /tn "TelegramSync" /f
```

**For now:** All syncs are manual until backup protocol is solid.

---

*See #115 for Telegram backup + daily sync (Feb 8)*
*See #116 for automation evaluation (Feb 22)*
