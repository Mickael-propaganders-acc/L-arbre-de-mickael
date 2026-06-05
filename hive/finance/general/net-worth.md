# Net Worth — Canonical Tally

*This is the **source of truth** for current net worth. All other files that reference balances or totals should link here, not restate. When a number in another file disagrees with this one, this file is right (or both are wrong — escalate).*

*Last refreshed: 2026-05-26 04:54 SGT (CFP refactor + live IBKR pull + DBS/Chase/Wise CSV reconciliation + live Crypto.com API pull + Hyperliquid manual figure from Minh).*

## Headline

| Bucket | USD-base | Notes |
|---|---:|---|
| **Liquid assets (gross)** | **~$229k** | See breakdown below |
| **Liabilities** | **~$26k** | Chase credit card + SG education loan |
| **Liquid (net of liabilities)** | **~$203k** | Subtraction of the two |
| **Receivables** | **~$12k** | Asuka $6k + HUD reimbursements ~$6k (both unconfirmed/uncollected) |
| **Illiquid equity (granted, ~unvested)** | **~$1.65M** *paper* | HUD equity, 1.5% @ $110M valuation. **Subject to vesting — effectively ~$0 if Minh departs today.** See §Illiquid below. |
| **Total NW — fully-vested-and-collected** | **~$1.86M** | Liquid-net + receivables + full illiquid. *Hypothetical: assumes full vesting + Asuka pays + reimburs clear.* |
| **Total NW — "if I quit today"** | **~$203k** | Liquid-net only; HUD shares get repurchased at $0.005/share basis. |

## Liquid Breakdown (2026-05-25/26 snapshot)

