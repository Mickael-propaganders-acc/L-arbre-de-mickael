# Task #570 — Batch Rename Legacy Task Files: Underscore → Hyphen

**Status:** todo
**Assigned:** agent (carnie)
**Created:** 2026-03-28
**Origin:** Slack thread #work-peter-bot 2026-03-28, Minh directive during task #569 creation

---

## Context

Task file naming convention was updated 2026-03-27 (per Minh) to use hyphens instead of underscores between task ID and slug. The new-task-triage SKILL.md was updated 2026-03-28 to reflect this (`{id}-{slug}.md`). However, ~11 legacy task files in `tasks/task-files/` still use the old underscore convention.

## Objective

Rename all legacy task files from `{id}_{slug}.md` → `{id}-{slug}.md` format.

### Done-when

All files in `tasks/task-files/` and `tasks/done/task-files-done/` use hyphen-separated naming. Zero underscores between ID and slug in any task filename.

## Files to Rename

```
00000186_flatten-ehoy-structure.md      → 00000186-flatten-ehoy-structure.md
00000295-mac-mini-tv-setup.md           → already correct
00000295_mac-migration-campaigns.md     → 00000295-mac-migration-campaigns.md
00000340_windows-to-mac-migration.md    → 00000340-windows-to-mac-migration.md
00000413_mac-setup-hack-session.md      → 00000413-mac-setup-hack-session.md
00000416-openclaw-mac-mini-migration.md → already correct
00000448_beeper-setup-openclaw-node-fix.md → 00000448-beeper-setup-openclaw-node-fix.md
00000515_apart-ai-control-hackathon-judging.md → 00000515-apart-ai-control-hackathon-judging.md
00000522_leverage-notes-backfill.md     → 00000522-leverage-notes-backfill.md
00000529_hud-seo-resources-page.md      → 00000529-hud-seo-resources-page.md
00000554_full-initial-memory-system.md  → 00000554-full-initial-memory-system.md
00000555_twitter-bookmark-folder-extraction.md → 00000555-twitter-bookmark-folder-extraction.md
```

Also check `tasks/done/task-files-done/` for any legacy files.

## Execution

Simple batch rename — one `for` loop. Also grep todo.csv for any task-file path references that use the old naming and update those.

## Progress

*(Agent fills this in during execution)*
