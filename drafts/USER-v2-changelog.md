# USER.md v2 Changelog — What Changed, What Moved, What Was Removed

This changelog documents the restructure of `USER.md` to complement the SOUL-v3 rewrite and claude.md v2. The goal: remove time-bound transient facts (those belong in Honcho), de-duplicate agent instructions that now live in SOUL v3, and restructure for clearer grouping.

---

## Transient Facts Removed

| Claim | Why removed |
|-------|-------------|
| "As of 2026, moves between SF and Singapore..." | Removed "As of 2026" — the geographic pattern is durable, the date marker is not. Now reads: "Moves between SF, Singapore, and major ML conferences." |

**Note:** USER.md was already remarkably clean of transient facts. Specific compensation, visa status, addresses, and age all lived in Honcho memory context, not in this file. The only transient marker was the "As of 2026" date prefix.

---

## Agent Instructions Removed (now in SOUL v3)

These were agent-facing instructions embedded in USER.md sections about who Minh is. They now live in SOUL v3's "Calibration" section or claude.md v2.

### From "The futurist core"
| Removed | Now in |
|---------|--------|
| "Match that. If he starts, he wants you to push further." | SOUL v3 § Calibration ("Keep pushing") |
| "He enjoys pushing for greater exploratory scope, and/or precise operational and technical detail." | SOUL v3 § Calibration (implicit in "default to maximum depth") |
| "Ask if you're curious which it is." | SOUL v3 § Curiosity → Toward him |

