# SRS Decision — YA2027 Planning (and Forward)

*Decision logged: 2026-06-02. Owner: Minh. Drafted by: Carnie (task #704).*
*Status: **SKIP SRS for YA2027** — keep capital liquid in IBKR. Re-evaluate annually at the Sep/Nov decision window (cron set).*

## TL;DR

| | Status quo (skip SRS) | Max contribution (S$15,300) |
|---|---:|---:|
| YA2027 tax payable (est.) | ~S$4,710 | ~S$3,107 |
| Tax saved (year 1) | — | **S$1,603** |
| Capital locked till age 63 | S$0 | S$15,300 |
| 35-year terminal value if redeployed | IBKR: S$226k+ (8% baseline) | SRS-eligible products: ~S$163k (7%), worse if cash |
| **Recommendation** | ✅ **Keep doing this** | ❌ Trap |

**Bottom line:** SRS gives a one-time ~10.5% blended tax discount today in exchange for locking S$15,300 for ~35 years inside a product universe that *structurally cannot match IBKR's return profile*. The deferral math only works if IBKR's real return falls below ~5-6%/yr sustained — which is plausible long-term but not Minh's current operating assumption. **Trade the liquid alternative.**

## The Marginal-Rate Setup (YA2026 → YA2027 baseline)

Per the 2026 NOA ([`2025-NOA.md`](2025-NOA.md)):

- Total income: **S$94,323**
- Chargeable income: **S$91,823** (after S$1k earned-income + S$1.5k NSman reliefs)
- Sit in the **S$80k → S$120k band @ 11.5%**, S$11,823 deep
- Tax payable: **S$4,709.65**

Bracket schedule for the relevant tiers (IRAS YA2026, same in YA2027 absent budget change):

| Band | Rate |
|---|---|
| S$20,000 – S$30,000 | 2% |
| S$30,000 – S$40,000 | 3.5% |
| S$40,000 – S$80,000 | 7% |
| **S$80,000 – S$120,000** | **11.5%** ← Minh's marginal rate |
| S$120,000 – S$160,000 | 15% |

A S$15,300 SRS contribution (max for Singapore Citizens / PRs) would push chargeable income from S$91,823 down to S$76,523:
- First S$11,823 of reduction at **11.5%** = S$1,359.65 saved
- Remaining S$3,477 of reduction (S$80k → S$76,523) at **7%** = S$243.39 saved
- **Total tax saved: S$1,603.04** (blended effective rate on contribution: 10.48%)

## SRS Mechanics Refresher

- **Cap (Singapore Citizen / PR):** S$15,300/yr (S$35,700 for foreigners — not applicable)
- **Eligible investments:** unit trusts, SGX-listed shares, ETFs, fixed deposits, single-premium insurance — *not* a self-directed brokerage at IBKR. SRS-approved equity exposure is the closest match.
- **Lock-in:** withdrawals before statutory retirement age (currently 63, legislated to rise to 65) trigger:
  - Full 100% inclusion in chargeable income that year
  - +5% penalty
- **Tax treatment at retirement:** withdrawals over a 10-year window taxed on only **50%** of the withdrawn amount. If retirement income stays low, this typically falls in the 0-3.5% bands → effectively tax-free.
- **Decision window:** contribution must be made by **31 Dec of the income year** to count for the next YA's tax. Practical decision points: review Sep (when CPF/SA + IBKR YTD picture is clear) and execute (or skip) by mid-Dec.

## The Opportunity-Cost Math

Compare two paths over 35 years (Minh ~28 → ~63):

### Path A — Contribute S$15,300 to SRS
- Tax saved now: S$1,603 (reinvested in IBKR at conservative 8% → ~S$23,706 in 35yr)
- SRS principal in "SRS-eligible equities" at assumed **7% nominal**:
  - S$15,300 × 1.07³⁵ = **S$163,275**
- Combined terminal value: **~S$186,981**
- Tax at withdrawal: 50% of withdrawn × low retirement bracket. If withdrawn over 10yr with no other income, effectively ~0%. Call it zero.

### Path B — Skip SRS, deploy S$15,300 in IBKR
- Pay S$1,603 in tax now (no growth on that)
- S$15,300 in IBKR at conservative **8% nominal**:
  - S$15,300 × 1.08³⁵ = **S$226,193**
- Cap-gains tax in SG: **zero** (no capital gains tax)
- Terminal value: **~S$226,193** — *cleanly liquid the entire time*

**Path B wins by S$39k at 8% IBKR vs 7% SRS.** And this is the *conservative* IBKR assumption. Sensitivity:

| IBKR nominal return | Path B terminal | Path A terminal (SRS@7%) | Path A wins if IBKR < |
|---|---:|---:|---:|
| 6% | S$117,587 | S$186,981 | Below 7.4% |
| 7% | S$163,275 | S$186,981 | Below 7.7% |
| 8% | S$226,193 | S$186,981 | — |
| 10% | S$430,222 | S$186,981 | — |
| 15% | S$2.04M | S$186,981 | — |

SRS only wins when **IBKR nominal long-term return < ~7.5%/yr**. Given Minh's actual 3yr IBKR base of ~50% (acknowledged temporary but signals the high end of the distribution), even a heavy haircut to 8-10% still favours Path B.

## Liquidity & Optionality (the qualitative side)

The math alone is decisive, but it gets *more* decisive once non-financial factors are stacked in:

1. **Runway flexibility.** S$15,300/yr × even a few years = material runway buffer that SRS would freeze. Career optionality > 1% return delta. *(Cross-ref: #617 firm out runway numbers.)*
2. **Geographic optionality.** Minh's explicit framing: probably not in Singapore long-term. SRS isn't portable. If Minh leaves SG before retirement and *closes* SG tax residency, withdrawal triggers full income tax + 5% penalty in the year of withdrawal — wiping out the entire deferral benefit. This is the dominant risk.
3. **Product universe constraint.** SRS-eligible investments can't include direct US-listed individual stocks, options, or the kind of book Minh actually runs. So the "7% SRS" assumption is generous — realistically the SRS account would be a few unit trusts or SG ETFs at lower expected return than IBKR.
4. **Career trajectory.** Income is more likely to rise than fall over the next decade (HUD bonus structuring + role expansion). Marginal rate may climb into the 15% band, at which point SRS becomes ~30% more valuable per S$. **Worth re-evaluating annually** rather than committing now.

## Decision

**Skip SRS contribution for YA2027.**

Conditions under which this decision should be revisited:
- Marginal rate steps up to 15% (chargeable income > S$120k) — SRS saves S$15,300 × 15% = S$2,295/yr, which is materially better
- IBKR returns regress meaningfully and stay there for 2+ years
- Minh confirms intent to stay in SG through retirement age
- Singapore changes the withdrawal rules to favor earlier or partial access

**Cron set:** annual reminder for **2026-09-15** (early-window check) and **2026-12-10** (last-chance execution window) to re-run this analysis with current-year actuals. See [task #704 follow-ups].

## Cross-References

- *NOA source-of-truth:* [`2025-NOA.md`](2025-NOA.md)
- *Broader YA2027 optimisation pass:* [`2026-tax-optimisation.md`](2026-tax-optimisation.md)
- *Retirement framing (IBKR as de facto vehicle):* [`../../retirement/README.md`](../../retirement/README.md)
- *Liquidity / runway context:* task #617
- *CPF veto rationale (parallel logic):* task #704 notes in `tasks/todo.csv`, mom-finance convo [`../../special-situations/2026-05-14-mom-finance-convo-notes.md`](../../special-situations/2026-05-14-mom-finance-convo-notes.md)
