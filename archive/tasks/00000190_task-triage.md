# Task #00000190: Task Triage Session (formerly #126)

**Started:** 2026-01-10
**Goal:** Clear ~30-50 tasks that are done but not documented

---

## Progress

### Batch 1 (IDs 00000001–00000016)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000001 | Review existing summaries | **keep** | Drive cluster backlog |
| 00000004 | Transfer autonomous commerce notes | **done** (2024-12-30) | Initial transfer complete, Jay redirected to LiveWeb |
| 00000005 | Decide Drive API vs Supermemory | **keep** | Drive cluster backlog |
| 00000007 | Continue classifying ~738 .gdoc files | **keep** | Drive cluster backlog |
| 00000008 | Review Unsorted folder | **keep** | Drive cluster backlog |
| 00000009 | Improve classification prompt | **done** (2024-12-29) | Fleshed out pre-ehoy |
| 00000010 | Audit document_summaries.csv | **keep** | Drive cluster backlog |
| 00000011 | Create summaries for pre-summarisation docs | **keep** | Drive cluster backlog |
| 00000013 | Check for duplicate entries | **keep** | Drive cluster backlog |
| 00000014 | Verify folder paths in registry | **dead** | AI-generated cruft |
| 00000015 | Add batch processing mode | **dead** | AI-generated cruft |
| 00000016 | Add progress bar for batch ops | **dead** | AI-generated cruft |

**Running tally:** 37 archived (21 done, 12 dead, 5 merged, 1 ongoing), ~99 remaining

**Session complete!** Ready for CC execution.

**Post-triage additions (Jan 10 18:30):**
- #201: Remind Parth to sign forms (rolled from Jan 8)
- #202: Remind Jay re: Steven Halim + frontier lab contacts (rolled from Jan 8)
- #199 expanded: now includes signoff backdating from Jan 6 + automated reminder parsing
- Jan 8 Daily Notes reminders cleared (5 done, 2 → new tasks)

---

## CC Execution Log (2026-01-10)

**Executed by:** Claude Code

**Changes applied:**
1. ✅ Archived 18 done tasks + 12 dead tasks to task_archive.csv
2. ✅ Applied 5 merge verdicts:
   - #63 → #189 (people tracking)
   - #72 → #187 (yapping/HUD tie-in)
   - #103 → #105 (calendar reminders)
   - #106 → #48 (SMU reply)
   - #108 → #117 (long-running agent)
