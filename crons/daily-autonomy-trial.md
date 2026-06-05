# Autonomy Trial — Daily Task Finding (#582)

> **STATUS: DISABLED** — Experimental autonomous task-finding. Not executing tasks, only picking them.
>
> **Schedule:** `0 12 * * *` (noon daily) — America/Los_Angeles
> **Delivery:** #automations (C0ACD2BU01X, announce)

## Orient (read all of these)

1. Read `goals/` frontmatter (all goal files)
2. Read last 3 daily reviews from `log/daily/`
3. Read full `todo.csv` (spawn subagent if needed for context)
4. Use honcho tools freely for maximal understanding — no cap on calls. Use `honcho_context(full)`, `honcho_search_conclusions`, `honcho_search_messages`, `honcho_ask(thorough)` until you're confident you have a decent picture of Minh and the relevant decision factors.
5. Optionally use ehoy-data, web search, deep research if helpful (via subagent for large data sources — be careful with context).

## Pick

- Choose 2-3 non-pressing, useful tasks you'd work on today
- Flag any pressing items for Minh (deadlines, people waiting) but DON'T pick those — he's likely already on them
- Prefer: backlog clearing, doc improvements, research, maintenance, idea exploration
- For each pick: task ID, title, which goal it serves, why today
- List all uncertainties and assumptions explicitly

## Post to #automations (C0ACD2BU01X)

Subject: 'Autonomy trial — [date]'
Body: your 2-3 picks with reasoning + flags for Minh + uncertainties/assumptions

## Note

If Minh ignores your suggestions, don't read too much into it. Keep going tomorrow. This entire flow is experimental — we ball and iterate.
