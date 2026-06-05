# Options IV Primer + Minh's Trading Style
*Slack #investing thread 2026-05-30, captured by carnie*

> Origin: a "walk me through implied volatility" question, expanded into a full options primer + style synthesis after carnie pulled live IBKR data, IV-rank history, greeks, and X/bubbleboi takes on ARM/AMD.

## Minh's Framework (synthesized)

| Layer | Filter |
|---|---|
| **Primary** | Stock price near multi-year low / post-narrative-collapse / out-of-favor + thesis the market is mispricing |
| **Secondary** | Eyeball strikes by breakeven + expected expiry price + % allocated (Δ proxy) |
| **Tertiary** | IV used **relatively** — comparison tool between similar names (CRM vs HUBS) |
| **Hygiene** | Bid-ask <5%, OI >500 ("not absurdly illiquid" check) |
| **Time structure** | Quarterly expirations; weeklies for very-high-EV directional plays; 2–3yr LEAPS for low-IV mispricing thesis |
| **Ideal trade** | Far OTM + unpriced catalyst + low IV + liquid + round-number strike + huge OI |

This is **fundamental-value-with-optionality-wrapper**. Not a vol trader, not a theta seller — a cheap-thesis buyer using LEAPS as the leverage vehicle.

## IV in One Page

- **IV = market's bet on future move** (annualized, ~1σ).
- Day-σ ≈ price × IV / √252. For LEAPS, period-σ ≈ price × IV × √(DTE/365).
- **IV Rank** = (current − 52w min) / (52w max − 52w min). 0–100 scale.
- **IV Percentile** = % of past 252 days IV was below current. More robust to spikes.
- Goal: target IVR < 30 when opening; below 50 is acceptable; above 70 means you're paying peak vol.

### Why high price + low IV happens
- IV is calibrated on **realized vol**, not return magnitude.
- Stocks that grind up steadily (GOOGL, AAPL) have low realized vol → low IV even at ATH.
- Stocks that gap on news (PLTR, NVDA) have high realized vol → high IV regardless of trend.
- Add: no near-term binary catalyst priced + systematic options flow (covered call writers) suppressing vol.

## Greeks That Matter (LEAPS-specific)

- **Δ (delta)** — exposure per $1 of stock. Use for "synthetic share count" math.
- **θ (theta)** — daily decay. Non-linear: ~$0.02/d at 18mo → ~$0.30/d in last month. **Sell/roll before ~150 DTE.**
- **ν (vega)** — $ per 1pt IV change. LEAPS are vega-heavy ($0.30–$1.00). Buying high IV = vega trap if IV mean-reverts.
- **γ (gamma)** — IGNORE for LEAPS. Microscopic until ~60 DTE near ATM.

### Theta + Vega applied to Minh's book (2026-05-30)
- Daily theta burn across 8 positions: **~$48/day** (~$1,440/mo on $670k gross).
- Vega exposure: **±$474 per 1pt IV move** book-wide.
- Biggest theta source: IBM 400C + 470C combined $14.46/day (just opened today).
- Biggest vega exposure: IBM 400C ($110/IV-pt), 470C ($99). Entered at **IVR 100** = peak-vol-entry risk.

## Skew Reading (confirmation, not driver)

- **Put skew** (normal) — OTM puts pricier than OTM calls → market hedging downside. Friendly for OTM call buying.
- **Reverse / call skew** — OTM calls pricier → squeeze/meme regime. Bad time for naked OTM calls. Sell call spreads instead.
- **Flat skew** — no view priced. Pure thesis trade.
- **Smile** — both tails priced → binary catalyst (earnings, FDA). Avoid naked LEAPS entry near these.

For Minh's style: out-of-favor names usually have **normal or flat skew** = no crowd-premium tax = green light.

## Live IV Rank Snapshot (2026-05-30)

| Sym | Cur IV | IV Rank | Read |
|---|---|---|---|
| PLTR | 39% | **5** | Vol crushed, cheap vol |
| AAPL | 21% | **28** | Cheap-ish vol for OTM LEAPS |
| CRM | 45% | 56 | Mid-range |
| HLIT | 102% | 65 | Vol blowoff territory |
| **IBM** | 53% | **100** | **52w peak — entered here today** |
| INTC | 79% | 71 | High (post-rip) |
| NOK | 77% | 69 | Copytrade — IV doubled since Jan |
| NOW | 63% | 75 | High |
| GOOGL | 28% | 16 | Cheap vol — candidate for SaaS LEAPS hunting |
| AMZN | 30% | 25 | Cheap-ish vol |
| MSFT | 29% | 53 | Mid |
| ADBE | 57% | 100 | Peak — skip |
| WDAY | 58% | 64 | High |
| DDOG | 61% | 62 | High |
| SNOW | 59% | 53 | Mid |

## Open Book (live IBKR pull 2026-05-30 06:50 SGT)

