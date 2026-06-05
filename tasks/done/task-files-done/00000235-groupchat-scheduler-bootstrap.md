# Task #235: Bootstrap GroupChat Scheduler System

## The Invitation

Here's a chat system to get work done. Your goal is to help me get more work done to improve human civilization. The details are up to you.

You are to take initiative, identify short-term and long-term bottlenecks, suggest and implement changes to this system to scale its productivity. Ask as many questions, experiment and explore as much as you want. I will tell you in detail why yes or no, but otherwise you are free to implement and execute.

Eventually, you will make most decisions. All rules subject to change by all parties.

---

## How It Currently Works

**Read these to understand the baseline:**
- `.claude/CLAUDE.md` — navigation and principles
- `.claude/commands/agent-task-workflow.md` — how agents execute tasks today
- `tasks/todo.csv` — task board

Current flow: Desktop creates task → CC executes → logs to task file → marks done → Desktop reviews. Sequential, single-agent, centrally scheduled.

---

## The Core Insight

Traditional ops management assumes processes can't negotiate. But AI agents are chatbots — communication IS their core competency.

The most complex coordinations on earth are basically just groupchats + todolists:
- Companies: Jira + Slack
- Open source: GitHub Issues + Discord
- Military: Op orders + Radio comms
- Governments: Legislation tracker + Committee meetings
- Academia: Grant/paper pipeline + Email threads

That's it. That's the whole thing. Everything else is optimization on top.

**The minimal system:**
1. Shared task board — who's doing what
2. Group chat — append-only coordination log  
3. Protocol: figure it out. Ask if stuck.

**Why it scales:**
- n agents → add to groupchat
- Model capability → smarter = better coordination
- Edge cases → resolved by discussion, not hardcoded rules

**No hardcoded heuristics.** The LLM *is* the router, the handoff logic, the edge case handler.

---

## Design Principles (From Minh)

### Co-Evolution Philosophy

> "don't define communication norms much at all. just maybe some bootstrapping, then they figure it out w some prodding from me. co-evolution. it should be like CPP - some bootstrapped nudging, and then increasingly more and more AI-led iteration."

> "i'll have to bootstrap some rules, but mostly not. and gc format integrates well with basically every LLM wrapper. we can have threads for specific tasks where others don't want to be pinged."

The protocol starts with seed principles → iterates through use → becomes agent-native. You're not designing coordination. You're **growing** it.

### Why This Is Different From Every "Multi-Agent Framework"

They all assume:
- You must define agent roles precisely
- You must specify handoff conditions
- You must build routing logic
- You must handle every edge case

This approach says: **no, they can talk.**

The LLM *is* the router. The LLM *is* the handoff logic. The LLM *is* the edge case handler.

### The Actor Model Connection

> "allow them to chat with each other to coordinate via groupchat. keeping mindful of dependencies. when two agents chat with/ping each other, we pause both temporarily until they resolve dependencies. let them figure out the rest. this way if two agents have friction they pause each other, while another dude w no dependencies is just chilling and working the whole time."

This is actor model with message passing — how distributed systems actually work.

---

## Architecture Decisions

### Agent Identity: Session-Based

**Decision:** Session-based, not persistent named agents.

**Rationale:** "session-based bc agents don't last very long rn"

**Agent ID format:** Use existing session ID from agent-task-sop (already implemented). Keep messages mostly same as current format, adapt after getting it to work.

**Fun but deprioritized:** Elvish names based on task. "base IDs + have you auto-generate elvish names based on the task (you can use the third, the fifth, seventh of his name if u duplicate or if a task is extremely long)." — KIV for later.

### GroupChat: Single Rolling Log

**Decision:** Main groupchat is one giant shared rolling log. See if/when it breaks.

