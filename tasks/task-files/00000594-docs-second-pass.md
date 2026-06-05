# 00000594 — Documentation Second Pass (2 weeks)

## Context
First pass (2026-04-03) audited all 23 architecture docs, fixed stale data, applied Chesterton's Fence bug format, added Last Verified dates, fixed hostnames/versions/paths. Second pass in ~2 weeks to catch anything missed and convert remaining bug entries in Carnie files to full format.

## Done When
- [x] Re-run audit subagents on all 23 files — docs have been continuously maintained since Round 1 (15+ architecture/ commits since Apr 3)
- [x] Convert remaining Carnie troubleshooting entries to full bug doc format — all 12 entries now have full Chesterton's Fence format (Status/Mechanism/Obsolescence signal)
- [x] Verify all obsolescence signals — tested 2026-04-14: all 11 active entries remain active (no bugs newly fixed). One already marked resolved (#227 triple-failure).
- [x] Install MCPorter on Mac Mini and update migration-history.md + plugins.md — MCPorter at /opt/homebrew/bin/mcporter, already in plugins.md, migration-history.md updated
- [x] Check if claude-desktop.md MCP table is accurate (verify on MacBook) — VERIFIED 2026-04-14 via SSH to Behemoth. Old table was completely wrong (listed Slack+HUD which don't exist). Actual: 9 DXT extensions (Filesystem, Chrome Control, iMessage, Notes, Word, PowerPoint, OSA Script, Spotify, Beeper). Found stale Filesystem paths (/Users/minh1/ instead of /Users/minh/)
- [x] Look up the 8 undocumented Slack channel names and add them to slack.md — all 8 added (#external-jayden-teoh, #external-mia-roush, #ai-research, #health, #shopping, #investing, #finance, #admin-and-travel)
- [x] Review TOOLS.md/claude.md token budget — SOUL.md ~10.7K tokens, USER.md ~6.5K, claude.md ~7.6K = ~25K total. This is by design (dense context as dimensionality reduction per SOUL.md). Not a problem, but worth monitoring.
- [x] Consider creating a debugging-workflow skill — Spun off as separate idea task #631

## Completed (Round 1, 2026-04-03)
- [x] Audited all 23 architecture docs via 6 parallel subagents
- [x] Fixed stale versions, IPs, hostnames, paths across all files
- [x] Added `Last verified: 2026-04-03` to every file
- [x] Converted bug entries to Chesterton's Fence format in 18 files
- [x] Added debugging/bug documentation standard to claude.md
- [x] Fixed cross-references after architecture reorg
