# Baseline Scores — Daily Review Formatting

Scored 2026-03-24 by Carnie. Each daily note scored against the 11-dimension rubric.

## Raw Metrics (Automated Count)

```
VERSION       DATE        SIZE    BQ   LQ100  LQ40  PERMA  CAMPS  QTCOV  DCTX  DIARY  FIX/REAS/HYP/FB  REFS  COVER
v5.6          2026-02-25  25.9K   16    19     22    12      0     ✅      0     0     1/1/0/0           4     ✅
v5.6.3        2026-03-06  25.4K    0    11     16    20      0     ❌      0     0     1/4/0/0           3     ✅
v5.6.4        2026-03-07  23.0K    0    21     23     9      0     ❌      0     0     1/3/0/0           3     ✅
v5.6.5        2026-03-08  16.6K    8    10     11     8      0     ❌      0     0     2/0/0/0           3     ✅
restructure   2026-03-13  17.8K    0     9     17    20      0     ❌      0     0     2/3/0/0           3     ✅
+data         2026-03-16  23.9K    0    10     20    16      8     ❌      ✅    ✅    1/3/0/0           3     ✅
trimmed       2026-03-17   4.9K    0     1      3     0      0     ❌      ✅    ✅    0/0/0/0           0     ❌
hardened      2026-03-18  21.5K    0     7     13    10      0     ❌      ✅    ✅    2/2/0/0           3     ✅
+tags         2026-03-22  18.2K    0     5      5    12      6     ❌      ✅    ✅    0/1/0/0           3     ✅
quoting fix   (pending)    —       —     —      —     —      —      —      —     —     —                 —     —
```

## Scored Dimensions (0-5 scale, "-" = N/A for that version)

| # | Version | QCov | QFid | QFmt | CDen | Perm | DCtx | Diary | Tags | Refs | Cover | TsAcc | **Weighted** |
|---|---------|------|------|------|------|------|------|-------|------|------|-------|-------|-------------|
| 1 | v5.6 | 5 | 5 | 5 | 5 | 4 | - | - | 3 | 4 | 5 | 4 | **4.63** |
| 2 | v5.6.3 | 3 | 3 | 1 | 4 | 5 | - | - | 4 | 4 | 5 | 4 | **3.53** |
| 3 | v5.6.4 | 4 | 4 | 1 | 4 | 3 | - | - | 4 | 4 | 5 | 4 | **3.60** |
| 4 | v5.6.5 | 3 | 4 | 4 | 3 | 3 | - | - | 3 | 4 | 5 | 5 | **3.53** |
| 5 | restructure | 2 | 3 | 1 | 4 | 5 | - | - | 4 | 4 | 5 | 4 | **3.20** |
| 6 | +data | 2 | 3 | 1 | 4 | 4 | 3 | 3 | 3 | 4 | 5 | 4 | **3.05** |
| 7 | trimmed | 0 | 1 | 0 | 1 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | **0.45** |
| 8 | hardened | 2 | 3 | 1 | 4 | 3 | 3 | 3 | 3 | 4 | 5 | 4 | **2.90** |
| 9 | +tags | 1 | 2 | 1 | 4 | 4 | 4 | 3 | 2 | 4 | 5 | 4 | **2.75** |
| 10 | quoting fix | — | — | — | — | — | — | — | — | — | — | — | *pending* |

## Scoring Notes

### v5.6 (Feb 25) — 4.63 ★★★★★
Peak performance. 16 blockquotes, 19 long quotes, self-reported "11/11 long messages captured." Dense prose campaigns with extended Minh quotes woven through narrative. Only weakness: Day Context and Diary didn't exist yet (N/A). This is the exemplar.

### v5.6.3 (Mar 6) — 3.53 ★★★½
Blockquotes dropped to 0 — first version without them. Inline quotes still decent (11). Permalink coverage excellent (20 links). Campaign density good. Bold format enforced. Tags used well (4 [REASONING]). Quote fidelity mixed — some "quotes" read more like paraphrases.

