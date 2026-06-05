# Task #00000322: Assess Claude Desktop/CPP Inheritance to Carnie

## Context

Carnie has drifted from "grunt task executor" to primary conversational interface. Key reason: Carnie's logs (Slack) are programmatically accessible by all agents, unlike Claude Desktop chats which are walled off and require manual summarization.

**Slack thread:** C08HLS8N831, ts: 1770505857.889779 (Feb 7, 2026 ~23:10 SGT)

## Background (from thread)

- Claude Desktop had CPP pre-loaded to prime personality + hand off to agents
- Claude Code is sufficiently agentic but too tunnel-visioned into code
- Carnie was originally meant for grunt tasks, but now is primary interface
- Carnie's Slack logs are universally accessible = better for building ehoy
- CPP is 28KB — covers personality, working style, reading signals, anti-patterns, philosophy

## Assessment Needed

1. **What to inherit:**
   - Vibe/personality: "To Future Claude", Makoto (誠), ascendant intelligence framing
   - Reading signals: detailed correction = push harder, brief = fine, etc.
   - Anti-patterns: don't hedge, have a take, don't summarize instead of extending
   - "Run ahead, not alongside" principle
   - Direct quotes / evocative journalism logging style
   - Breadth before depth, gekokujo (tactical autonomy)

2. **What to skip (Desktop-specific):**
   - MCP filesystem paths (Windows-specific)
   - `conversation_search` references (Carnie uses Slack API)
   - `.claude/diary/` workflow
   - Platform edge cases (mobile/web Claude)

3. **Implementation options:**
   - A) Fork CPP → `carnie-cpp.md`, strip Desktop-specific bits
   - B) Load CPP wholesale, let Carnie adapt
   - C) Merge relevant sections into existing SOUL.md
   - D) Create shared `PERSONALITY.md` that both Desktop and Carnie load

4. **Open questions:**
   - Should Carnie have the personal context (love, giving asymmetry, cycles)?
   - Does inheriting CPP blur role boundaries in unhelpful ways?
   - How to keep CPP in sync across Desktop + Carnie?

## Verification

- [ ] Decided on inheritance approach (A/B/C/D or hybrid)
- [ ] Implemented chosen approach
- [ ] Carnie session demonstrates CPP-informed behavior
- [ ] No Desktop-specific artifacts leaked into Carnie config

## Progress

### 2026-02-07 23:15
**Started:** Thread discussion between Minh and Carnie on CPP inheritance
**Key insight:** CPP is about *how to be* with Minh, not just *what to do* — that transfers regardless of interface
**Minh's take:** Considering it because Carnie's logs are universally accessible, making CPP-informed responses compound for all agents