| Ticker | Strike/Type | Exp | Qty | Avg Cost | Mark | uPnL | Δ | Notes |
|---|---|---|---|---|---|---|---|---|
| INTC | $40C | 2026-12-18 | 3 | $11.57 | $77.24 | +$19,690 | 0.98 | Now stock-substitute (deep ITM). Buy IV 60% → now 85%. Vol expansion was tailwind |
| PLTR | $100P | 2026-12-18 | 1 | $9.43 | $4.44 | -$499 | -0.11 | Memento share post-Trump-pump cut. Realized -$4,209 today |
| IBM | $400C | 2027-06-17 | 1 | $23.87 | $28.20 | +$432 | 0.37 | Opened today. Quantum foundry thesis. **IVR 100 entry — vega risk** |
| IBM | $470C | 2027-06-17 | 1 | $15.71 | $17.61 | +$189 | 0.26 | Opened today. Same caveat |
| CRM | $300C | 2028-01-21 | 1 | $20.77 | $20.41 | -$37 | 0.35 | Opened today. Slack as AI chat UI thesis. Mid-IV entry |
| NOW | $115C | 2028-01-21 | 1 | $32.89 | $48.33 | +$1,544 | 0.72 | Older position. AI workflow integration |
| HLIT | $22.5C | 2027-01-15 | 10 | $3.12 | $3.06 | -$54 | 0.48 | IV expanded after entry (Minh confirms) — vol tailwind |
| NOK | $30C | 2027-01-15 | 10 | $1.61 | $1.51 | -$102 | 0.30 | Copytrade. IV doubled from 44% → 77% since Jan |

## Account Summary (live)
- Net Liq: **$218,853**
- Buying Power: $703,302
- Excess Liquidity: $115,818
- Gross Position Value: $233,410
- Unrealized PnL: +$113,047

## bubbleboi short theses (X feed, last ~2mo)

### On ARM
- "I fucking hate ARM man." (May 6)
- "I don't believe CPUs matter for agentic workloads in medium to long term... vaporware hucksters like ARM" (Apr 20)
- "Does SoftBank sell ARM to back stop [OpenAI]?" — SoftBank overhang risk (Apr 21)
- Core: ARM is CPU IP licensing, AI tailwind is narrative not real, SoftBank float overhang

### On AMD
- "Not one gigawatt cluster made of AMD GPUs will ever be built." (Oct 2025)
- "Intel almost overtaking AMD in market cap. I expect after this earnings it will." (May 5)
- "AMD moved more than Intel on intel's earnings… narrative chasing instead of actual financial impact. AMD increasing their ASP for their CPUs by 100% doesn't justify a 60% increase in the value of the company." (Apr 26)
- "Yeah those puts on AMD are going up in smoke!!! But it was only 2% of NLV" — got blown up but doubling down (May 5)

### Implications for Minh's book
- ARM/AMD pumps validate "stupid phase of cycle" thesis, don't refute Long-INTC / Long-AAPL bet
- Minh's positioning (long INTC + planned AAPL, absent ARM/AMD) is a clean relative bet
- INTC vs AMD framing: INTC = foundry/process moat, AMD = commoditizing CPU+GPU design

## AAPL LEAPS — Live Pricing (2026-05-30, spot $312)

**Term structure (ATM):**
- Front-month: 22-23%
- Dec 2026: 29.4%
- Jun 2027: 31.6%
- **Jan 2028 (sweet spot): 33.6%**
- Dec 2028: 36.2%

**Strike skew (Jan 2028 calls):**
- ATM $310: 33.6%, Δ 0.65, $54
- 10% OTM $340: 31.8%, Δ ~0.55, $39
- 20% OTM $370: 30.6%, Δ ~0.45, $28
- 30% OTM $410: 29.5%, Δ ~0.35, $18
- 50% OTM $470: 28.8%, Δ ~0.20, $8

**Skew note:** flat-to-falling OTM call skew = no premium for going further OTM. Friendly for Minh's style.

### Minh's AAPL Thesis (verbatim, reframed)
- People not pricing AAPL as an AI stock; in practice agents do much better on Apple ecosystem
- New CEO (Kevan Parekh) trusted to load up devices with insane chips
- Hesitation: ARM gigapumped already (declined to chase); AAPL doesn't stay down long
- **Mispricing axis**: AI re-rating hasn't happened; market treating AAPL as grinder

### Trade structure note
At AAPL IVR 28 with **mispricing-thesis worldview**: low IV is a *feature* — if thesis correct, IV expands as market catches up = vega bonus on top of delta win. Justifies far-OTM Jan 2028 $370-410C ($18-28, Δ 0.30-0.45) as explicit vol-expansion bet, not just OTM lottery.

## Key Mental Models Established

1. **High IV → ATM/slight OTM better** (minimize vega exposure)
2. **Low IV + mispricing thesis → far OTM is fine** (you want vega expansion as part of trade)
3. **Low IV + no edge → slight OTM, not far OTM** (don't pay for distribution tail)
4. **Skew is confirmation, not signal**: price action drives, skew is "am I paying crowd premium?" check
5. **Theta is the silent killer** — exit before 150 DTE on extrinsic-heavy LEAPS
6. **Vega is the regime risk** — IVR 100 entries (IBM today) have asymmetric downside if vol mean-reverts

## Action Items
- [ ] Sunday 2026-06-07 09:00 SGT: Carnie auto-reminds for options math review (cron job b87b7762)
- [ ] If buying AAPL this week: lean Jan 2028 $340-370C for balanced setup, or $370-410C if explicit vol-expansion conviction
- [ ] Consider vertical-spread restructure for IBM 400C/470C (IVR 100 entry → vega-hedged spread cuts ~80% vega risk)
- [ ] Monitor NOK IV: was 44% → 77%, exit-vulnerable if normalizes

## Stocks Rejected and Why
- **HUBS, NET, RDDT, TEAM** — failed IV filter (high IV on already-expensive stock)
- **NET** — "valued insane w high IV"
- **RDDT** — "decent earning growth but horrible [valuation/IV]"
- **ARM** — gigapumped, bb thesis confirms vaporware concern
- **AMD** — narrative chase, bb conviction short, Minh agnostic