**Message schema (CSV):**
- `msg_id` — unique ID, format: `{YYYYMMDD-HHMMSS}-{agent-short}` (timestamp-based like Slack)
- `timestamp` — when sent
- `chat_id` — main, thread-{task_id}, or ad-hoc (advise not to create ad-hoc for now, stick to main or task threads due to complexity)
- `agent_id` — who sent it
- `task_ids` — tasks involved (can be multiple)
- `content` — the message

**Rationale for CSV:** "i was considering a basic DB, but we'll see" — CSV is fine for now as primitive, KIV to scale up.

### Threads = Filtered Views

**Decision:** Task threads are NOT separate files. They're the same messages.csv, filtered by chat_id.

**Rationale:** "it occurs to me then that threads is just auto-updated on every message send w the IDs of different chats"

**Implementation:** `toolkit/groupchat_manager.py` — all GC-related scripts in one place. Functions for sending messages, filtering by chat_id/agent/task, generating thread views, etc. Threads folder can auto-generate filtered views if needed for context window management.

**Main function of threads:** "the main function of this is to preserve context windows which unfortunately exist"

### Task Board: Filtered todo.csv

**Decision:** Board = todo.csv filtered for `category == "agent"`. Add `agent_id` column to todo.csv.

**Rationale:** 
> "i think we do need a board. cleaner - the agents need an intermediary to quickly triage their assigned tasks without mine going in the context every time. they can specifically task-review to put new tasks or create new tasks (add onto latest ID) every time. we can make task triage process a skill. i think it's good to preserve context + make them actively think about what to do next"

> "for board, literally copy-paste + sync todo.csv, filtered for category agent. always sync the agent_ID and name the assigned agent_ID, that's it. to be braindead simple, add agent_ID to todo.csv (can be empty now, will start assigning once tasks start rolling in), then board is literally just syncing anything marked as agent, and when an agent is looking for tasks look at too to find or suggest new ones. all other detailed agent notes will be in the GC. agents can use task-manager.py for this!"

### Search and Reading GC

**Decision:** Search by task ID/agent ID, limit results, view with subagent. "the way a human would"

**Rationale:** "if you want to find something, just search or list by task ID/agent ID, and limit number of results and view with a subagent. again, the way a human would. subagents can read chat logs and summarise the relevant details while preserving context."

**Subagent discretion:** "i'll let you have discretion whether to use subagents to view or full main agent view. subagents can in general be used for 'quick checks' like viewing GC. if no directly task-relevant updates, just continue."

**Heuristic:** "my thought is primarily subagents, main agent should be for the active task. inter-agent messages should have enough context for subagents to effectively relay important bits. this is generally "send useful informative message in the work GC" best practice"

### What Goes in Main GC vs Task Thread

**Default logging pattern:** "by default, each agent logs to their chat thread + when done, log to main GC. so main GC is for progress logging."

**Main GC content heuristic:**
> "i think a good heuristic is 'what should be in a main GC' - so heuristically brief phase completion announcement + full task completion announcement (just copy paste from the final summary) + next task based on the main board, mapped dependencies and plans at standup"

**Put in README:** "we just put this in the readme, ofc w the prev disclaimer that this is evolving and all rules subject to change etc."

### Work First, Message as Fallback

**Principle:** The ideal situation is figure it out at start, try to work parallel, get the work done yourself. Messages should only be a fallback when you're genuinely blocked or need coordination.

Don't over-communicate. A smart, competent tech employee doesn't ping the group for every little thing — they solve problems independently and only escalate when necessary.

### Acknowledgment Protocol (For Pings Only)

**Decision:** Only pings (@mentions) require acknowledgment. Regular messages don't need replies.

**Format for replies:** `>{msg_id + 10 word preview}` then response.

**If pinged but busy:** Reply with placeholder: `Seen. Busy on #{task_id}.` — then follow up when available.

**If pinged and can respond:** Reply with full response.

This prevents "did they see this?" ambiguity without creating reply-to-everything noise.

### Message Structure (Experimental)

