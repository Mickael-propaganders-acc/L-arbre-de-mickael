# INTC Dec 18 2026 $40C — undersizing postmortem

**Date:** 2026-05-22
**Trigger:** Slack #investing thread after BAND LEAP postmortem. Minh: "i did originally swing intel calls, but i was actually not aware the IV setup was so unusually good so I undersized (i partially noticed that i could get a lot of intel exposure for very cheap, but i did not rly press this advantage)".
**Companion to:** `2026-05-22-band-leaps-postmortem.md` — same family of mistake (cheap-IV setup not weighted explicitly in sizing).
**Sources:** IBKR snapshots `ehoy-data/raw/ibkr/snapshots/portfolio-2026-{04-05,05-10,05-22}-*.md`; May 10 retrospective thread in Honcho; current yfinance chain.

## The actual trade (and the position rotation Minh clarified)

**Original sizing (pre-rotation):** *~33% of portfolio in INTC shares*, sized in *before* the Q3 2025 earnings (entry around late-Oct 2025, when INTC was $35-40). Receipts: tweet [@menhguin 2025-11-01](https://x.com/menhguin/status/1984549152009961700) — *"1/3 my portfolio intel rn (sized in before earnings), WE BALLING"*, replying to the Wei-Jen Lo / TSMC-N2-poach news the day prior.

**Post-rotation (current):** 3× INTC Dec 18 2026 $40 CALL.
- Cost basis: ~$11.57/contract = $3,470 premium
- Status May 22 2026: mark $79.61, MV $23,882, unrealized **+$20,411 (~6.9x on premium)**
- *Notional* (3 contracts × 100 × $40 strike ≈ $12k notional, delta-adjusted ~$22k of INTC exposure) — sized to roughly equal the prior share exposure he gave up. Currently ~5% of portfolio.
- 1 share INTC also held at $37.78 cost basis (rounding leftovers).

**The rotation was deliberate, not a fumble.** Minh swapped 33% portfolio in *shares* down to ~5% portfolio in *calls*, preserving notional INTC exposure while freeing 28% of book for other positions. This is the productive-procrastination/order-of-operations move applied to portfolio construction: deploy size *until* you find the better use of capital, then rotate to a leverage instrument that preserves the thesis exposure at lower capital lock-up.

**His stated sizing principle:** "i didnt rly like having >10-20% of my portfolio in a single long call position although now that my size is bigger i can kinda afford it more" — i.e. 33% in *shares* was acceptable because shares survive vol crush; 33% in *calls* would have been too risky because options can go to zero. Calls had a tighter risk-of-ruin ceiling than shares.

**So the "undersized" framing is more specific than it first looked.** The undersizing wasn't "didn't believe enough" — he had 33% conviction-weight at peak. The undersizing was about *the options leg specifically*: when he rotated from shares to calls, he picked the call sizing for total-portfolio risk-of-ruin reasons (don't let any single options position exceed 10-20%), not for IV-richness reasons. *Today, with a bigger book, the cap on "single long call position" expands proportionally, so this would size differently.*

## INTC spot trajectory (the rocket)

| Date | INTC spot | Driver |
|---|---|---|
| May 2025 | $19.98 | bottom of the trough |
| Jul 2025 | $22.85 | sideways |
| Sep 2025 | $24.35 | sideways |
| **Nov 2025** | **$39.99** | **first re-rate: foundry + AI-PC news → +60% in 8 weeks** |
| Jan 2026 | $39.38 | consolidation |
| Apr 2026 | $50.38 | second leg up |
| May 22 2026 | $118.50 | **moonshot leg: +135% from $50 in 6 weeks** |

That's the +463% in 12 months that the May 10 retrospective referenced. From Nov 2025 entry to today: ~3.0x on stock, ~6.9x on the calls.

## Where the "I undersized" framing applies

**Conviction was right:** 33% in INTC shares pre-earnings was a high-conviction bet, properly weighted.

**Rotation was right:** Swapping shares for calls to free capital while preserving notional exposure was correct portfolio engineering.

**What was undersized was the *cheap-IV adder*.** When you rotated 33% of shares → ~5% in calls, the calls *should* have been a bit bigger than that — because the IV setup gave you free convexity on top of the shares-equivalent notional. The shares gave you directional exposure; the calls give you directional exposure + IV expansion + gamma. The IV-expansion + gamma legs were extra free juice that didn't get priced into the sizing.

**Was the *IV setup* the missed edge?**

*Yes, in the structural sense:*
- INTC IV30 was 45-55% range when you entered (Q4 2025). That's normal-high for INTC absolute but **moderate relative to what the stock actually delivered** (realized vol was probably 80-100%+ on the moonshot legs).
- Dec 18 2026 expiry = ~13 months of life at entry. Plenty of theta runway.
- $40 strike was slightly OTM (when INTC was $35-40 area) — the "deep enough OTM that vol expansion compounds nicely" zone.

*And the cheap-IV recognition was implicit, not explicit:*
- You did notice it ("i partially noticed that i could get a lot of intel exposure for very cheap"). The intuition fired.
- But the intuition didn't translate into "so the calls should be *bigger* than the notional-equivalent of the share position I'm rotating from". That's the framework gap.
- The right sizing on the rotation might have been: shares → calls at *notional > the share position*, because the IV cheapness was effectively a discount coupon on extra exposure. Maybe 5-6 contracts instead of 3, capturing the free IV adder.

## The decision tree to formalize

When rotating a high-conviction share position into options for capital efficiency, the right sizing of the options leg isn't "the same notional as the shares I'm giving up." It's *notional adjusted for the free IV / gamma adder*.

Decision steps:
1. Identify share-equivalent notional exposure you want to preserve (delta × contracts × 100 × spot ≈ original share value)
2. Check IV regime: is IV cheap, normal, or rich relative to realized vol of the underlying and to the option's own history?
3. If IV is *cheap* (bottom 30%ile of own history, lower than realized vol), upsize the option position above notional-equivalent — typical adjustment 1.3-1.8x notional, to capture the free IV-expansion adder
4. Apply the standard risk-of-ruin cap (here: "no single long call position >10-20% of portfolio") as a *separate* check

For INTC late-Oct 2025: notional-equivalent rotation was 3 contracts. IV-adjusted sizing might have been 5-6 contracts (~$5.8-7k premium, still ~3-4% of portfolio — well below your 10-20% cap). At 5.5x sizing (~5 contracts), current PnL would have been **~+$37k instead of +$20k**. Smaller delta than I initially extrapolated, but the *structural lesson* still holds: the cheap-IV recognition should add to size, not just inform the trade choice.

## Connection to BAND postmortem

Both BAND and INTC fit the same template:
1. Derated, left-for-dead
2. Identifiable AI/agent angle (BAND: agentic voice; INTC: foundry + AI-PC)
3. Long-dated calls priced moderately, not stupidly cheap
4. Spot moonshot once thesis caught fire

The BAND lesson was *the entry price on the calls was even cheaper than I'd believe*. The INTC lesson is *I correctly identified all the signals but didn't translate conviction into size*. Same root cause: **no explicit framework for "this is a setup that deserves outsized sizing"**.

## Implications for task #00000692 (low-IV screen)

The screen output isn't enough on its own — it needs a **sizing framework** that:

1. **Flags conviction tier** — is this a "watch and learn" candidate, a "small spec" candidate, or a "press the advantage" candidate? Different sizings for each.
2. **Audits position size against thesis quality** — when a candidate hits 5+ of the structural template, the sizing should reflect that. If it doesn't, ask why.
3. **Tracks both outcome and counterfactual size** — after the trade resolves (win or lose), compute: "what if I'd sized at conviction tier?" The gap between actual and counterfactual is the decision-making lesson, separate from the trade outcome.
4. **Uses a "regret-symmetric" sizing principle** — at the point of entry, the regret if it 5x's at small size should equal the regret if it goes to zero at large size. If those aren't balanced, the size is wrong.

This is the part the existing investing workflow doesn't have. Citrini sub + low-IV screen + Citrindex tickers get you *candidates*. The sizing framework is what turns candidates into right-sized positions.

## TL;DR

- INTC trade is +6.9x on $3,470 premium = +$20,411 unrealized — but this is *after* a deliberate share→call rotation from a 33% pre-earnings share position
- The rotation was correctly motivated (free capital for other positions, preserve notional exposure via leverage). The undersizing was *not* on the original share thesis — that was 33%-weighted, fine. The undersizing was on the *call rotation* — should have been 5-6 contracts not 3, to capture the free IV adder above notional-equivalent
- The risk-of-ruin cap ("no single long call position >10-20% portfolio") was the binding constraint on the calls — the right size today (with a bigger book) would scale with that cap
- Lesson stacks with BAND: both setups had cheap-IV adders that weren't explicitly weighted in sizing
- Task #00000692 should produce *screen + sizing framework that explicitly weights IV cheapness as a sizing-adder + counterfactual tracking*

## Untested follow-ups

- Pull entry timestamp from IBKR executions (need TWS/Gateway live — Behemoth offline). Would pin down exact IV at entry vs. the Q4 2025 inference. Specifically: when in the Oct-Nov 2025 window did the *call rotation* happen vs. the share entry? The Nov 1 tweet shows shares were the original position.
- Same exercise on SNDK (10 shares @ $223.13 cost basis, current ~$700+ — +600% on shares, same setup family).
- Run the framework backward on every share→call rotation over the last 12 months: what was the IV regime at rotation, did the call sizing capture the IV adder above notional-equivalent? Pattern detection.
- Codify the risk-of-ruin cap as a function of portfolio size — "10-20% of portfolio" in dollar terms drifts upward as the book grows, and that drift should be tracked explicitly so the cap scales with capacity.
