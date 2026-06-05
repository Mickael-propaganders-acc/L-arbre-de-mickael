# Task #436: Improve no-context agent pathing + simplify/remove maps

**Status:** done
**Type:** human+agent
**Project:** ehoy
**Due:** 2026-03-01 (Claudesday)
**Related:** #266 (architecture refactor, done), #449 (Obsidian vault distinction, blocked on this)

## Slack Thread

- **Channel:** C08HLS8N831 (#main or equivalent)
- **Thread TS:** 1772340061.484249
- **URL:** https://menhguin.slack.com/archives/C08HLS8N831/p1772340061484249

---

## Context

Maps require constant updating — stale maps cause misdirection. Agents tend to default to filesystem navigation anyway. Goal: make pathing work without maps, scale across multiple agents (Desktop, CC, Carnie, future OpenClaw nodes), require minimal maintenance.

Worked on today (Claudesday Mar 1) in [this Slack thread](https://menhguin.slack.com/archives/C08HLS8N831/p1772340061484249).

---

## Design (agreed in thread)

**Core insight:** filesystem design IS the navigation system. Agents `find`/`grep`. Maps that need manual updating are dead on arrival.

**Agent architecture:**
- Each agent has one thin entry point (claude.md for Desktop/CC, AGENTS.md for OpenClaw)
- Entry point: "who am I, what do I have access to, where's the task list" — not a comprehensive map
- Shared content lives in ehoy, agent-specific stays with the agent
- Symlinks from Carnie workspace → ehoy for shared resources (single source of truth)

**Document layering (agreed):**
- `SOUL.md` — philosophical layer (rarely updated), covers personality/working principles
- `USER.md` — who Minh is (rarely updated)
- `claude.md` / `TOOLS.md` — operational entrypoint for each platform (frequently updated)
- `reference/` — per-platform debugging info, machine setup, recreate-from-zero knowledge

---

## Progress Log

### Done (in thread, Mar 1)

**Skills cleanup (#447 partial):**
- Archived `skill-creator` (ehoy) and `skill-creator-ehoy` — using OpenClaw bundled one from now on
- Archived `agent-liveweb-task-workflow` (dead project)
- Archived `project-history` (ad-hoc instruction, not worth a skill)
- ehoy now has 5 core skills: agent-task-workflow, beep-boop-call-your-human, claudesday, query-external-data, todo-task-manager
- Created #303 (migrate query-external-data to Carnie/OpenClaw, due Mar 8)

**CPP split (Phase 1):**
- Created `ehoy/.claude/SOUL.md` — everything except "who he is" (Gekokujo/Kaizen/Makoto with SOPs woven in, To Future Claude, Where Are You section, closing poem)
- Created `ehoy/.claude/USER.md` — "Who He Is" section
- Symlinked `SOUL.md` and `USER.md` from carnie-the-carnifex workspace → ehoy
- Confirmed symlinks work + Carnie sees the files correctly
- Created #458 (Minh second pass trim SOUL.md/USER.md, due Mar 7)
- Created #457 (dedupe AGENTS.md, no due date)
- Removed cron duplication from AGENTS.md (was duplicated in TOOLS.md)
- Pushed both repos

**claude.md cleanup (Phase 2 partial):**
- Slimmed from ~12KB → ~5KB
- Stripped philosophy (now in SOUL.md), removed stale references
- Removed current_focus, proposals, desktop-specific outdated sections
- Added back navigation flow instructions + flag-to-Minh rule for navigation failures
- Still a clean operational entrypoint that links to reference/

---

## Remaining Work

1. ~~**[CC]** Split/archive ARCHITECTURE.md~~ ✅ Done
2. ~~**[CC/Carnie]** Update TOOLS.md~~ ✅ TOOLS.md symlinked → ehoy/.claude/claude.md; carnie.md updated as Carnie-specific reference
3. ~~**[Carnie]** carnie-the-carnifex .claude/reference/ cleanup~~ ✅ Deleted all 6 stale ref files + ARCHITECTURE.md
4. ~~**[Carnie]** Create TOOLS.md symlink~~ ✅ Committed to carnie-the-carnifex; Carnie pulled on VPS
5. ~~**[CC]** Set up `menhguin/ehoy-data` upstream repo~~ ✅ Full data pushed (LFS; excludes twitter zip >2GB + sensitive)
6. **[Minh, due Mar 7]** Second pass trim on SOUL.md + USER.md (#458)

---

## Verification

- [x] `ehoy/.claude/SOUL.md` and `USER.md` exist and are readable
- [x] Carnie SOUL.md/USER.md symlinks resolve to ehoy files
- [x] `claude.md` is slimmed, operational, links to reference/ (also universal TOOLS.md entrypoint)
- [x] ARCHITECTURE.md content distributed (or archived)
- [x] `menhguin/ehoy-data` pushed with full data (LFS-tracked html, js, images, zip, mp4)

---

## Progress

### 2026-03-01 (Claudesday — Carnie, then CC)
**Problem:** No-context agent pathing across multi-agent setup; maps go stale; design conversation needed
**Solution:** Full design + Phase 1/2 execution in Slack thread with Carnie. Carnie hit context overflow at the ehoy-data/macbook OpenClaw setup step. CC picked up and created this task file.
**Done:** Skills cleanup, CPP split into SOUL.md+USER.md, symlinks set up, claude.md slimmed, spawned tasks #303/#457/#458

**CC Session (continued):**
- ARCHITECTURE.md archived, content distributed to claude.md + mac-setup.md + carnie.md
- carnie-the-carnifex .claude/reference/ (16 files) deleted — stale, replaced by pointers in ehoy/reference/carnie.md
- TOOLS.md replaced with symlink → ehoy/.claude/claude.md (universal entrypoint for all agents)
- New reference files: slack.md, beeper.md, ehoy-data.md — inter-agent/shared infrastructure separated
- ehoy-data pushed to GitHub with full LFS coverage (html, js, images, zip, mp4/mov)
- Carnie pulled VPS, confirmed ehoy + carnie-the-carnifex good

**TASK FINISHED #436:** Improve no-context agent pathing + simplify/remove maps

---

## Spawned Tasks

- **#303** — Migrate query-external-data to OpenClaw/Carnie (due Mar 8)
- **#457** — Dedupe/merge AGENTS.md with ehoy conventions (no due date)
- **#458** — Second pass: trim/refine SOUL.md + USER.md (due Mar 7, Minh)

---

## Notes

- Carnie's workspace files (SOUL/USER/IDENTITY/TOOLS/AGENTS) are never overwritten by OpenClaw updates — safe to customize aggressively
- Symlink pattern: ehoy is the reference node; agents symlink to ehoy for shared resources
- IDENTITY.md stays agent-specific (not symlinked) — each agent has their own identity
- Goal: any new OpenClaw agent can follow the same pattern with minimal setup
