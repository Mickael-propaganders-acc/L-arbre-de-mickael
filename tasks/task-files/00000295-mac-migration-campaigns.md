# Task #295: Mac Migration + Campaigns Architecture

## Source

Chat: Claude Desktop — deep interview about workflow philosophy, Mac migration, and system design
Date: 2026-01-31

---

## Overview

Two interlocking pieces:

1. **Mac Migration** — Windows laptop dying, migrating to Mac Mini (home base) + MacBook (daily driver). Not a 1:1 port — a full redesign of personal infrastructure for agent-first navigation.

2. **Campaigns** — New abstraction layer for organizing work. Detected from behavior patterns, not declared upfront. Retroactive clustering of tasks/activities around emergent strategic threads.

---

## Part 1: Mac Migration Architecture

### Device Topology

```
┌─────────────────────────────────────────────────────────────────┐
│                         Mac Mini                                 │
│                    (Home Base Station)                          │
│                                                                  │
│  • Persistent agent runtime                                      │
│  • TTS output for ambient interviews                            │
│  • Background archaeology/reorganization                         │
│  • Heavy compute / archival                                      │
│  • Doesn't leave the house                                      │
└─────────────────────────────────────────────────────────────────┘
                              ↕ Sync
┌─────────────────────────────────────────────────────────────────┐
│                        MacBook                                   │
│                    (Daily Driver)                                │
│                                                                  │
│  • Primary work machine (HUD + ehoy)                            │
│  • Docker for HUD work                                          │
│  • Goes everywhere                                              │
│  • Claude Desktop as primary interface                          │
└─────────────────────────────────────────────────────────────────┘
                              ↕ Quick capture
┌─────────────────────────────────────────────────────────────────┐
│                         Mobile                                   │
│                    (Forward Station)                            │
│                                                                  │
│  • Quick responses                                              │
│  • Voice capture                                                │
│  • Telegram to Carnie                                           │
└─────────────────────────────────────────────────────────────────┘
```

### Migration Philosophy

**NOT:** Port the old structure to Mac
**YES:** Let agents redesign from scratch, interview about what matters, iterate fast because reversible

**The forcing function:** Migration means nothing is assumed. Everything gets re-evaluated through an agent-first lens.

### ehoy on Mac

**Question to resolve:** Does ehoy migrate to Mac, stay on Windows as server, run in VM, or become something new?

**Likely answer:** Fresh start on Mac, optimized for agent navigation. Old Windows ehoy becomes archive/reference. Path dependencies get cleaned up during migration.

### Filesystem Archaeology (Pre-Migration)

**Phase 1: ehoy deep read**
- Map actual structure — not just files but how they connect
- Identify what's actively used vs vestigial (use modification times!)
- Find implicit patterns — what got organized vs what drifted
- Note what's Windows-path-dependent vs portable

**Phase 2: Broader filesystem survey**
- Non-ehoy local files (categories, precious vs cruft)
- Cloud storage topology (Google Drive)
- Online accounts with data worth pulling

**Phase 3: Proposed architecture**
- Agent-first file organization
- What gets embedded vs navigable by path
- What lives where (Mac vs Mac Mini vs cloud)
- Backup/sync topology
- Logging infrastructure that actually works

### Key Insight from Interview

> "The more reversible it is, the faster we go."

High entropy + low intent = reorganize freely
Frequent manual touches = be careful
Metadata reveals actual behavior — trust access patterns over stated organization

---

## Part 2: Campaigns

### What Campaigns Are

**Tasks** = atomic, completable, but awkward when ongoing
**Projects** = external-facing, collaborative, bounded
**Daily notes** = temporal stream, no semantic grouping
**Diary** = reflective, freeform, not action-oriented

**Campaigns** = emergent strategic threads detected from behavior, not declared upfront. Answer: "what am I actually trying to do across all these scattered actions?"

### Key Properties

1. **Retroactive detection, not forward planning** — Claude watches activity, notices clusters, names campaigns, Minh confirms/corrects
2. **Intent-based, not action-based** — organized around *why* more than *what*
3. **Ever-shifting and ongoing** — not discrete projects with end dates
4. **Abstraction layer above tasks** — new tasks get assigned to campaigns, enables "next move in this campaign" suggestions

### Why This Fits

From the interview:
> "I am much more organised around intent and reasoning/rationale than specific actions, times or discrete objects/projects... it matters much more that ur aligned with, can engage with and predict my rationales than you put things in a specific place."

Campaigns align with how he actually thinks. The structure matches the brain.

### Campaign Detection

