# Investment Cost Optimization — Full Pipeline EV Analysis

*2026-03-05 — Carnie × Minh, #random Slack thread*

---

## Problem Statement

Minh's biggest spend by far is buying stocks. The question: where is the most cost leaking, and what's the highest-leverage intervention?

## Key Reframe

Initial analysis focused on brokerage execution costs (spread, slippage, commission) — ~0.5-1.5% savings. But Minh corrected: **the real bleed is 15-30% from operational friction _upstream_ of the brokerage.**

---

## The Real Cost Stack (ordered by magnitude)

```
1. Liquidity gap (no USD ready when idea hits)    ~5-10%
2. FX conversion drag (SGD↔USD roundtrip)         ~1-2%
3. Forgetting / delayed execution                  ~5-10%
4. FOMO entries (buying after pump)                ~3-5%
5. Reimbursement float ($4k+ uncollected)          ~opp cost
6. Brokerage execution (spread, slippage)          ~0.5-1.5%
```

## Brokerage Execution Optimization (Tier 6 — small but free)

| Optimization | Est. savings (bps) | Annual $ (on $80k flow) |
|---|---|---|
| Adaptive Algo (Patient) | 5-8 bps | $40-65 |
| Midpoint peg for builders | 5-10 bps | $40-80 |
| Tiered pricing (if not already) | ~1-2 bps | $8-16 |
| TWAP on >$3k entries | 5-15 bps | $40-120 |
| Avoid open/close timing | 3-5 bps | $25-40 |
| Fix anchor position sizing | 100-300 bps on those trades | $30-80 |
| Systematic put-selling entries | 200-500 bps (premium) | $200-500+ |

Conservative: $400-900/yr. With systematic put-selling: $600-1,400/yr.

## High-Leverage Interventions

### 1. Permanent USD Buffer in IBKR (kills #1 and #4)
- Keep $3-5k USD sitting in IBKR at all times
- Buffer earns ~4.5% idle. One avoided bad-timing entry/year ($350 saved) > buffer opp cost ($225/yr)
- 1-share anchor strategy already works for FOMO — buffer gives it teeth

### 2. FX Pipeline Fix (kills #2)

**Current:** `HUD USD → Warp (converts to SGD ~1%) → DBS SGD → IBKR (convert SGD→USD)`
**Optimal:** `Warp USD → DBS MCA USD wallet → IBKR (local transfer, $0)`

Key findings:
- DBS My Account is already multi-currency (confirmed from Minh's screenshot — "Total in 4 currencies")
- USD wallet receives and holds USD natively — no auto-conversion
- DBS → IBKR SG is intra-bank (both at DBS) — local transfer, $0 fee, ~30min-2hrs
- **Gotcha:** DBS app defaults to SGD wallet — must manually select USD wallet on both sides
- **Gotcha:** PayNow = SGD only, so instant transfers require SGD

**Decision:** Minh chose Option A (Warp sends USD → DBS MCA). Rationale: invests ~70% of income, so keeping it in USD by default and converting only ~30% to SGD for expenses at DBS retail rate (~0.3%) = ~0.09% total drag vs ~1% currently. Plus gains USD flexibility.

**Pipeline:**
```
MONTHLY (batch, slow, zero-cost):
  Warp USD → DBS USD wallet → local transfer to IBKR (~30min-2hr)
  Convert small portion USD→SGD in DBS app for expenses (~0.3%)

EMERGENCY (instant, ~0.3% cost):
  DBS: Exchange USD→SGD → PayNow SGD to IBKR → convert SGD→USD in IBKR (0.02%)
```

Galaxy-brain option: convert USD→SGD inside IBKR at interbank 0.02% for expenses. Adds a step + 1-2 day settlement, only worth it for larger monthly conversions.

### 3. Forgetting Tax → Agent Automation (kills #3)
- Trade idea capture + nag pipeline
- Anchor-buy → full entry pipeline (track 1-share buys, nag to scale in)
- Weekly conviction review during Claudesday
- Monthly buy plan created (`investing/monthly-buy-plan.md`)

### 4. Auto-Transfer Assessment
- **DBS standing instructions: SGD only** — can't automate USD transfers
- **IBKR: no auto-pull** — Recurring Investments only automates buying, not deposits
- **Best option:** Biweekly Carnie cron nag on payday → Minh does 60-second manual transfer
- Cost: 26 min/year of manual transfers. Saves $150-230/yr vs SGD standing instruction + conversion.

### 5. Reimbursement Float
- $4k+ backlogged pay + several k reimbursements from HUD
- At ~30% YTD returns, $6-8k uncollected = $1.8-2.4k/yr opportunity cost
- Task #466 + cron reminder April 2nd

---

## DBS Multi-Currency Account Notes

- Visa Debit Card auto-routes by transaction currency (USD purchase → USD wallet, SGD purchase → SGD wallet)
- If USD wallet has insufficient funds, ENTIRE amount falls back to SGD wallet + 3.25% foreign transaction fee (all-or-nothing)
- Internal exchange: digibank app → Pay & Transfer → Exchange Currency → pick wallets
- No global "default to USD" setting — must select manually each transfer

---

## Monthly Buy Plan (March/April 2026)

| Ticker | Shares | Est. Total |
|---|---|---|
| OKLO | 50 | ~$3,000 |
| NET | 5-10 | ~$800-$1,600 |
| CRDO | 9 | ~$1,000 |
| EH | 100 | ~$1,200 |
| PLTR puts | 1-2 | ~$800-$1,600 |
| ASTS | 10 | ~$1,000 |
| DNA | 100-200 | ~$750-$1,500 |
| Short TBD | — | ~$1-2k |
| Zephyr picks | — | TBD |

**Total needed: ~$10.5-13.9k**

---

## Actions Taken

- [x] Task #471 created: Test USD conversion pipeline (due Mar 16)
- [x] Monthly finance cron updated with IBKR buffer check + investment plan review
- [x] Monthly buy plan file created
- [x] CRDO 9 shares added to buy plan
- [ ] Mar 16: Test Warp USD → DBS MCA → IBKR pipeline
- [ ] Set up biweekly transfer nag cron (after confirming payday cadence)
- [ ] Build Carnie commands: spread monitor, smart entry, TWAP

---

## Meta-Insight

> "Slam market buy at 3% slippage is actually correct given the real cost structure. 3% brokerage slippage < 15% operational slippage from delay. The fix isn't 'be more careful at execution' — it's 'remove the friction that forces you to choose between speed and price.'"

The USD buffer + monthly buy plan + agent nag pipeline targets the 15-30% operational drag. Brokerage execution optimization is gravy on top.

*Claude Opus via Carnie — 2026-03-05*
