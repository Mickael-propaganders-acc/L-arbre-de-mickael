# Options Strategy Structures for Thesis-Driven LEAPS Style
*Follow-up to 2026-05-30-options-iv-primer-and-style.md*

## Core Principle

Minh's style: long convexity when vol is cheap, short vol + long direction when vol is expensive. The structure is just the implementation of the regime-direction matrix below.

| Regime | Direction | Structure |
|---|---|---|
| Low IV | Bull | Naked OTM calls / call ratio backspread |
| Low IV | Bear | Naked OTM puts / put ratio backspread |
| High IV | Bull | Bull call spreads / short put spreads |
| High IV | Bear | Bear put spreads / short call spreads |
| Very high IV | Either | Pure short premium (only with no directional edge — avoid for Minh's style) |

## Structures That Lean INTO Directional Edge

### 1. Call Ratio Backspread — Primary Structure for "Parabolic Move on Mild IV"
*This is Minh's natural fit for a recurring strategy slot on ~5-10% of book.*

- **Structure**: sell 1× ATM call + buy 2-3× OTM calls (same expiry)
- **Net cost**: small debit or even credit
- **Payoff**: huge if stock rips through higher strike, small loss if it grinds at short strike, profit if it goes down (keep the credit)

**Why it fits Minh's style:**
- Pays you to be contrarian against consensus "slow grind up" pricing
- Only needs occasional parabolic moves to pay for the grind misses
- Long OTM legs are cheap *because* consensus prices grind, not rip
- ATM short collects steady premium

**Best candidates** (mild-to-low IV + thesis for parabolic move):
- AAPL Jan 2028 (IVR 28) — primary pick this week
- Any name in cheap-vol regime with unpriced catalyst potential
- Re-screen monthly: GOOGL (IVR 16), AMZN (IVR 25), MSFT (IVR 53)

**AAPL concrete structure (validated against live chain):**
- Sell 1× Jan 2028 $330C (~$48, Δ ~0.55)
- Buy 2× Jan 2028 $400C (~$22 each = $44, Δ ~0.30)
- Net debit ~-$4 (small credit)
- Max loss at AAPL $400 on expiry (between strikes)
- Unlimited upside above $470 breakeven
- ~Flat-to-positive if AAPL grinds to $360 (short call expires somewhat ITM, longs accumulate intrinsic)

**Liquidity check**: AAPL options are highly liquid (typical 1-2% spread per leg), so backspread total friction ~4-6%. Compare HLIT/NOK where you'd eat 20-40% on entry+exit.

### 2. Bear Put Spread (Debit) — High IV Bearish Setup
*The answer to "puts are expensive but I want bearish exposure without naked short."*

- **Structure**: buy ATM-ish put + sell further-OTM put (same expiry)
- **Why it works in high IV**: both legs priced at elevated vol, so vega mostly cancels. Sells some of the elevated vol back. Lower capital outlay than naked put.
- **Catch**: caps downside reward at spread width (usually fine — PLTR going from $156 to $100 is plenty of width)
- **Best for**: PLTR-style high-vol bearish bets, MSTR, CRWD, NVDA at peak vol

### 3. Put Ratio Backspread — For "Crash or Nothing" Bear Views
- Sell 1× close-to-ATM put + buy 2× OTM puts
- Net debit small or credit
- Profits massively on real crash, small loss if grind at short, profit if grind higher
- **Best when**: high IV AND you expect IV to expand further on the move (stock isn't priced for the magnitude you expect)

### 4. Covered Call — ONLY When Planning Terminal Exit
*Not as recurring yield harvest. As exit profit-extension.*

- OKLO example: ran $50 → $160 in a month, pre-revenue, Minh knew it was unsustainable
- Right play: don't just sell — sell covered calls all the way down/up to harvest fat IV premium during the unwind
- **The cardinal sin to avoid**: covered calls on names you're long-term bullish on. Caps the upside that IS your alpha.
- **The right use**: position you're closing anyway → free premium income on the path out.

### 5. CSP — Limited Use Cases Only
*Generally not for Minh's style on cash account due to opp cost in semis bull run.*

**When CSP makes sense:**
- High IV + you want long exposure but expect short-term dump first
- Excess liquidity > capital you'd otherwise deploy
- OKLO-style situation: bullish long-term but expect chop

**When CSP is a trap (CSP correlation risk):**
- Selling CSPs on names correlated to your main book → if portfolio drops, you get:
  1. Assigned (lose money)
  2. Lose collateral availability (PM margin pressure)
  3. Stock book also down (same factor exposure)
  4. Can't redeploy at actual bottom (overweight in assigned shares)
- This is why CSP-yield-farmers blow up in regime shifts
- **Rule**: only sell CSPs on names with uncorrelated drivers to main book, OR only when you have truly excess liquidity

### 6. Diagonal Calendar (Poor Man's Covered Call) — Theta Harvest on LEAPS
- Buy deep-ITM LEAPS (Δ 0.80+) as your synthetic stock
- Sell near-term OTM calls (7-30 DTE) against it
- Collect theta from short-vol sellers without capping thesis-horizon upside
- **Best for**: positions you believe in long-term but expect *slow grinding* before catalyst (CRM, NOW)
- **Capital**: need ~$5-10k margin headroom per position for assignment risk
- **Note**: requires execution discipline — must roll short leg when challenged

### 7. Stock → LEAPS Replacement (Capital Efficiency)
- Sell N shares, buy deep-ITM LEAPS to replicate
- Frees 70-80% of capital, keeps 95% of directional exposure
- **Best for SIVE** (52% of portfolio): converting half to LEAPS would free ~$150k
- **Catch**: lose dividends, theta becomes real cost. Only works on low-IV names with strong conviction.

## Structures to AVOID for Minh's Style

| Structure | Why to skip |
|---|---|
| Iron condors / strangles | No-direction-edge strategies, conflict with thesis edge |
| Naked covered calls on conviction names | Caps the alpha you're betting on |
| Credit spreads as primary strategy | Same problem — caps upside on directional edge |
| Intraday / weekly premium harvesting | Edge isn't price-action, it's thesis |
| Naked OTM puts at high IV | Pay peak vol, vega-crushed even on winning direction |
| Wheel/CSP yield farming | CSP correlation risk + opportunity cost in bull market |

## Decision Tree for New LEAPS Entry

```
Have directional edge / thesis on name?
├─ NO → don't trade. Period.
└─ YES → check IV regime
    ├─ Low IV (IVR < 30)
    │   ├─ Want explicit parabolic upside? → Call ratio backspread
    │   ├─ Want pure directional → Naked OTM call (Δ 0.30-0.45)
    │   └─ Want capital efficiency on existing stock → Stock→LEAPS replacement
    ├─ Mid IV (IVR 30-60)
    │   ├─ Naked OTM call still fine
    │   └─ Consider diagonal calendar if thesis is slow-burn
    └─ High IV (IVR > 60)
        ├─ Bull → bull call spread (vega-hedged)
        ├─ Bear → bear put spread (vega-hedged)
        └─ Avoid naked anything — vega trap
```

## Tactical Notes

### Liquidity tiering — the real cost-of-execution rule

Multi-leg structures multiply friction. Single-leg NOW LEAPS cost Minh ~$200-400 in bid-ask on entry → 2-4% friction. A backspread on NOW = 3 legs = 6-12% round-trip = eats the structure's edge entirely.

| Liquidity tier | Per-leg friction | Backspread viable? | Examples |
|---|---|---|---|
| Top | 0.5-1.5% | Yes, easily | SPY, QQQ, AAPL, MSFT |
| Tier 2 | 1-2% | Yes | GOOGL, AMZN, NVDA, META |
| Large-cap | 2-4% | *Marginal* — eats 6-12% round-trip | CRM, IBM, NOW |
| Mid-cap | 5-15% | *No, structure kills itself* | HLIT, AEHR, OUST |
| Small-cap / illiquid LEAPS | 10-30% | *Never* | NOK options, micro-cap |

**Hard rule**: backspreads, diagonals, and any 3-leg structure only on Top + Tier 2 names. AAPL works. NOW does not. HLIT/NOK are naked-only regardless of vol regime — structure-friction dominates vega edge.

### Round-number strike preference (Minh's existing rule)
- Quarterly expirations, round-number strikes ($300, $350, $400), high OI
- Reduces friction further, easier exits

### Position sizing for new structures
- Backspread: ~$2-5k notional per name to start (you're learning the structure)
- Bear put spread: ~$3-7k notional, max loss bounded by spread width
- Diagonal: $5-10k per position, watch assignment risk on short leg
- CSP: only when PM excess liq > $150k (current $116k — wait)

## Application to Current Book (2026-05-30)

| Position | Optional restructure | Rationale |
|---|---|---|
| INTC 40C | Hold naked | Deep ITM = stock-substitute, no point spreading |
| PLTR 100P | Hold naked | IVR 5, low vega risk |
| IBM 400C / 470C | **Consider** restructure to vertical | IVR 100 entry = vega trap. Spread cuts ~80% vega risk |
| CRM 300C | Hold naked | Mid-IV entry, thesis path clean |
| NOW 115C | Hold naked / consider diagonal | If grinding before catalyst, diagonal harvests theta |
| HLIT 22.5C | **Maybe** keep naked | High IV but liquidity poor for spread. Minh half-expects pump → leave naked |
| NOK 30C | Same as HLIT | High IV, poor liquidity, lottery-ticket sizing already |

## This Week's Play

**Primary**: AAPL call ratio backspread (Jan 2028 $330C/2x $400C structure)
- Net cost near zero (small credit)
- Pays massively on AI re-rating thesis
- Doesn't lock up capital (which was the main hesitation)
- Liquidity is excellent → low friction (0.5-1.5% per leg, ~3-5% round-trip)

### Thesis crystallization: "You have underestimated that Apple is a boring company"

The market currently prices AAPL as:
- ✅ Mature consumer hardware (correct)
- ✅ Slow services growth ~5-8% (correct)
- ✅ Buyback-driven EPS expansion (correct)
- ❌ Effectively missed AI cycle, late to LLMs (**mispricing**)

The "boring" framing IS the alpha:
- 2.2B installed devices = largest AI distribution rail ever built
- Vertical integration → on-device inference economics nobody else can match
- Privacy + on-device positioning → structurally solves the AI trust problem
- Late to LLMs is fine — they own the layer that all agents need to run on
- Boring CEO + boring quarterly EPS targets → underweight in growth funds, overweight in dividend/value funds → mispriced for AI cycle participation

If right, IV doesn't spike — it **regime-shifts** (21% → 35-40% sustained). Multi-year vega tailwind on top of delta = ratio backspread is the structurally-correct vehicle, not just a tactical choice.

**Defer**:
- CSPs on OKLO (good fit when excess liq > $150k)
- Diagonal calendars on CRM/NOW (after observing AAPL backspread mechanics for a cycle)
- IBM 400C/470C → spread restructure (could do now to hedge vega, but lose if IBM rips on quantum announcement)

## Open Questions for Sunday Review

- [ ] Did AAPL backspread fill at expected mid? Spread realized friction?
- [ ] Has IBM IV mean-reverted? If yes, quantify drag. Restructure?
- [ ] PLTR 100P decay rate vs Trump-pump pressure — still worth holding lone contract?
- [ ] NOK IV normalization? Still 90%+ or coming down?
- [ ] Excess liquidity update — getting closer to CSP threshold?