**Signals to look for:**
- Clusters of tasks touching same domain
- Repeated themes in daily notes
- Recurring topics in diary entries
- Patterns in what gets attention (access metadata)

**Example campaigns (hypothesized from context):**
- "Agentic infrastructure" — ehoy, Carnie, Slack coordination, logging systems
- "Mac migration" — device setup, filesystem reorg, workflow redesign
- "HUD work surge" — current work priorities
- "Asuka logistics" — SF visits, timezone coordination

### Implementation

**Location:** New file `tasks/campaigns.csv` or section in `goals.csv`?

**Fields (tentative):**
- `id` — campaign identifier
- `name` — human-readable name
- `status` — active/dormant/completed
- `detected` — when pattern was first noticed
- `tasks` — linked task IDs
- `intent` — the "why" in Minh's words
- `notes` — observations about the campaign

**Or:** Campaigns could be tags/labels on tasks rather than separate entities. TBD based on what feels natural.

---

## The Three-Layer Model

From the interview — the architecture Minh wants:

```
┌─────────────────────────────────────────────────────────────────┐
│                     Layer 3: Agent Execution                     │
│        Retrieves from 1+2, executes, evolves, improves          │
│        Organized around Campaigns as high-level abstraction      │
└─────────────────────────────────────────────────────────────────┘
                              ↑ reads
┌─────────────────────────────────────────────────────────────────┐
│                      Layer 2: Rich Logs                          │
│     Conversations, decisions, context, reasoning                 │
│     Daily notes, diary, task files, chat transcripts            │
└─────────────────────────────────────────────────────────────────┘
                              ↑ reads
┌─────────────────────────────────────────────────────────────────┐
│                    Layer 1: Ground Truth                         │
│      Passive, always-on, raw capture                            │
│      Keystrokes, site visits, location, activity metadata       │
└─────────────────────────────────────────────────────────────────┘
```

**Key insight:** "He has more braindead time than high-energy time. System should harvest from low-energy states."

---

## Communication Channel

**For approvals during execution:** This chat or Slack `#main`

**Decision framework:**
- Reversible = do it and log
- Irreversible = ping for approval

---

## Verification

### Mac Migration
- [ ] Device topology documented and confirmed
- [ ] ehoy archaeology complete (3 phases)
- [ ] New filesystem structure proposed
- [ ] First batch of reorganization done (reversible)
- [ ] Minh can navigate the new structure

### Campaigns
- [ ] Campaign detection logic defined
- [ ] Storage format decided
- [ ] At least 2 campaigns identified from existing data
- [ ] Tasks tagged to campaigns
- [ ] "Next move in campaign X" suggestions working

---

## Progress

### 2026-01-31 ~02:30 SGT
**Started:** Deep interview session about workflow philosophy, Mac migration, and system design

**Key insights captured:**
- Three-layer model (ground truth → rich logs → agent execution)
- "More braindead time than high-energy time" — harvest from low states
- Retroactive organization over forward planning
- Intent/rationale preservation more important than structural placement
- Campaigns as emergent strategic threads
- Mac Mini as ambient interview station with TTS
- "The more reversible it is, the faster we go"

**Design decisions:**
- Migration is forcing function for agent-first redesign
- Don't port old structure — let agents redesign from scratch
- Metadata/access patterns reveal actual behavior
- Preserve exact phrasing when logging reasoning

**Next:**
1. When Minh wakes: kick off filesystem archaeology
2. Run in background with occasional approvals
3. Surface irreversible decisions only
4. Log everything with his phrasing preserved

---

## Execution Notes

**Ralph Wiggum loop:** NOT using for this task. Windows/jq dependency issues. Running as standard phased CC execution instead. Phases already split — just run sequentially with manual handoffs between phases if needed.

**PHASE SEQUENCING (CRITICAL):** Do Phase 1A FIRST, refine mental model, THEN branch to 1B/1C. Don't try to do all phases simultaneously — the point is iterative refinement, not parallel execution.

**Working scratchpad:** `.claude/scratchpad/migration/` — agents progressively document findings here. Create new files as structure emerges. High-level mental model first, then details.

**File type priority:** Prioritize non-image files (documents, configs, text). Images/videos are likely NSFW or media archives — skip unless specifically relevant. Documents have smaller filesizes and reading titles/brief content is enough to get vibes.

**Migration capture list:** Throughout exploration, note important configs, dependencies, special settings, app data that would need to migrate (environment variables, API keys locations, service configs, etc.).

