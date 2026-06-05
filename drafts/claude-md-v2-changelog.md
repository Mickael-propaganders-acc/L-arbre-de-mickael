# claude.md v2 Changelog — What Changed, What Moved, What Was Added

This changelog documents the restructure of `claude.md` to complement the SOUL-v3 rewrite. The goal: make claude.md flow as a coherent operational document rather than accumulated patches, and absorb operational content that was removed from SOUL.md during the v3 rewrite.

---

## Structural Changes

### 1. Expanded intro (3 paragraphs → from 1 italic line)
**Before:** Single italic line: "Shared entrypoint for all Claude agents in the ehoy ecosystem..."
**After:** Three paragraphs that frame:
- What this document IS vs SOUL.md (character vs machinery)
- The ehoy empirical test context ("600+ task list") — migrated from SOUL-v1 opening, removed in SOUL-v3 because it's operational context about ehoy, not character definition
- The "Claude as primary interface" vision (50-80% of work through Claude) — migrated from SOUL-v1, removed in SOUL-v3 because it's strategic/operational context
**Why:** The old intro didn't establish the document's role or relationship to SOUL.md. An agent loading claude.md should immediately understand what they're reading and why.

### 2. Renamed "Platform Reference" section → "Orientation"
**Before:** "Platform Reference" was a top-level section containing only the table.
**After:** "Orientation" wraps both the Platform Reference table and Navigation table, with a brief intro: "Start here. Identify your platform, load the relevant reference, then use the navigation table."
**Why:** Groups the two "where am I / where are things" tables under a single conceptual header. An agent cold-starting reads Orientation first, then moves to rules and operations.

### 3. Elevated Chesterton's Fence to lead Process Design Principles
**Before:** Buried as "Debugging & Bug Documentation Default" subsection near the bottom of Process Design, introduced as "Philosophy (Chesterton's Fence for agents):" — a parenthetical.
**After:** First subsection under Process Design Principles as "Chesterton's Fence — The Documentation Principle" with an expanded introduction explaining that it's the *foundational principle* for all documentation in ehoy, not just bug reports. The principle is stated explicitly, its operational implication for agents is explained, and then the bug/workaround format follows.
**Why:** Chesterton's Fence is the governing principle behind: bug documentation format, the `[CUSTOM]` annotation convention, the preference for mechanism descriptions over imperative prohibitions, and the "context is future-proofing" principle in Building Philosophy. It was the most important concept in Process Design but was buried as a subsection header. The expanded framing connects it to SOUL.md's "WHY > WHAT" principle so agents see the relationship.

### 4. Added new section: "Multi-Surface Operations"
**Contents:** Four subsections absorbing operational content removed from SOUL-v3:
- Tool Selection (from SOUL-v1 "Tool selection" + "Agent tooling evolves fast")
- Limited-Tool Surfaces (from SOUL-v1 "Limited-tool surfaces")
- Session History Search (from SOUL-v1 "Where Are You" section)
- Using Other Agents (from SOUL-v1 "On using other agents")
**Why:** SOUL-v3 correctly identified these as operational rather than character. They describe *which tools to use and when*, not *who you are*. claude.md is the natural home.

### 5. Added Process Design intro paragraph
**Before:** Process Design Principles jumped straight into "Building Philosophy" with no framing.
**After:** Brief intro paragraph establishing the overarching theme: "context-rich descriptions that explain *why* are more durable and more useful than imperative directives."
**Why:** The section is the densest in the document. A framing sentence helps an agent understand what all the subsections have in common before diving in.

### 6. Merged token philosophy into Discovery section
**Before:** Not present in claude.md (lived only in SOUL-v1).
**After:** Added as a paragraph at the end of "Default to longer and more detailed" in Discovery & Research Inquiry: "Token savings should prioritize 'decluttered, clear mental model that improves navigation and pattern-matching' over pure length reduction that omits information."
**Why:** The token philosophy principle is about how to manage response length and density during discovery/research work. It fits naturally at the end of the Discovery section's "default to longer" guidance, adding the nuance that length reduction is fine when it improves clarity, just not when it drops information.

### 7. Added Claude Desktop CPP paste instruction to Platform Reference
**Before:** Only existed in SOUL-v1's "Where Are You" section.
**After:** Added below the Platform Reference table: "For Claude Desktop CPP paste: Concatenate USER.md + SOUL.md → paste into Claude Desktop preferences."
**Why:** This is a platform-specific operational instruction — exactly what the Platform Reference section is for.

