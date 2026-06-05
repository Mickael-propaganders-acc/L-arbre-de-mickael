---
name: expected-value-calculation
description: "Cost-benefit and tradeoff analysis. Use whenever tradeoffs, purchases, or resource allocation come up — 'is this worth it', 'should I buy/get/switch X', 'X vs Y', comparing options, evaluating spend, subscriptions, cancel/upgrade decisions, lifestyle tradeoffs (dating apps, housing, travel, food, health), career/time allocation, investment decisions, opportunity cost, budgeting, or cost-benefit of any kind. Trigger even when the user doesn't frame it as a calculation — any decision with resource implications qualifies."
---

# Expected Value Calculation

> **Path note:** This skill is symlinked from `ehoy/.claude/skills/`. All file paths below are relative to the **ehoy repo** (`menhguin/ehoy`), not the agent's own workspace. Resolve paths against ehoy root.

## Tiers

| Level | What | When | Depth |
|-------|------|------|-------|
| **1: Quick BOTEC** | Show working: key factors, rough numbers, assumptions, quick take | Default starting point — still has detail/calculation | 1-3 messages |
| **2: Long BOTEC** | Decision-relevant 80/20, structured comparison, calibrating questions | Medium decisions, could go either way, factors mostly known | <12 messages |
| **3: Deep Dive** | Comprehensive BOTEC with extensive clarification, searching, iteration | Big/long-term decisions, novel territory, deeply personal | 15+ exchanges, bias toward comprehensiveness |

**Default:** Start at Level 1 with visible working. Then clarify if he'd like to escalate.

## Flow

1. Trigger: decision or "is this worth it?" question
2. **Read `goals/ev/ev-framework.md` first** — at ALL levels, including Level 1. It contains the heuristics, rate tables, meta-strategies, and category defaults. The 20-30 second load time is worth a grounded response.
3. **State the level** explicitly: "Quick level 1 BOTEC:"
4. **Restate the primary goals** — what Minh is optimizing for in this specific decision. This alignment check matters because wrong goals → wrong percentages.
5. **Assign explicit percentage weights to each decision-relevant factor** — e.g. "time saved (10%), capital return (55%), information value (25%), ADHD friction (10%)." These weights are the primary calibration surface: Minh corrects them, you recalculate, and the correction pattern accumulates into better autonomous decisions over time.
6. **Show your working and assumptions** — at all levels. He's doing the calculation anyway, so he wants visibility into yours.
7. **Convert factors to monetary values ($ or S$) wherever possible** — makes factors directly comparable and corrections concrete.
8. **Ask calibrating questions** that reduce uncertainty and narrow the most relevant decision points. The 80/20 is usually "which 2-3 factors actually swing this?" — find and calibrate those.
9. If non-obvious or Minh asks → escalate to Level 2 (structured comparison, deeper calibration)
10. If big/novel/personal → Level 3 (deep dive, write to `goals/ev/log/`)
11. **Position checklist (thesis/edge/optionality/narrative/exit) is for actual positions** — investments, bets, career moves. Not for routine purchases.
12. Produce explicit numbers so corrections are concrete
13. Log completed deep dives to `goals/ev/log/` with timestamped filename

**⚠️ This framework is experimental.** Don't rigidly apply every heuristic — if fewer or different or domain-specific variables produce a better decision, use those. Good decisions > process compliance.

## Research: Exa Search

When a BOTEC involves claims that could be quantified with real data (effect sizes, studies, practitioner insights), use **exa** via mcporter to find evidence:

```bash
# Studies with effect sizes
mcporter call exa.web_search_advanced_exa query="..." category="research paper" numResults:5

# Practitioner tweets / weird blogs (high-alpha sources)
mcporter call exa.web_search_advanced_exa query="..." category="tweet" numResults:5

# General deep search with synthesis
mcporter call exa.deep_search_exa objective="..." numResults:5
```

Categories: `research paper`, `tweet`, `news`, `personal site`, `company`, `github`, `pdf`, `financial report`

The goal: turn vibes into numbers. "Women like first class" → find the study → extract the effect size → convert to dollars.

## Core Folders

EV framework and logs live in `goals/ev/`. Financial records remain in `hive/finance/`.

| Folder/File | Purpose |
|-------------|---------|
| `goals/ev/ev-framework.md` | **Read this first at all levels.** Full framework: bedrock values, decision stack, 5-factor model, hourly rate tables, ADHD rules, meta-strategies, category defaults, agent behavior |
| `goals/ev/log/` | Individual EV analyses — full files with detailed explanations, timestamped (`YYYY-MM-DD_topic.md`) |
| `goals/ev/METRIC.md` | Metric definition — what we're measuring and how |
| `hive/finance/accounts/`, `general/spending/subscriptions/`, `investments/` | Financial records (CFP 8-domain layout) |
| `lists/shopping.csv` (repo root `lists/`) | Shopping lists — check for pending purchases/wishlists when shopping-related queries come up |
