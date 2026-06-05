---
name: query-external-data
description: Queries external data sources via CLI tools. Use when user asks to search emails, check calendar, find Drive files, look up contacts, check portfolio, or any query about their personal/external data that requires API access.
---

# Query External Data

*Audience: Both (Desktop + Claude Code)*

Translates natural language queries into CLI commands for external data sources.

| Data Source | Tool | Reference |
|-------------|------|-----------|
| Gmail, Drive, Calendar, Contacts | gogcli | [gogcli.md](gogcli.md) |
| IBKR Portfolio | Python scripts | [ibkr.md](ibkr.md) |
| DBS Bank (Singapore) | Manual CSV/PDF export | [dbs.md](dbs.md) |
| Chase Bank (US) | Plaid API | [chase-plaid.md](chase-plaid.md) *(blocked — no free tier)* |

---

## Workflow

1. **Parse intent** — What source? What filter?
2. **Check tool** — Run `--version` or `--help` if first use this session
3. **Construct + execute** — Use `--json` output where available
4. **If version changed** — Mention briefly after responding

---

## gogcli Quick Reference

**Gmail:**
```powershell
gog gmail search "from:jay newer_than:7d" --max 10 --json
gog gmail search "subject:LiveWeb has:attachment" --json
```

**Drive:**
```powershell
gog drive ls --max 10 --json
gog drive search "quarterly report" --json
```

**Calendar:**
```powershell
gog calendar events --days 7 --json
```

**Contacts:**
```powershell
gog contacts search "Asuka" --json
```

**Multi-account** (for work email):
```powershell
gog gmail search "newer_than:1d" --account minh@hud.so --json
```

**Token expired?** → `gog auth login`

For full command reference, see [gogcli.md](gogcli.md).

---

## Adding New Data Sources

1. Create `[tool-name].md` in this skill folder
2. Document: install command, auth flow, common commands, error handling
3. Add to table above
4. Add task to todo.csv with `external_source` citing the tool repo
