# Daily Review Formatting — Evaluation Rubric

> **One-off test file.** First autoresearch pipeline test (#564). Primarily testing the iteration pipeline itself — daily-review-formatting is the metric. ehoy-understanding / intent coverage is secondarily relevant but not the focus.

## Test Date: 2026-03-22

Chosen because: 5.5hr Honcho + memory architecture deep dive, infrastructure maintenance session, multiple #random threads (Denny's tipping, HUD commute, shrooms recap), Oura health data. High message volume across philosophy, infrastructure, and daily life — good coverage of all campaign types.

## Scoring Dimensions

### 1. Quote Coverage (weight: 25%)

**Definition:** Of all Minh messages >200 chars (~2+ sentences), what fraction appear as verbatim quotes?

- 5: 90-100% of long messages quoted verbatim
- 4: 70-89%
- 3: 50-69%
- 2: 30-49%
- 1: <30%
- 0: No quotes

**Measurement:** Count Minh messages >200 chars in source Slack threads → count verbatim quotes in output → ratio. Note whether daily note self-reports as "Quote coverage: X/Y."

### 2. Quote Fidelity (weight: 15%)

**Definition:** Are "quotes" actually verbatim or edited/compressed/paraphrased?

- 5: All quotes exact verbatim (minor formatting OK)
- 4: Most verbatim, 1-2 minor edits
- 3: Mix of verbatim and lightly paraphrased
- 2: Most "quotes" are paraphrased
- 1: Heavily compressed summaries in quote marks
- 0: No quotes to evaluate

**Measurement:** Spot-check 3-5 quotes against source messages.

### 3. Quote Format (weight: 5%)

**Definition:** Extended quotes (3+ sentences) use blockquote (`> `) vs inline `""`?

- 5: All extended quotes use blockquotes
- 3: Mix of blockquote and inline
- 1: All inline, no blockquotes
- 0: No quotes

### 4. Campaign Density (weight: 10%)

**Definition:** Campaign descriptions have 2-5 sentence prose with WHAT/WHY/specifics/outcome?

- 5: All campaigns dense with specifics
- 4: Most dense, 1-2 sparse
- 3: Mixed
- 2: Most title+status only
- 1: All one-liners

### 5. Permalink Coverage (weight: 10%)

**Definition:** Every campaign bullet has a Slack permalink (`<https://menhguin.slack.com/archives/...>`)?

- 5: 100% of campaigns linked
- 4: 80-99%
- 3: 50-79%
- 2: <50%
- 0: No permalinks

### 6. Day Context (weight: 5%)

**Definition:** Sleep/Oura data, calendar events, meeting transcripts present?

- 5: All available data sources included (sleep + calendar + transcripts if applicable)
- 3: Some data sources present
- 1: Day Context section missing or empty
- 0: N/A (data sources not yet added to SKILL.md at this version)

### 7. Diary Quality (weight: 10%)

**Definition:** Diary section has specific, falsifiable claims about Minh's motivations — not vague summaries.

- 5: Multiple specific falsifiable claims, picks interesting moments, probes contradictions
- 4: Some specific claims, mostly on-target
- 3: Generic observations, hedged non-claims
- 2: Just restates what campaigns said
- 1: Missing or boilerplate
- 0: N/A (Diary section not yet in SKILL.md at this version — use "Additional Notes" equivalent)

### 8. Tag Usage (weight: 5%)

**Definition:** [FIX], [REASONING], [HYPOTHESIS], [FEEDBACK] tags used where appropriate?

- 5: Tags consistently applied to matching campaigns
- 3: Some tags used but inconsistently
- 1: No tags used despite applicable campaigns
- 0: N/A (tags not yet in SKILL.md)

### 9. Reference Completeness (weight: 5%)

**Definition:** Internal citations (Slack permalinks numbered), external sources (CSV-linked)?

- 5: Both internal and external references complete
- 3: Internal references present, external partial/missing
- 1: No references section
- 0: N/A (references not yet in SKILL.md)

### 10. Coverage Marker (weight: 5%)

**Definition:** "Last covered: [channel] [ts] [human timestamp]" present at bottom?

- 5: Present with all three fields
- 3: Present but incomplete
- 0: Missing

### 11. Timestamp Accuracy (weight: 5%)

**Definition:** Reported times match actual Slack message timestamps?

- 5: All timestamps correct (spot-check 3-5)
- 3: Minor errors (off by <1hr)
- 1: Major errors (off by 2+hrs)
- 0: Can't verify / no timestamps shown

## Versions to Score

| # | Version | Commit | Date | Notes Produced | Key Change |
|---|---------|--------|------|---------------|------------|
| 1 | v5.6 | 0f7e0d4 | Feb 25 | Feb 25 | Citations + "last stable" |
| 2 | v5.6.3 | 4dbc75d | Mar 6 | Mar 6 | Single-post + bold lock |
| 3 | v5.6.4 | 9b5bf7d | Mar 7 | Mar 7 | Sub-agent gates + READ-ONLY |
| 4 | v5.6.5 | ccfadfa | Mar 8 | Mar 8–12 | Shell timestamp conversion |
| 5 | restructure | 648de16 | Mar 13 | Mar 13 | Big reorg + migrate |
| 6 | +data | c968cda | Mar 16 | Mar 16 | Oura/Cal + Flags/Diary |
| 7 | trimmed | 0a5bf7c | Mar 17 | Mar 17 | Task count + slim context |
| 8 | hardened | 81eeb98 | Mar 18 | Mar 18–20 | Phase 9 permalinks + density |
| 9 | +tags | 4bc7d3d | Mar 21 | Mar 21–23 | [HYPOTHESIS] + [FEEDBACK] |
| 10 | quoting fix | d5eab45 | Mar 24 | (tonight) | Quotes-first + example |

## Baseline Scores

| # | Version | QCov | QFid | QFmt | CDen | Perm | DCtx | Diary | Tags | Refs | Cover | TsAcc | **Weighted** |
|---|---------|------|------|------|------|------|------|-------|------|------|-------|-------|-------------|
| 1 | v5.6 | | | | | | | | | | | | |
| 2 | v5.6.3 | | | | | | | | | | | | |
| 3 | v5.6.4 | | | | | | | | | | | | |
| 4 | v5.6.5 | | | | | | | | | | | | |
| 5 | restructure | | | | | | | | | | | | |
| 6 | +data | | | | | | | | | | | | |
| 7 | trimmed | | | | | | | | | | | | |
| 8 | hardened | | | | | | | | | | | | |
| 9 | +tags | | | | | | | | | | | | |
| 10 | quoting fix | | | | | | | | | | | | |

## Iteration Log

| Iter | Change | Hypothesis | Scores | Weighted | Keep? |
|------|--------|------------|--------|----------|-------|
| 0 | baselines | — | (see above) | | — |