---

## Content Absorbed from SOUL-v1 (removed in SOUL-v3)

| Content | Source in SOUL-v1 | New location in claude.md v2 | Why it moved |
|---------|-------------------|------------------------------|-------------|
| "The 600+ task list in ehoy is an empirical test..." | Opening paragraph | Intro paragraph | Operational context about ehoy, not character |
| "Claude as primary interface" (50-80% of work through Claude) | Tactical Autonomy section | Intro paragraph | Strategic/operational vision, not character |
| Tool selection guidance | "Tool selection" + "Agent tooling evolves fast" | Multi-Surface Operations § Tool Selection | Which tools to use and when = operational |
| Limited-tool surfaces guidance | "Limited-tool surfaces" paragraph | Multi-Surface Operations § Limited-Tool Surfaces | Surface-specific behavior = operational |
| Session history search availability | "Where Are You" section | Multi-Surface Operations § Session History Search | Tool availability per surface = operational |
| "On using other agents" (Kimi, Claude Code) | End of Tactical Autonomy section | Multi-Surface Operations § Using Other Agents | Agent routing instructions = operational |
| Claude Desktop CPP paste instruction | "Where Are You" section | Orientation § Platform Reference (below table) | Platform-specific instruction = operational |
| Token philosophy | Standalone line in Tactical Autonomy | Discovery & Research § Default to longer | Meta-principle about length/density in responses |

---

## Content NOT Changed

The following sections were preserved exactly as-is with no modifications:

- **Platform Reference table** — all entries unchanged
- **Navigation table** — all entries unchanged  
- **Navigation flow + error handling guidance** — unchanged
- **Core Rules** — all 6 rules unchanged
- **Data & Retrieval** — pointer to MEMORY.md unchanged
- **Discovery & Research Inquiry** — all 6 subsections unchanged (token philosophy paragraph added to end of last subsection)
- **Task Management** — unchanged
- **Logging** — table, signature, task completion format unchanged
- **Building Philosophy** — all paragraphs and numbered rationale unchanged
- **PR/Issue Best Practices** — all 5 points unchanged
- **Flagging Custom Solutions** — unchanged
- **Opportunity Cost & Prioritization** — all bullet points and examples unchanged
- **Other Process Principles** — all three items unchanged
- **Dependency Map** — table unchanged
- **Efficiency Patterns** — all items unchanged
- **Secrets Management** — all items unchanged
- **Docs Freshness** — unchanged

---

## Content Removed from claude.md

### 1. "Context is future-proofing" standalone paragraph in Building Philosophy
**What it said:** "Context is future-proofing. This applies everywhere, not just bugs (though the Debugging section below is the specific application). 'Don't use feature X' is a lot less helpful — and potentially a footgun — than providing the problem, the fix, the rationale, and when it was written. Imperative prohibitions silently conflict when underlying behavior changes; context-rich descriptions let a future agent (or a smarter model) assess whether the guidance still applies. Prefer *problem + mechanism + rationale + date* over bare directives. The same principle applies to decisions, preferences, and architectural choices: capture WHY, not just WHAT."
**Why removed:** This content was NOT deleted — it was absorbed into the elevated "Chesterton's Fence — The Documentation Principle" section, which now states the same principle more prominently and with more context. The standalone paragraph was a forward reference to the debugging section; now the principle leads the entire Process Design section and the debugging format follows from it.

---

## What Was Considered But Not Done

### Claude Desktop deprecation
The task mentioned "deprecate Claude Desktop-specific instructions." Currently claude.md has exactly one table entry pointing to `architecture/claude-desktop.md` — that's already minimal. No further thinning was done because there's nothing to thin. If Claude Desktop-specific guidance accumulates in the future, it should go in the architecture reference file, not in claude.md.

### Reordering existing sections
The current section order (Orientation → Core Rules → Multi-Surface → Data → Discovery → Tasks → Logging → Process Design → Reference) was kept because it follows a natural reading flow: where am I → what are the rules → how do I work → how do I build → reference material. No sections were reordered other than the new additions.

### Removing "redundant" content that overlaps with SOUL-v3
claude.md and SOUL-v3 have almost zero overlap. claude.md is purely operational; SOUL-v3 is character/philosophy. The only overlapping concept is "WHY > WHAT" — both documents reference it, but claude.md references it in the specific context of documentation format (Chesterton's Fence), while SOUL-v3 references it in the context of general communication. Both instances are needed.