| Account | Native | USD-eq | Source / as-of |
|---|---:|---:|---|
| IBKR U8031757 | $218,239.59 USD | $218,240 | Live API pull 2026-05-25 22:24 SGT |
| Chase 6685 (checking) | $4,879.15 USD | $4,879 | Chase CSV `Chase6685_Activity_20260525.CSV` through 2026-05-21 |
| DBS My Account 120-747738-6 | S$519.43 ledger / S$212.23 available | ~$405 ledger / ~$165 available | DBS CSV `transaction_history_26052026_002558.csv` "as at 26 May 2026" |
| Crypto.com (WLD + BTC dust) | 8,495.54 WLD + 4e-8 BTC | $2,837 | Live API pull 2026-05-26 04:54 SGT. *SOL no longer held — only WLD remains.* SGD 3,636.59 × 0.78 |
| Hyperliquid (HYPE) | ~47 HYPE | ~$2,820 | Per Minh 2026-05-26; HYPE spot ~$60 USD. *Agent harness not yet wired (task #685); manual figure for now.* |
| Wise (multi-currency) | $0 | $0 | Confirmed transit-only 2026-05-26 from `2026-05-26-wise-transaction-history.csv`. Last txn 2026-05-19 (out to IBKR). Everything clears same-day. |
| Cash on hand | unknown | ~$0-500 | Loose estimate |
| **Liquid sub-total (best estimate)** | | **~$229,181** | IBKR + Chase + DBS + Crypto.com (live) + HL (manual) |

### Liabilities (against liquid)
| Liability | Amount | Source |
|---|---:|---|
| Chase 5728 credit card balance | (~$2,396) owed | Net of charges minus payments across full 2yr CSV export `Chase5728_Activity20240525_20260525_20260525.CSV`. *Approximate — credit card balance ≠ raw running sum (interest, statement-close adjustments); real current statement balance needs Chase web check.* |
| Education loan (SG) | ~S$30,000 | Per mom-finance-convo notes 2026-05-14. *Exact terms TBC.* |
| **Liabilities subtotal** | **~$25,720 USD-eq** | At S$30k × 0.78 + $2,396 = $25,796 |

**Net liquid position:** ~$229,181 − $25,796 = ~**$203,385** (the liquid total minus liabilities)

*Note on framing:* the "liquid total" of ~$229k is gross-of-liabilities. For "what could you actually deploy without selling illiquids and after paying everything off," the ~$203k number is more honest. Add ~$12k receivables for "if Asuka pays + HUD reimburses" → ~$215k.

### Receivables
| From | Amount | Status | File |
|---|---:|---|---|
| Asuka | ~$6,000 USD | Locked 2026-05-11 after Nov rent confirmation. Not actively collected. | [`asuka-balance.md`](asuka-balance.md) |
| HUD reimbursements | varies | Per [`pay/`](pay/) docs | [`pay/README.md`](pay/README.md) |
| Kei | Claude API credits | On-request access from backed-out O1 bet | — |

## Illiquid Breakdown

| Asset | Quantity | Valuation | USD-eq (paper) | Notes |
|---|---:|---|---:|---|
| HUD equity | 150,000 shares (~1.5%) | $110M company valuation | $1,650,000 | 83(b) filed at $0.005/share. Illiquid until liquidity event. README has occasionally rounded this to $1.7M — *the correct figure is $1.65M*. |

### Vesting reality check (2026-05-26)

**Known facts** (from [`pay/2025-income-and-reimbursements-summary.md`](../pay/2025-income-and-reimbursements-summary.md) §4):

| Field | Value |
|---|---|
| Grant date | **2026-01-05** |
| Shares | 150,000 common stock |
| FMV at grant / purchase price | $0.005/share (409A) |
| Total paid | $750 |
| 83(b) election filed | 2026-01-31 (mailed IRS ✅, Pulley Copy 3 uploaded ✅) |
| **Vesting schedule** | **NOT YET DOCUMENTED** — see task #705 |

**What 83(b) actually does:** locks tax basis at grant-date FMV ($0.005/share → ~$0 tax owed at grant). Per US/SG analysis in the pay summary, the full $0.005 → exit-price spread is *potentially untaxed in both jurisdictions* as long as Minh remains SG-resident at sale. **83(b) does NOT change vesting** — it's purely a tax-timing election. Unvested shares are still subject to company repurchase at the original $0.005/share basis (~$750 total) if Minh departs before vesting.

**Per Minh 2026-05-26:** essentially none of the 150k shares are vested yet. Consistent with standard 4yr-vest / 1yr-cliff structure: grant date 2026-01-05 + 1yr cliff = first vest event 2027-01-05. Currently ~4.7 months into a 12-month cliff = *zero shares vested today.* But the exact terms (cliff length, post-cliff cadence, any acceleration triggers on acquisition/termination) aren't in the docs we have — captured as task #705.

*Practical NW implications:*
- *If Minh quits today (pre-cliff):* HUD repurchases 100% of unvested at $0.005/share → *~$750 returned*. Realistic illiquid NW contribution today: **~$0**.
- *If Minh stays past cliff (2027-01-05 under standard terms):* 25% (37,500 shares) vests at once → $412.5k paper (still illiquid, but no longer claw-backable).
- *Full vest (2030-01-05 under standard terms):* 150k shares fully owned. $1.65M paper at today's $110M valuation; real value depends on liquidity-event price.
- *For runway / sizing decisions:* treat HUD equity as **option-value, not bankable**. The *~$203k liquid net of debts* is the real number to plan against right now.

*Source:* Minh Slack #investing 2026-05-26 05:06 SGT, cross-ref `pay/2025-income-and-reimbursements-summary.md` §4. Vesting schedule specifics still pending capture into `investments/equity/hud-vesting.md` per task #705.

## Year-to-Date Movement

| Date | Liquid total (USD-base) | Δ from prior | Notes |
|---|---:|---:|---|
| 2026-04-08 | ~$107,300 | (baseline) | Pre-backpay |
| 2026-04-13 | ~$128,264 | +$20,964 | After projected Apr 15 inflow |
| 2026-05-11 | ~$203,390 | +$75,126 | Broke $200k. ~doubled in 28d. (Documented in 2026-05-capital-allocation.md) |
| 2026-05-22 | ~$197,018 (IBKR alone) | — | Margin-status snapshot |
| 2026-05-25 | ~$224k | +$21k since 5/11 (IBKR side) | First post-refactor canonical tally |
| 2026-05-26 | ~$229k | +$5k (live crypto.com + HL added) | Full live pull; crypto positions properly counted for first time |

## Total IBKR Deposits-To-Date

From IBKR Flex Web Service pull 2026-05-25 (deduped — `levelOfDetail == 'DETAIL'` only):

*~$94,413 USD-equivalent* across 22 wire deposits (Sep 2025 → May 2026). Funded almost entirely from DBS via PayNow + 2x USD wires in May 2026. Source: `../pipelines/ibkr-flex-pipeline.md`.

So roughly: $94k funded + $130k of returns + ~$0 net other-source contribution = $224k current. Implied gross return on deposits ~138% over ~9 months. (Real number depends on time-weighted-return analysis pending in `../investments/` analyses folder.)

## Reconciliation Notes & Known Discrepancies

- **HUD equity value:** correct = *$1.65M* at $110M valuation × 1.5%. Old README values of "$1.7M pref" were rounded — superseded by this doc.
- **Liquid total:** old README value of $107,300 (from 2026-04-08) is *stale*. Live number is in the table above.
- **Position count:** flex pull shows 162 entries in OpenPositions — this includes zero-qty / partially-closed entries. *True active position count is ~30* (matches portfolio snapshots).
- **Total deposits "$188k" mentioned earlier in 2026-05-25 #investing thread was wrong** — caused by IBKR's SUMMARY+DETAIL row duplication in CashTransactions. True dedup'd total is *~$94k*. Parsing gotcha documented in `../pipelines/ibkr-flex-pipeline.md`.

## TODO / Pending Refresh

- [x] ~~Crypto.com current balance~~ 2026-05-26: live API pull — 8,495 WLD + dust BTC, SGD 3,636.59 (~$2,837 USD). No more SOL.
- [x] ~~Wise per-currency balance reconciliation~~ 2026-05-26: confirmed transit-only, ~$0.
- [ ] Hyperliquid live balance via agent harness once #685 ships (currently using Minh's manual ~47 HYPE figure)
- [ ] Chase 5728 current statement balance (vs my approximate sum-of-charges-minus-payments)
- [ ] Exact education-loan terms (mom convo flagged ~S$30k; need principal + rate)

## Update Cadence

Update this file:
- After every live IBKR snapshot that materially moves the dial (>$5k swing)
- After every monthly capital-allocation pass
- After every new deposit/withdrawal
- Before any major spending decision that calls into question current liquidity
