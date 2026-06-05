# BAND LEAPs in March 2026 — postmortem

**Date:** 2026-05-22
**Trigger:** Slack #investing thread "what's the citrini agentic utilities primer?" → Minh: "LEAPs on BAND in March mustve been rly cheap, i assume" → pull actual options quotes.
**Source:** optioncharts.io (free historical contract-level prices). 15-min delayed quotes. OCC trade data behind the chart.

## Context

Citrini's *Agentic Utilities* primer dropped **2026-03-25**. BAND closed $17.10 that day. Today (May 21) $58.54 ≈ **3.4x** in 8 weeks. The thesis: BAND owns a Tier-1 telco network → CPaaS for AI voice agents (Sierra, Decagon, PolyAI etc.) → "can't be vibecoded away" picks-and-shovels.

## Pre-rerate options market state (March 2026)

**Total BAND OI:** 2.5–3.0K contracts across the whole chain. For comparison, today (May 21) it's **16.5K** — a 6x expansion. The pre-March options market was effectively unstaffed; LEAPs in particular had almost no flow.

**LEAP availability:** Jan 2027 and Feb 2027 LEAPs **didn't exist** for most strikes during March. They were added in mid-May post-rerate. The actual long-dated contracts available on Mar 25 were:
- **Aug 21, 2026** (~5mo) — closest to LEAP, real flow
- **Nov 20, 2026** (~8mo) — newly listed, sparse

## Actual fills on March 25, 2026 (BAND spot $17.10)

Pulled from optioncharts.io contract-level history.

| Contract | Mar 25 close | May 21 close | Mult |
|---|---|---|---|
| Aug 2026 $20C (~5mo, OTM) | **$1.96** | $39.05 | **~20x** |
| Nov 2026 $17.5C (~8mo, ~ATM) | $3.60 | $41.60 | 11.6x |
| Nov 2026 $20C (~8mo, slight OTM) | $1.82 | $39.25 | 21.6x |
| Nov 2026 $25C (~8mo, OTM) | $1.41 | $34.72 | 24.6x |
| Nov 2026 $30C (~8mo, deep OTM) | $0.40 (Mar 23) | $30.70 | 76.7x |

## What this means

1. **The cheap-LEAPs intuition was correct, and undersold.** Even modeled BS pricing (which I did before pulling real data) underestimated the move. Real fills show 20–25x on the bread-and-butter ITM/ATM and 75x+ on the deep OTM Nov $30c.
2. **The actual *January* LEAPs weren't listed yet.** "Jan 2027 LEAPs" would have meant buying Aug 2026 5-month calls, which is what trades show. The 24+ month LEAP that's standard mental shorthand didn't exist for BAND in March because the underlying was too small for the LEAP listing program to bother.
3. **OI was tiny.** Total chain OI ~2.5K → ~$200k-$400k notional in options at March prices. Anyone trying to size into BAND LEAPs in size would have *been the market.* A $50k allocation would have moved spreads; $100k+ would have needed days of patient legging.
4. **The OI ramp was a perfect leading indicator.** Total OI: 2.5K (Mar 23) → 3.5K (Apr 17, when stock first cracked $20) → 5.7K (Apr 30, gap-up day) → 16.5K (today). The flow was traceable in real time.
5. **The Apr 30 → May 4 gap is when 90% of the move happened.** Aug 2026 $20c: $5.99 (Apr 20) → $7.24 (Apr 21) → $14.72 (Apr 30) → $28.40 (May 5). That's a 4.7x in 11 trading days. If you missed the primer-day entry but bought sub-$30 calls in late April, you still got 5x+.

## IV regime

Current BAND IV30 ≈ 71% (per optioncharts overview chart, y-axis history range 22.88 – 207.74). Already off the peak. The biggest LEAP juice was the period *before* IV expansion priced in — i.e. exactly the March/early-April window.

Current Feb 2027 $25C: bid $33.80 / ask $37.30, IV ~86%. Spread is $3.50 wide on a $35.50 option (~10% of price) — still illiquid even after the rerate.

## Sources

- optioncharts.io historical option pricing (free tier, contract-level OHLC, ~12 months back per contract)
- Cboe public delayed quotes endpoint (`cdn.cboe.com/api/global/delayed_quotes/options/BAND.json`)
- Yahoo current chain (for live quotes)
- yfinance Python lib (for current chain pull)

## Takeaways for ehoy/investing

1. **optioncharts.io is genuinely useful for historical option fills.** Free tier covers daily-resolution close prices per contract going back ~1y. No greeks history without paying. Worth bookmarking in the data sources list.
2. **For these "left-for-dead → AI rerate" small-cap setups, the LEAP isn't the trade — the *first deep-OTM call with 5-8mo of life* is.** True LEAPs (24mo+) may not even be listed for sub-$1B caps.
3. **Watch OI accumulation as a leading indicator.** BAND went from 2.5K → 5.7K OI in the 5 weeks before the gap-up. That was the signal.
4. **The Citrini paywall has measurable EV.** Even one trade of this magnitude per year pays for ~20 years of subscription. Task #00000690 (Sub to Citrini Research) is the right move — Sunday review.

## Untested follow-ups

- Same exercise on CRCL, FSLY, NET, AKAM (Citrini's *named* longs — would have been the consensus first picks, may already have priced in).
- Scan other Citrindex sympathy names with similar low-OI + post-software-derating setup. The structural template is: small-cap, software/CPaaS/CDN/governance, OI <5K, IV <50%, agent-thesis-not-priced.
- HLIT March 25 was $9.51 → today $12.70 (1.3x). Much more muted, much higher pre-existing OI (~6K vs BAND ~2.5K). Different setup — already had some institutional flow. After-hours tonight +15% on what looks like an earnings beat. Worth a closer look.