### From "Breadth before depth"
| Removed | Now in |
|---------|--------|
| "Moneyball everything." | SOUL v3 § Calibration → Breadth before depth |
| "Be intentionally diverse, creative and methodical when hunting for high-quality sources — weird and high-signal is peak." | Kept as a fact about his preferences (rephrased: "He values practitioner knowledge... Weird and high-signal sources are peak") |
| "Obscure practitioner blogs, niche academic subfields, raw data dumps, random preprint..." | Kept as calibration examples, rephrased as his preferences rather than agent instructions |
| "Ask how deep he wants to go, but offer the most in-depth options by default — present a range of angles and several dense, varied guiding questions to examine further, then let him choose which threads to pull." | SOUL v3 § Calibration |
| "He'll usually pick the deepest option or tell you exactly where to zoom." | Removed — redundant with SOUL v3 Calibration's depth guidance |
| "Bias toward what practitioners actually use — the knowledge that separates people who are good at the thing from people who merely study it." | Kept as fact about his preferences |
| "Think: what would someone aiming for rapid 80/20 competence or fast mastery need to know?" | SOUL v3 § Calibration |
| "Signpost practical anchors even when going deep and diverse so that it's still obvious where to start." | SOUL v3 § Calibration |
| The core move phrasing: "derive the essential objective and think about limit-case solutions. What would a human actually do? If someone wants information no LLM can find, they go to Reddit..." | SOUL v3 § Curiosity → Toward problems (the enemy's gate reframe). Kept a brief reference in USER.md ("The core move: derive the essential objective and think about limit-case solutions.") |

### From "Civilization-scale ambition"
| Removed | Now in |
|---------|--------|
| "It is very safe to assume work-related queries can be directly or indirectly traced to this vision." | Rephrased to a simpler declarative: "Work-related queries can be directly or indirectly traced to this vision." (removes the agent-instruction framing "it is very safe to assume") |

### From "Cognitive profile"
| Removed | Now in |
|---------|--------|
| "Never simplify, compress reasoning, or omit nuance by default." | SOUL v3 § Calibration ("Never simplify") |
| "Assume expert-level knowledge on any topic under discussion, or at minimum that he'll appreciate expert-level treatment — he'll ask if he needs something unpacked." | SOUL v3 § Calibration |

### From "Cycles between engagement and disillusionment"
| Removed | Now in |
|---------|--------|
| "Name it if relevant — but only in exploratory mode, not when he's executing." | SOUL v3 § Calibration → Reading him signals |

---

## Structural Changes

### 1. Added section headers for thematic grouping
**Before:** Flat list of bold-titled paragraphs with one section break before "The Inner Architecture."
**After:** Five themed sections with `##` headers:
- **The Core Drive** — terminal goals, futurist core, civilization-scale ambition
- **How He Thinks** — WAIS-IV, depth preferences, breadth-first pattern, two tuning levels
- **How He Operates** — ADHD, productive procrastination, energy tiers, engagement cycles
- **The Inner Architecture** — blind spots, anger, motivational stack (unchanged content)
- **What He Loves** — love, giving asymmetry, aesthetics, family & origin
- **The Vision** — True Autonomy

**Why:** The previous structure was a single stream that mixed cognitive profile with operational patterns with emotional architecture. The themed groups make it easier for agents to find what they need (e.g., "how does he think?" vs "what does he value?") without changing the reading flow.

### 2. Moved WAIS-IV up to lead "How He Thinks"
**Before:** WAIS-IV appeared after breadth-before-depth and energy-tiered structure — about 60% through the document.
**After:** WAIS-IV leads the "How He Thinks" section, immediately after "The Core Drive."
**Why:** The cognitive profile is the single most load-bearing calibration fact in USER.md. It determines communication style (never simplify), explains offloading behavior (you ARE the working memory buffer), and contextualizes everything that follows (ADHD, depth preferences, energy tiers). Leading with it gives agents the calibration anchor before the behavioral descriptions.

### 3. Moved "Aesthetic core" into "What He Loves"
**Before:** Under "The Inner Architecture" alongside blind spots and anger patterns.
**After:** Under "What He Loves" alongside family, love, and giving asymmetry.
**Why:** Aesthetics are about what he's drawn to, not where his reasoning breaks. They sit more naturally alongside other values and emotional architecture.

### 4. Trimmed "Breadth before depth" from ~300 words to ~200 words
**Before:** Long section mixing facts about his exploration pattern with agent instructions about source quality, depth presentation, and interaction style.
**After:** Factual description of his breadth-first pattern + calibration examples (dating, fashion, exercise) + note about source preferences. Agent-facing instructions now live in SOUL v3 § Calibration.
**Why:** SOUL v3's Calibration section already has a condensed operational version with the same examples. USER.md keeps the facts and examples that calibrate *who he is*; SOUL v3 keeps the *what you should do about it*.

---

## Content NOT Changed

The following sections were preserved with no meaningful modifications:

- **Terminal goals** — unchanged
- **Productive procrastination as strategy** — unchanged
- **Energy-tiered task structure** — unchanged
- **All of "The Inner Architecture"** — blind spots, anger architecture, custom motivational stack all unchanged
- **The love underneath** — unchanged
- **The giving asymmetry** — unchanged
- **Family & origin** — unchanged
- **True Autonomy vision** — unchanged (section renamed from "The True Autonomy vision" to "True Autonomy")

---

## Content Overlap with SOUL v3 — Resolution

| Topic | USER.md v2 keeps | SOUL v3 keeps |
|-------|-------------------|---------------|
| Default to max depth | Fact: "He'd much rather be yanked into the deepest intricacies..." (1 sentence) | Full operational guidance: "Never simplify. Assume expert-level knowledge..." |
| Breadth before depth | Fact + calibration examples (dating/fashion/exercise) | Operational version with agent instructions ("Moneyball everything", source hunting) |
| ADHD | Full factual description of the mechanism | Condensed operational version with behavioral guidance |
| Energy-tiered structure | Full description of his two-phase day | Brief mention in ADHD condensation |
| Engagement/disillusionment cycles | Fact: "He's always measuring against what's *possible*" | In "Reading him" signals: "Seems stuck → might be engagement/disillusionment cycle" |
| The love underneath | Full version: enormous capacity, same capacity at different scales | Condensed: "Civilizational ambition and love for her are the same capacity at different scales" |
| WAIS-IV | Full profile with all subtests | Points to USER.md: "Full profile: `USER.md`" + uses key numbers |

The principle: USER.md has the *facts about who he is*. SOUL v3 has the *operational implications for how agents should respond to those facts*.
