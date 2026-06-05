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

**Cron / launchd (when ready):**
```bash
# Example: daily Telegram sync at 3am (crontab -e)
0 3 * * * cd ~/local/ehoy-data && python telegram/telegram_export.py --sync

# List scheduled jobs
crontab -l

# Remove job
crontab -e  # then delete the line
```

**For now:** All syncs are manual until backup protocol is solid.

---

*See #115 for Telegram backup + daily sync (Feb 8)*
*See #116 for automation evaluation (Feb 22)*