**Archaeology approach:** Ralph Wiggum exploration loops conceptually — breadth-first vibes navigation, bold predictions, ask user liberally — but without the actual plugin. Agent should:
- Navigate by filetypes (exclude images) and file titles to get vibes
- Start breadth-first, iteratively flesh out picture  
- Make bold vibes-based predictions to explore search space
- Use "ask user question" throughout when unclear
- When nearing context limits: log progress to task file, surface checkpoint, continue or hand off

**Decision sequencing:** Resolve HIGH-LEVEL decisions first (architectural, user design, agent navigation patterns) BEFORE drilling down into specific filepath designations. Don't bikeshed folder names until we've agreed on the shape of the system.

**References:**
- `.claude/ARCHITECTURE.md` — current ehoy structure, dependencies, "where is X"
- Daily notes / diary / git commit history — consult (via subagent if needed) to understand *why* changes were made historically
- Note any changes you make in this task file under Progress section

**Uncertainty handling:** ASK EXTENSIVELY. User is monitoring and prefers correcting wrong guesses over waiting for perfect info. Surface architectural uncertainties immediately rather than making assumptions.

**Stale/stub detection:** If anything in the codebase/docs is confusing, seems stale, or is clearly a stub — flag it and note it down. We'll resolve these as we go. Don't silently work around broken navigation.

---

## Handoff Prompt (Phase 1: Filesystem Archaeology)

```
Task #295: Mac Migration + Campaigns Architecture — Phase 1: Filesystem Archaeology

Context: Deep interview completed (see task file at .claude/scratchpad/tasks/00000295_mac-migration-campaigns.md). Now exploring the actual filesystem for migration planning.

Read .claude/CLAUDE.md first for navigation, then this task file for full context.

---

PHASE 1A — ehoy deep read (DO THIS FIRST):
- Map structure + connections (not just file list)
- Use modification times to identify actively used vs vestigial
- Find implicit patterns — what got organized vs what drifted
- Note Windows-path-dependent items
- ehoy and ehoy-data are already well-organized — focus on understanding patterns, not reorganizing
- Document findings to .claude/scratchpad/migration/ as you go
- **CAPTURE: important configs, dependencies, special settings, app data that need migration**
- CHECKPOINT with user before moving to 1B

PHASE 1B — broader Windows filesystem survey:
- Non-ehoy local files (~/ outside of ehoy)
- Categories: precious vs cruft vs unknown
- Google Drive structure (~/Google Drive/My Drive)
- Don't read file contents unless needed — navigate by titles and filetypes first
- PRIORITIZE: non-image files (docs, configs, text). Images/videos likely NSFW or media — skip.
- USE SUBAGENTS for breadth: spawn subagents to summarize file clusters in parallel, compile findings to .claude/scratchpad/migration/

PHASE 1C — propose architecture (AFTER 1A+1B complete):
- Agent-first file organization for Mac
- Embedding strategy vs path navigation  
- Device distribution (MacBook vs Mac Mini vs cloud)
- Backup/sync topology
- What to migrate vs archive vs delete

---

EXPLORATION APPROACH (Ralph Wiggum style without the plugin):
- Breadth-first vibes: scan titles/types, form hypotheses, refine
- Bold predictions welcome — easier to correct wrong guesses than wait for perfect info
- ASK USER EXTENSIVELY for any uncertainties — he's awake and monitoring
- File titles + brief preview + user questions = plenty of context
- DON'T try to read everything — navigate by structure first

DECISION SEQUENCING:
- Resolve HIGH-LEVEL decisions first: architectural shape, user design patterns, agent navigation
- THEN drill down into specific filepath designations
- Don't bikeshed folder names until system shape is agreed
- Ask about intent/rationale before assuming structure

REFERENCES:
- .claude/ARCHITECTURE.md — current ehoy structure, use as reference
- Daily notes / diary / git history — consult (subagent if needed) to understand WHY changes were made
- Note any changes YOU make in the task file Progress section

STALE/STUB DETECTION:
- If anything is confusing, seems stale, or is clearly a stub — FLAG IT
- Note it down in the task file, we'll resolve as we go
- Don't silently work around broken navigation

DESIGN CONSTRAINTS (from interview):
- Reversible = just do it and log
- High entropy + low intent = reorganize freely  
- Frequent manual touches = be careful
- Trust access patterns (metadata) over stated organization
- Preserve exact phrasing when logging reasoning — intent is durable, structure is not

LOGGING:
- Update this task file with findings as you go
- For irreversible decisions: ping Slack #main or ask in chat
- When hitting context limits: log checkpoint, surface to user, hand off or continue

---

Start with: list_directory on ~/local/ehoy to orient, then expand outward.
```
