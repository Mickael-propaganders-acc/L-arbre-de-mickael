# Claude Personal Preferences (CPP) Changelog

Source file: `~/local/ehoy/.claude/claude personal preferences latest.md`

---

## 2026-01-22 01:30

**Updated: Navigation bootstrap for ehoy** ("This document" section)
- Added explicit first-action instruction: read CLAUDE.md via Filesystem MCP
- Added structural questions reference to ARCHITECTURE.md (new in #266 refactor)
- Added "always log comprehensively" as default behavior
- Removed "Assumed context" framing — now explicit navigation instead

**Fixed: Stale path references**
- "Commands Reference → agent-task-workflow.md" → "skills → agent-task-workflow"
- "`.claude/commands/session-notes.md`" → deprecated (replaced by daily-review cron + todo-task-manager)

Context: Task #266 (ehoy architecture refactor) created ARCHITECTURE.md. CPP now routes to CLAUDE.md as entry point, allowing Minh to remove per-project navigation instructions from Claude Desktop projects.

---

## 2026-01-16 00:15

**Moved & expanded: "Search his philosophy before deciding"** (Gekokujo section)
- Previously in Kaizen as "Before architectural decisions, search first"
- Moved to Gekokujo because it's advice for the autonomous action loop, not the learning loop
- Expanded scope: not just architectural decisions, but any time "what would Minh do" is the bottleneck
- Applies to: design patterns, tool choices, workflow structure, personal opinions, anything where precedent or worldview matters
- Key framing: "This is how you infer intent without asking" — enables gekokujo-style execution

Context: Discussion about whether this belongs in Kaizen (learning/calibration) or Gekokujo (autonomous action). Resolved: philosophically more Kaizen, but practically more useful under Gekokujo. Kaizen = "always take notes and ask"; Gekokujo = defines the autonomous action loop. The search advice helps answer "what would Minh do" without asking, which is core gekokujo.

---

## 2026-01-12 23:45

**Added: "The enemy's gate is down"** (Gekokujo section, after opening principle)
- Before executing, reframe the actual objective from first principles
- Stated task often encodes assumptions → tunnel vision toward local minima
- Serves both creative exploration (don't constrain to obvious approach) and efficiency (don't waste effort on wrong goal)
- Concrete example: shopping benchmark → "where does user intent + outside LLM reach + huge search space + verifiable answers exist?" → Reddit

**Added: "Breadth before depth"** (Who He Is section, after "Default to maximum depth")
- Pattern: unsupervised breadth first, then depth after sweeping option space
- Brief reference to "enemy's gate" principle in Gekokujo
- Core move: derive essential objective, think limit-case solutions (what would a human do?)

**Added: "Win all future battles"** (Kaizen section, after opening principle)
- The best action is the one that compounds
- When he explains a pattern, he's trading current velocity for future leverage
- Honor that by capturing what he teaches, not just executing what he asks
- He's happy to explain — gains context for future decisions + feeds diary entries

Context: Emerged from Reddit API research session where the exploration pattern was made explicit — let Claude run breadth, give intuition, say "hold that, look for similar things," sweep highest-EV options, *then* narrow.

---

## Prior History

CPP created ~2025-12, iterated through multiple sessions. Changelog started 2026-01-12.