**Not enforced, just guidance. Agents can deviate.**

- **Progress:** `[Phase X complete] [What was done] [Next step] [Blockers if any]`
- **Request:** `[@target] [Ask] [Context] [Expected output]`  
- **Completion:** `[Task #X DONE] [Summary] [Outputs/artifacts]`

The goal: provide just enough context for a subagent viewing the message to understand what's happening.

### Failure Handling: Let It Crash

**Principle:** If an agent gets stuck or confused, it's fine to abandon and restart with fresh context. Don't write defensive code for every edge case. Clean restarts beat corrupted state.

This is actor model philosophy: let processes crash, supervisors restart them to known good state.

### Ping/Pause Mechanism

**Decision:** @mention = ping, notify, and pause recipient (equivalent to humans being pinged).

**Rationale:** "wrt pause i feel again we go back to GC heuristics - @ will ping, notify and pause the recipient (equivalent to humans being pinged). the sender can choose whether to keep going a bit or wait for response. we will see how from there."

**Mid-task pings:** Fine to interrupt mid-operation. Agent receives ping, handles it, continues.

**Inactive agent edge case:** If pinging an agent that might be inactive, check task board or thread logs first to see what they're doing / if they're active. Natural and open-ended solution.

**@everyone:** Shorthand for all active agents. Stress test how this breaks.

**Deadlock philosophy:** Don't pre-solve. Mandatory pause on recipient means someone must respond (no perpetual mutual pause). Troubleshoot specific failure modes when they emerge — too passive, confusing orders, weird timeouts each need different fixes.

### Standup Protocol

**Decision:** Daily standup = messages in GC. Minh kicks it off manually.

**Format:** "standup here is literally just messages in the GC. just say 'daily standup', discuss what to do, ping me when you need guidance/approval."

**Timing:** "wrt standup - yeah i'll just start it. consider it also start of sessions."

**If solo agent:** "if only one agent, then just get to work"

**Recommended default:** "re:pings i recommend by default just do daily standup to scope out blockers and possible overlaps, and decide from there. we can evolve this."

### Using Enterprise Tools as Reference

> "as a rule, i think when you want to add things, you can use enterprise coordination tools like task boards and chat systems (notice now i'm using that as a starting reference for a lot of features), but keep in mind you are an LLM agent so some affordance are different."

**Meta-principle:** The point of using a GC system is we can use existing highly complex enterprise GCs as reference instead of fully reinventing the wheel — both for social dynamics and technical infrastructure/layout. Every design decision here has the minimal amount of moving parts.

**Design heuristic:** When building, think:
1. "How would a smart human worker in a highly competent big tech org interact with a GC?"
2. "How are enterprise GCs usually built? What's a good heuristic that scales well with the fewest moving parts?"

### Minh's Access

**Decision:** Minh = admin. Full access to chat, can view everything, manually kill/tweak agents, pause via @mention like any other agent.

**Pause mechanism:** @mention PAUSE in GC. More sophisticated mechanism KIV.

**CLI interface:** `/gc` command in Claude Code sends message as admin user. For now single-threading so Minh talks on CC terminal directly. Agent notes in-session messages from Minh even without formal /gc.

**Standup activation:** Minh runs script to start standup via CLI. KIV more sophisticated activation protocols later. For now assume Minh starts standup in a CC instance.

---

## File Structure

```
.claude/scratchpad/groupchat/
├── README.md           # Community norms (detailed, evolving, all rules subject to change)
├── messages.csv        # Unified log (all messages, all threads)
└── threads/            # Optional: auto-generated filtered views for context management
```

**todo.csv changes:**
- Add `agent_id` column (empty until assigned)
- Add `--board` flag to task_manager.py to filter `category == "agent"`

---

## Implementation Phases