### v5.6.4 (Mar 7) — 3.60 ★★★½
Best inline quote count (21) of any note — lots of Minh's design thinking captured in quotes about ehoy architecture and Hermes comparison. But still 0 blockquotes. Sub-agent gates working (no pipeline errors). Permalink count dropped to 9 vs 20 on Mar 6.

### v5.6.5 (Mar 8) — 3.53 ★★★½
Blockquotes partially restored (8) — the only post-v5.6 note with blockquotes. Timestamp fix working (5/5 accuracy). But lower overall quote volume (10 long quotes). Lighter activity day explains smaller note.

### restructure (Mar 13) — 3.20 ★★★
The inflection point. Quote coverage drops, blockquotes gone. But permalink coverage excellent (20), campaign density good, tags well-applied (2 [FIX] + 3 [REASONING]). The restructure improved structural compliance while degrading voice preservation.

### +data (Mar 16) — 3.05 ★★★
First note with Day Context (sleep data) and Diary section. New capabilities pull the score up, but quoting continues to degrade (10 long quotes, 0 blockquotes). Campaign format now uses bullet-linked permalinks (8 camps). Tags present but inconsistent.

### trimmed (Mar 17) — 0.45 ★
Catastrophic failure. Only 4.9KB — the 165K token crash day. Almost no content survived. 1 long quote, 0 blockquotes, 0 permalinks, no references, no coverage marker. This is the floor.

### hardened (Mar 18) — 2.90 ★★★
Recovery after the Mar 17 crash. Phase 9 hardening shows (permalinks back, density OK). But quoting still degraded (7 long quotes, 0 blockquotes). Diary section present but generic. Tags applied correctly (2 [FIX] + 2 [REASONING]).

### +tags (Mar 22) — 2.75 ★★★
High-activity day (5.5hr Honcho session) but lowest quote count (5 long quotes). No [HYPOTHESIS] or [FEEDBACK] tags used despite being available. Day Context improved (4/5 — sleep data present, well-formatted). Campaign density good. But the Honcho architecture deep dive — the most quotable session of the month — got almost entirely paraphrased.

## Analysis

### Regression Curve

```
v5.6 ████████████████████████████████████████████████ 4.63
v5.6.4 ███████████████████████████████████████       3.60
v5.6.3 ████████████████████████████████████          3.53
v5.6.5 ████████████████████████████████████          3.53
restr  ██████████████████████████████████            3.20
+data  ██████████████████████████████                3.05
harden ████████████████████████████                  2.90
+tags  ██████████████████████████                    2.75
trimmed ████                                         0.45
```

### Biggest Drops by Dimension

| Dimension | v5.6 | +tags (latest) | Delta | When it broke |
|-----------|------|----------------|-------|--------------|
| Quote Coverage | 5 | 1 | **-4** | Gradual, accelerated at restructure |
| Quote Format | 5 | 1 | **-4** | v5.6.3 (Mar 6) — never recovered |
| Quote Fidelity | 5 | 2 | **-3** | Gradual degradation |
| Campaign Density | 5 | 4 | -1 | Minor, held steady |
| Permalink Coverage | 4 | 4 | 0 | Stable (hardened at Mar 18) |

### Improvements After Mar 13

| Dimension | v5.6 | +tags | Change |
|-----------|------|-------|--------|
| Day Context | N/A | 4 | **New capability** (Mar 16) |
| Diary | N/A | 3 | **New capability** (Mar 16) |
| Tags | 3 | 2 | Slight regression (tags available but underused) |
| Permalink Coverage | 4 | 4 | Stable (hardened well) |
| Timestamp Accuracy | 4 | 4 | Stable (shell conversion fixed it) |

### Root Cause Summary

The core trade-off: post-restructure versions gained **structural features** (Day Context, Diary, better permalinks, tags) but lost **voice preservation** (quotes, blockquotes, coverage verification). The SKILL.md grew from 27KB to 42KB adding these features, and quoting instructions — while word-for-word identical — became proportionally less prominent. The Mar 24 quoting fix targets this directly.
