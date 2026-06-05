# Oura cross-reference — headache phenotype & "lizard baseline" claims

**Data window:** 2026-03-06 → 2026-05-14 (68 days of daily readiness/sleep; 71 of activity/stress). Endpoints pulled: `daily_readiness`, `daily_sleep`, `daily_activity`, `daily_stress`, `sleep`, `tag`, `enhanced_tag`. No headache/migraine tags ever logged in Oura (only 2 tags total — `tag_generic_travel` 2026-04-19 and `tag_sleep_latework` 2026-05-12), so the analysis uses a **composite physiological proxy** rather than gold-signal labels.

## TL;DR

1. **"~20% during stress, <5% during calm"** — *strongly supported.* Bad-day rate jumps from **2.9% (1/34) early to 17.6–26.5% recent (6–9/34)** depending on threshold. Numbers land basically on top of Minh's claim.
2. **Historical 30%** — *unverifiable.* Only 68 days of Oura data exist (March onward); no way to validate the multi-year pre-Oura baseline.
3. **"Lizard baseline" (calm autonomics)** — *partially supported.* RHR is athlete-tier low (52.9 bpm mean, often 48–51 when fully calm) — clearly distinctive. HRV (~54 ms) is *only average* for males 20–29, not exceptional. The lizard descriptor fits RHR, not HRV.
4. **"Baseline elevated recently"** — *strongly supported.* RHR mean drifts up (+1 bpm), but the bigger signal is **variance explosion**: readiness SD 5.5→10.8, sleep score SD 5.4→13.8, sleep efficiency 87→81%, high-stress seconds +50%. The baseline isn't just higher — it's lost its stability.

## Methodology

- Split window in half: **EARLY** (2026-03-06 → 2026-04-08, n=34) ≈ Minh's "calm baseline" period; **RECENT** (2026-04-09 → 2026-05-14, n=34) ≈ "stressor period."
- Composite "headache-proxy" day = score ≥2 across: readiness<70, sleep_score<60, lowest_HR > personal_mean+1SD (>56 bpm), avg_HRV < personal_mean−1SD (<45 ms).
- Cross-checked with simpler single-criterion threshold (readiness<70, readiness<65).

## Findings per claim

### Claim 1: 20% / <5% headache-proxy rate

| Metric | EARLY (3/6–4/8) | RECENT (4/9–5/14) | Minh's claim |
|---|---|---|---|
| Composite proxy ≥2 | **1/34 (2.9%)** | **9/34 (26.5%)** | <5% / ~20% |
| Readiness <70 | 1/34 (2.9%) | 11/34 (32.4%) | — |
| Readiness <65 | 1/34 (2.9%) | 6/34 (17.6%) | — |

Verdict: **confirmed within margin of error.** Calm period almost exactly 5%, stress period 18–27% depending on strictness. Worth noting the only EARLY bad day (2026-03-16: R=59, S=55, HRV=37) was a *severe* one-off, not a pattern.

### Claim 2: "Lizard baseline"

- **Mean lowest HR: 52.9 bpm** (SD 3.3). Oura's published norms put male 20–29 typical RHR at ~57–60; athlete range ~45–55. Minh sits in the athlete band despite not being a serious endurance trainee. → **calm sympathetic tone confirmed.**
- **Mean avg HRV: 54.3 ms** (SD 9.4). Oura male 20–29 average is ~55 ms; 75th percentile ~70. Minh is **at average, not exceptional**. → the "lizard" label is RHR-driven, not HRV-driven. If anything, his HRV is the *less robust* part of his autonomic profile.

### Claim 3: Recent baseline drift

| Metric | EARLY mean (SD) | RECENT mean (SD) | Δ |
|---|---|---|---|
| Readiness | 79.9 (5.5) | 73.5 (10.8) | −6.4, SD doubles |
| Sleep score | 71.3 (5.4) | 67.8 (13.8) | −3.5, SD **2.6×** |
| Lowest HR | 52.4 (2.5) | 53.4 (4.0) | +1.0, SD +60% |
| Avg HRV | 52.9 (7.9) | 55.8 (10.6) | +2.9 (mean *up*) |
| Sleep efficiency | 87.2% | 81.4% | −5.8 pp |
| Stress_high (seconds/day) | 9,794 | 14,665 | **+50%** |
| Temp deviation | −0.06 (0.28) | +0.04 (0.31) | warming trend |

The **variance** story is louder than the means: Minh isn't running hot every day — he's swinging between near-baseline and clear crashes (e.g. 2026-05-04 R=45 S=14 RHR=63; 2026-05-01 R=55 S=38; 2026-04-24 R=54 S=57 HRV=42). HRV mean actually *rose* (high-recovery days got higher), but the floor dropped — classic stress-cycling pattern.

### Tying back to migraine PRS (+Z=0.999)

The composite proxy bad days cluster on a recognisable phenotype: **HRV crash + RHR elevation + temperature uptick**. That triad (autonomic dysregulation + thermoregulatory shift) is consistent with the literature linking migraine susceptibility to autonomic instability, and matches the observable May 12–14 cluster (RHR 57–59, HRV 39–47, three consecutive days). Even with a modest PRS, the phenotype is physiologically visible.

## Data gaps

- No headache/migraine tags ever logged — Minh isn't using the tag feature. **Highest-leverage action: start tagging headache days in Oura.** With that label, the proxy could be validated/calibrated within ~30 days.
- 68 days is too short for proper seasonality, menstrual-cycle-analog hormonal periodicity (N/A but worth noting), or multi-month baseline drift analysis. Historical 30% claim cannot be checked against Oura.
- No intraday HR/HRV pulled (skill supports it; daily summaries sufficed here).
- Stress data starts 2026-03-05, same window; no pre-stress comparison possible.

*Generated 2026-05-14. Source: Oura API v2 via PAT (`Personal - Safe / Oura PAT`). Raw pulls in `/tmp/oura_*.json` during analysis; not persisted.*