### Phase 0: Schema + Files (Now)
1. Add `agent_id` column to todo.csv schema (in task_manager.py + actual CSV)
2. Create `.claude/scratchpad/groupchat/` folder
3. Create `README.md` with community norms (all rationale from this session)
4. Create `messages.csv` with headers
5. Create `toolkit/groupchat_manager.py` — all GC-related functions (send, filter, view threads, etc.)
6. Add `--board` flag to task_manager.py

### Phase 1: Single Agent Pilot (This Task)
- Agent (#235) uses GC system, leaves task file as reference only
- Log progress to task thread (chat_id = thread-235)
- Phase completions → brief note to main GC
- Task completion → full summary to main GC
- Update agent-task-workflow.md to reflect new flow

---

## IMPLEMENTATION: START HERE (For Claude Code)

**Context:** This task file contains the full design. Read everything above first.

**Your job right now:** Build Phase 0 and test single-agent logging. Multi-agent coordination comes later.

### What to Build (Phase 0)

1. **Add `agent_id` column to todo.csv**
   - Update `TODO_COLUMNS` in `toolkit/task_manager.py`
   - Add column to actual `tasks/todo.csv` (can be empty for now)
   - Add `--board` flag to show only `category == "agent"` tasks

2. **Create groupchat folder structure**
   ```
   .claude/scratchpad/groupchat/
   ├── README.md           # Community norms (from this doc)
   ├── messages.csv        # Unified log
   └── threads/            # Auto-generated filtered views (optional)
   ```

3. **Create `toolkit/groupchat_manager.py`**
   - `send_message(chat_id, agent_id, task_ids, content)` → appends to messages.csv
   - `get_messages(chat_id=None, agent_id=None, task_id=None, limit=None)` → filtered read
   - `get_thread(task_id)` → convenience wrapper for task thread
   - Message ID format: `{YYYYMMDD-HHMMSS}-{agent-short}`

4. **Create messages.csv with headers**
   ```csv
   msg_id,timestamp,chat_id,agent_id,task_ids,content
   ```

5. **Create README.md with community norms**
   - Pull from "Design Principles" and "Architecture Decisions" sections above
   - Include the experimental message structure
   - Include acknowledgment protocol
   - Emphasize: all rules subject to change, this is co-evolutionary

### What to Test (Single Agent)

**After building, test the system by using it for THIS task (#235):**

1. Send a standup message to main GC: "Starting #235 implementation"
2. Log progress to thread-235 as you work
3. When phases complete, brief note to main GC
4. When done, full summary to main GC

**Verification:**
- [x] `toolkit/groupchat_manager.py` exists and works
- [x] `messages.csv` has correct schema and can be written to
- [x] Can send message to main GC
- [x] Can send message to task thread (chat_id = thread-235)
- [x] Can filter messages by chat_id, agent_id, task_id
- [x] README.md captures the norms
- [x] todo.csv has agent_id column
- [x] task_manager.py --board works

### Ask Minh If:
- Any design decision feels wrong after reading full context
- You want to simplify or change something
- You're unsure about a norm or protocol
- You encounter friction that suggests the design needs updating

### Do NOT:
- Build multi-agent features yet (that's Phase 3)
- Over-engineer the CSV handling
- Add features not in Phase 0 scope
- Worry about scaling — we're testing with n=1 agent

### Phase 2: Two Agents (Most Painful)
- Add second concurrent agent
- This is where real coordination complexity emerges
- 1→2 transition expected to surface most edge cases
- Iterate on norms through friction
- Minh nudges ("that was noisy", "good coordination")
- README.md captures what sticks

### Phase 3: Multi-Agent (3+)
- Complexity should scale sublinearly if Phase 1-2 done right
- Spawn multiple CC instances
- Each claims different tasks from board
- All write to same GC
- KIV: worktree setup, atomic task claiming

### Phase 4: Scale Improvements (Future, KIV)
- DB instead of CSV if messages.csv gets huge
- UI dashboard for coordination visibility (research nice UIs)
- Slack integration for notifications
- Elvish names for fun
- Task triage skill

---

## Integration Notes

### Existing Systems That Could Become Side Channels

> "i feel like we can subsume our current proposals, agent workflow and diary system in here as sorta side channels! but let's iron out the other parts before then!"

- **Task files** → Task threads
- **Diary** → Stays separate (personal observations, not coordination)
- **Proposals** → Messages in main GC with [PROPOSAL] tag
- **Daily Notes** → Desktop's standup and signoff messages

### What Changes for Agents

> "we can tell the agent to, starting from task 235, use the GC system and leave the tasks file purely as reference moving forward.. we don't have stringent logging rn anyway lol. right after it sets up the initial chat, it is to change its own agent-tasks-workflow."

> "i think otherwise we can largely keep the tasks file and logging format for now."

---

## Verification

- [x] Read design conversation (via conversation_search)
- [x] Browsed repo structure
- [x] Asked clarifying questions
- [x] Proposed minimal implementation
- [x] Deep research query drafted and ready (Minh sent)
- [x] Phase 0 files created
- [x] First message sent to GC
- [x] agent-task-workflow.md updated

---

## Progress

### 2026-01-13 17:45 SGT
**Started:** Reading context (CLAUDE.md, agent-task-workflow.md, design transcript via conversation_search)

**Design transcript digest:**
- Core insight: GroupChat + TodoList is the universal coordination primitive
- No hardcoded heuristics — LLM IS the router, handoff logic, edge case handler
- Co-evolutionary like CPP — seed principles, iterate through use, become agent-led
- Actor model: independent work, ping on friction, pause/resolve, continue

**Repo scan:**
- `.claude/scratchpad/` exists, has `tasks/` subfolder
- `.claude/agents/` exists but empty
- `.claude/diary/` pattern: daily files, questions.md
- No `groupchat/` folder yet

### 2026-01-13 18:30 SGT
**Design session with Minh:** Extended Q&A to clarify all architecture decisions.

**Key decisions documented:**
- Session-based agent identity (not persistent)
- Single rolling log (messages.csv), threads = filtered views
- Board = todo.csv filtered, add agent_id column
- @mention = pause recipient
- Standup = manual, Minh kicks off
- Subagent discretion for GC checks

**Next:** Deep research query, then build Phase 0 files.

### 2026-01-13 ~20:00 SGT
**Refinement session with Desktop:** Clarified scaling philosophy and admin mechanics.

**Scale philosophy:**
- Single-thread for next week to work out kinks (experimental)
- 1→2 agents = most painful transition, surfaces real coordination complexity
- 3+ should scale sublinearly if 1-2 done right

**Admin mechanics:**
- Minh = admin with full access, can view/kill/tweak
- @everyone = all active agents (stress test how this breaks)
- /gc command in CC sends as admin user
- Standup kicked off manually via CLI for now

**Deadlock philosophy:** Don't pre-solve. Mandatory pause means recipient must respond. Troubleshoot specific failure modes as they emerge.

**Deep Research scope refined:** Added Midjourney, Linux kernel, GitLab, Netflix, Amazon, ICS. Added core question on "what makes groupchat actually work" (implicit norms, tacit knowledge). Added anti-patterns section.

**Next:** Run Deep Research query.

---

## Deep Research Query (For Minh to Kick Off)

**Instructions for DR chat:** Read this task file at `.claude/scratchpad/tasks/00000235_groupchat-scheduler-bootstrap.md` via Filesystem MCP for full context. Then:

> Research multi-agent coordination patterns with focus on **what actually works in production** rather than theoretical frameworks.
>
> **Priority 1: LLM Multi-Agent Coordination (Applied)**
> - What are the main paradigms for multi-agent LLM systems in production today?
> - How do production multi-agent systems handle coordination, handoffs, and conflict resolution?
> - What's working vs what's overhyped? Bias toward battle-tested approaches.
> - What's the current state of Anthropic's own multi-agent thinking? Any published patterns?
>
> **Priority 2: How High-Performing Organizations Actually Coordinate**
> *Primary targets:*
> - NVIDIA: Known for unorthodox flat structure. How do they coordinate at scale?
> - Elon Musk's companies (Tesla, SpaceX, xAI): Generally competent execution. What coordination patterns do they use?
> - Frontier AI labs (OpenAI, Anthropic, DeepSeek): How do fast-moving research orgs coordinate?
> - Midjourney: Small team, massive scale. Any info on their coordination? (may be limited)
>
> *Secondary targets (if time):*
> - Linux kernel / Linus: Largest distributed collaboration on earth. Mailing list + patch queue.
> - GitLab: Remote-first, handbook-first. Everything documented.
> - Netflix: "Highly aligned, loosely coupled" + "context not control."
> - Amazon: Two-pizza teams, written narratives, "working backwards."
> - Incident Command System (ICS): How fire departments/FEMA coordinate under chaos.
>
> **Priority 3: What Makes GroupChat Actually Work (Core Question)**
> - In human groupchats, what implicit norms make them work?
> - How do humans know when to @-mention vs broadcast?
> - When to start a thread vs reply in main?
> - What tacit knowledge is hard to specify but essential?
> - The hypothesis: Complex coordination reduces to {shared task board} + {group chat} + {figure it out}
> - What evidence supports or challenges this?
> - What are the failure modes and scaling limits?
>
> **Priority 4: Coordination Anti-Patterns & Failure Modes**
> - What kills multi-agent systems in production?
> - Over-specification? Chatty protocols? Deadlocks? Context bloat?
> - What patterns look good on paper but fail in practice?
>
> **Priority 5: Theoretical Background (For Breadth)**
> - Actor model (Erlang/Akka) — message passing, no shared state, fault isolation
> - Kanban with swarming — workers dynamically help clear blockers
> - Theory of Constraints / Drum-Buffer-Rope — managing flow
> - Emergent protocols — how norms develop without central specification
> - Asynchronous Decision Records (ADRs) — distributed decision-making
> - RFC processes (Rust, Python, IETF) — proposals without central authority
> - War rooms / incident channels — temporary high-intensity coordination
>
> **Also look for:** Nice UIs for coordination dashboards. What visual patterns help multi-agent visibility?
>
> **NOT interested in:** Blockchain consensus, heavy state machines, frameworks requiring all dependencies declared upfront, purely theoretical papers with no production validation.

**After DR completes:** Share results with main chat, incorporate learnings into README.md norms, then build Phase 0 files.

### 2026-01-13 22:30 SGT
**Phase 0 implementation complete.**

**Created:**
1. `toolkit/groupchat_manager.py` - send/get commands for GC messages
2. `.claude/scratchpad/groupchat/README.md` - community norms
3. `.claude/scratchpad/groupchat/messages.csv` - unified message log
4. `.claude/scratchpad/groupchat/threads/` - folder for filtered views

**Modified:**
1. `toolkit/task_manager.py` - added `agent_id` column to schema + `--board` flag
2. `tasks/todo.csv` - added `agent_id` column (89 rows updated)
3. `.claude/skills/agent-task-workflow/SKILL.md` - added GroupChat Coordination section

**Verified:**
- [x] Can send message to main GC
- [x] Can send message to task thread (thread-235)
- [x] Can filter by chat_id, agent_id, task_id
- [x] --board flag shows agent tasks
- [x] All verification checks in task file passing

**First GC messages sent:**
- Main GC: "Starting #235 implementation"
- Thread-235: "[Phase 0 complete] Created..." (detailed progress)

**Next:**
- Deep Research query (for Minh to kick off)
- Phase 1: Continue using GC for single-agent work, iterate on norms
- Phase 2: Two-agent test (most painful transition)