3. ✅ Applied 17 Claudesday date shifts
4. ✅ Updated task notes with SOON bucket annotations and cross-references
5. ✅ Verified #96-99 have personal/irl tag
6. ✅ Set #85 to "ongoing" status
7. ✅ Updated internal cross-references (#108→#117, #63→#189, etc.)

**Final counts:**
- todo.csv: 74 tasks (down from ~110)
- task_archive.csv: 114 entries (up from 84)

**Open question:** How to handle ongoing/persistent tasks?
- Examples: "LiveWeb eval" (it's literally his job), "dedupe docs" (always ongoing)
- Options: (A) Discard as not actionable (B) Convert to project README (C) "ongoing" status marker
- Current pattern: mark done with last meaningful update date

---

### Batch 2 (IDs 00000022–00000032)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000022 | Create related documents feature | **dead** | AI-gen, blocked by deprioritized Drive work |
| 00000023 | Create MCP server for Claude Code | **dead** | AI-gen, native MCP ecosystem covers |
| 00000024 | Add natural language query interface | **dead** | AI-gen, Claude search covers |
| 00000025 | Implement find document about X | **dead** | AI-gen, Claude Drive connector covers |
| 00000028 | Cross-platform search | **dead** | AI-gen, Claude connectors exist |
| 00000029 | Browser history/bookmarks integration | **keep (SOON)** | Bundle with #66 (chrome tabs) + Claude browser extension experiment |
| 00000030 | Local file system indexing | **done** (~2024-12-31) | Completed when local filesystem MCP introduced |
| 00000031 | Add unit tests for core functions | **dead** | AI-gen, no actual coding happening |
| 00000032 | Set up CI/CD for testing | **dead** | AI-gen, premature |

---

### Batch 3 (IDs 00000039–00000051)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000039 | Flesh out about-me.md with proper bio | **keep** | |
| 00000040 | Make tool descriptions update globally | **dead** | Ended up not using tool, natural language commands instead |
| 00000044 | Read Asuka's biohack Notion doc | **keep** | |
| 00000045 | Clean up hotel room + order laundry | **done** (2026-01-06) | Before meeting Asuka and flight |
| 00000046 | Scope out interp project | **keep** | Next Claudesday... again |
| 00000047 | Transfer 2025 notes backlog from docs | **keep** | Almost done with initial core ehoy arch |
| 00000048 | Research alternative graduation paths | **keep** | |
| 00000049 | LiveWeb eval for HUD | **done** (2026-01-09) | Ongoing project |
| 00000050 | Design task dates/reminders system | **done** (~2026-01-05) | Solved by reminders in daily notes |
| 00000051 | Research Chinese AI IPOs | **keep** | Backlog, not urgent |

---

### Batch 4 (IDs 00000053–00000068)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000053 | Connect with fitness trainer + gym + saunas | **keep (SOON-human)** | Human tasks to clear |
| 00000054 | Buy jacket from Drive | **keep (Claudesday)** | Browser automation test candidate |
| 00000055 | Book private psych appointment Feb 4th | **done** | Check email for Joanne @ wellness centre |
| 00000056 | Book hair appointment Zig Shee Feb 10th | **keep** | |
| 00000057 | NUH ADHD appointment - Dr. Ho walk-in | **keep** | |
| 00000058 | Design generalised retroactive logging flywheel | **done** (2026-01-10) | Finished retroactive logging today |
| 00000059 | Research longer-horizon agent scaffolds | **keep (SOON)** | Add "ralph wiggum protocol" - Anthropic's simple protocol for longer agent tasks |
| 00000060 | Improve task CSV management | **keep** | |
| 00000061 | Optimize context loading with view_range | **keep** | Bundle with #188 (was #124), within next week but ongoing |
| 00000062 | Tighten/dedupe instruction docs | **done** (2026-01-10) | Latest instruction refactor just now |
| 00000063 | Flesh out person/people tracking system | **merge #189** | Duplicate (was #125) |
| 00000064 | Respond to message backlog | **keep** | Due Jan 11 |
| 00000065 | Integrate messaging apps with ehoy | **keep** | |
| 00000066 | Reduce Chrome tab count | **keep (SOON)** | Bundle with #29 |
| 00000067 | Backdate Daily Notes pre-Dec-28 | **keep** | Backlog |
| 00000068 | Explore GLM Chinese LLMs | **keep** | Backlog |

---

### Batch 5 (IDs 00000069–00000082)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000069 | Create personal website | **keep** | |
| 00000070 | Write AI Research guide | **keep** | |
| 00000071 | Make logging more natural/creative | **keep** | |
| 00000072 | Post about Claude prompting experiment | **merge #187** | Subsume under yapping/HUD tie-in (was #123) |
| 00000073 | Unsupervised agentic bio flywheel | **keep** | |
| 00000074 | GUI automation battlestation | **keep (SOON)** | Part of browser automation bundle |
| 00000075 | Claude hardware integrations | **keep** | Exploratory |
| 00000076 | Research fitness tracker integration | **keep** | Exploratory |
| 00000077 | Research Claude genome analysis | **keep** | Exploratory |
| 00000078 | Set up Claude email inbox management | **keep** | Backlog |
| 00000080 | Set up HUD work integrations | **keep** | |
| 00000081 | Investigate Claude tools | **keep** | |
| 00000082 | Set up Claude Code + LaTeX workflow | **keep** | |

---

### Batch 6 (IDs 00000085–00000099)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000085 | Flesh out liveweb + moneybench | **ongoing** | It's his job, set due to "ongoing" |
| 00000086 | Figure out secure CUA credentials | **done** (2026-01-04) | PII Credential Setup session |
| 00000087 | Sync hud.ai and hud.so email inboxes | **keep (SOON)** | |
| 00000088 | Back up SSN securely | **keep** | Due today |
| 00000089 | Fill up secrets/.env | **done** (2026-01-04) | Same session as #86 |
| 00000090 | Review CC best practices from Twitter | **keep** | |
| 00000092 | Retroactive Daily Notes fixes | **done** (2026-01-10) | Task file completed |
| 00000093 | Figure out project handling for logging | **done** (2026-01-05) | Retroactive logging docs session |
| 00000094 | Separate portable CPP from ehoy config | **done** (2026-01-09) | CPP last updated, largely stable |
| 00000095 | Prep ehoy for multi-agent architecture | **done** (2026-01-10) | Subagents test counts as the feature |
| 00000096 | Export WhatsApp logs | **keep** | Part of #101, check irl tag |
| 00000097 | Meet Gail for LiveWeb rubrics | **keep** | Due Jan 15, check irl tag |
| 00000098 | Add Slack export + sync | **keep** | Part of #101, check irl tag |
| 00000099 | Coordinate meeting with River | **keep** | Due Feb 1, check irl tag |

**TODO at execution:** Verify 96-99 have personal/irl tag

---

### Batch 7 (IDs 00000100–00000117)
| ID | Title | Verdict | Notes |
|---|---|---|---|
| 00000100 | Finish IBKR API setup | **keep** | |
| 00000101 | Finish WhatsApp and Slack export | **dead** | Discard, keep #96 and #98 split |
| 00000102 | Book SF and Brazil ICLR trip | **keep** | |
| 00000103 | Set up recurring reminders | **merge #105** | |
| 00000104 | Improve State-Tool workflow | **done** (2026-01-07) | Iteratively fixed when logging wasn't consistent |
| 00000105 | Figure out calendar reminders + Claudesday | **keep** | #103 merged here |
| 00000106 | Reply to SMU email | **done** + **merge #48** | "she was kind of an ass about it and next term i have to talk to higher ups" |
| 00000107 | Explore Windows-MCP capabilities | **keep (SOON)** | Browser cluster |
| 00000108 | Figure out Claude Code long-running agent | **merge #117** | Same as ralph wiggum |
| 00000109 | Start ascendance | **keep** | Redundant but vibe |
| 00000110 | Switch informal deadlines to Claudesdays | **DO NOW** | CC task: find future notes not on Sunday |
| 00000111 | Respond to Judd Rosenblatt re: BCI | **keep** | |
| 00000112 | Weigh Apple vs Android | **keep** | |
| 00000113 | Transfer deep research results | **keep** | |
| 00000114 | Unify Claudesday documentation | **keep** | |
| 00000115 | Export rest of Telegram + media | **keep** | |
| 00000116 | Consider automating daily sync | **keep** | |
| 00000117 | Multi-agent + parallel-agent | **keep** | #59 and #108 merge here |
| 00000120 | Troubleshoot CC agent logging | **done** (2026-01-09) | Agent SOP + folder restructure session |
| 00000196 | Daily Notes task attribution | **done** (2026-01-10) | Completed by CC parallel agents |

---

## SOON bucket (do by Claudesday)
- #29 Browser history/bookmarks integration
- #66 Reduce Chrome tab count (500+ tabs)
- #74 GUI automation battlestation (browser automation bundle)
- #87 Sync hud.ai and hud.so email inboxes
- #107 Explore Windows-MCP capabilities
- #53 Fitness trainer + gym + saunas (human)
- #59 Ralph Wiggum protocol research → merged into #117
- Claude browser extension experiment

## Claudesday tomorrow
- #54 Buy jacket (browser automation test)

---

## ~~BLOCKER~~ RESOLVED: Duplicate Task IDs

**Fixed 2026-01-10 ~10:15**

Discovered: Tasks 122-136 in todo.csv conflicted with archived tasks 122-185.

**The problem was:**
- Archive (task_archive.csv): IDs 122-185 are changelog entries from Jan 4-8 back-archiving
- Todo (todo.csv): IDs 122-136 were active pending tasks
- These were DIFFERENT tasks with the SAME IDs

**Resolution applied:**
1. ✅ Renumbered todo.csv tasks 122-136 → 186-200 (shift +64)
2. ✅ Updated internal cross-references in notes fields
3. ✅ Renamed scratchpad task files (132→196, 135→199, 126→190)
4. Daily Notes attributions unchanged — they correctly reference archive IDs

---

### Task #110: Claudesday Date Normalization

**Shifts to apply at execution:**
| ID | From | To | Reason |
|---|---|---|---|
| 00000080 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000088 | 2026-01-10 | 2026-01-11 | → this Claudesday |
| 00000092 | 2026-01-12 | 2026-01-11 | → this Claudesday (already done) |
| 00000097 | 2026-01-15 | 2026-01-18 | → next Claudesday |
| 00000103 | 2026-01-15 | 2026-01-18 | → next Claudesday |
| 00000110 | 2026-02-02 | 2026-02-01 | → first Feb Claudesday |
| 00000111 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000113 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000114 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000120 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000121 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000187 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000189 | 2026-02-02 | 2026-02-01 | → first Feb Claudesday |
| 00000191 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000192 | 2026-02-23 | 2026-02-22 | → fourth Feb Claudesday |
| 00000199 | 2026-01-12 | 2026-01-11 | → this Claudesday |
| 00000069 | 2026-02-28 | 2026-03-01 | → first March Claudesday |
| 00000070 | 2026-02-28 | 2026-03-01 | → first March Claudesday |

**NOT moving (medical appointments):**
- 00000057: Feb 4 (Dr. Ho walk-in)
- 00000055: Jan 18 deadline for Feb 4 booking

---

## Pending Batches

Completed: Batches 1-6 (IDs 1-99)
Remaining: IDs 100+ (approx 20 more tasks)

**Next batch:** IDs 00000100–00000117
