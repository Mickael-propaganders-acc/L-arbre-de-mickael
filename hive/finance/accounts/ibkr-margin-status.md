# IBKR Margin Status

**Last updated:** 2026-05-22 04:31 SGT (from snapshot `portfolio-2026-05-22-0431.{md,json}`; prior 03:21 snap effectively identical, +$939 NLV drift)

## Current Status: Portfolio Margin (PM) — already active

The "you qualified for margin" Slack/IBKR notification on 2026-05-22 appears to be a *PM auto-promotion*, not Reg T. The numbers below only make sense under PM, not Reg T.

### Snapshot key fields (USD, base currency)

| Field | Value |
|-------|-------|
| Net Liquidation | $197,018.27 |
| Equity with Loan Value | $197,018.27 |
| Gross Position Value | $196,970.46 |
| Total Cash | $47.81 |
| Init Margin Req | $94,375.76 |
| Maint Margin Req | $86,098.13 |
| Available Funds | $102,642.51 |
| Excess Liquidity | $110,920.15 |
| **Buying Power** | **$684,283.41** |
| Leverage (-S) | 1.00 |
| Cushion | 1 (i.e. 100% — ExcessLiquidity / NetLiq) |

### Why this implies PM, not Reg T

- *Reg T BP* would be: Available Funds × 2 = ~$205k, OR NetLiq × 2 = ~$394k. Not $684k.
- *PM BP* = Available Funds ÷ marginal-trade-initial-margin-pct. With a typical PM init req of ~15% on diversified equities, $102.6k ÷ 0.15 ≈ $684k. ✓ Matches.
- The "-S" suffix on most fields = "securities segment", standard for PM/marginable accounts.
- $196k NLV is well above PM regulatory minimum ($100k) and IBKR's buffered minimum ($110k).

### Practical interpretation

- *3.47× current leverage capacity* (BP / NLV). Massive vs Reg T's 2×.
- *Excess Liquidity $110k* = your cushion before forced liquidation. Note: this is computed under PM scenario shocks (±15% on equities, ±20% on high-vol), not static maint margin. Will move with VIX.
- *Cushion = 1.00* (= ExcessLiquidity / NetLiq) — your account can absorb a 100% adverse scenario before liquidation. Healthy.
- Init Margin = 48% of NLV on current book. Heavy because the book is mostly unhedged long single-name equity + concentrated JP positions (2513 = 17.5% alone). PM doesn't give cross-margining benefits to concentrated unhedged longs — they hit close to Reg T-equivalent reqs.

### What PM unlocks for this book

1. *Options spreads at max-loss margin* instead of strategy-based. The PLTR puts ($150 + $100 strike) and INTC $40 calls currently sit at ~max-loss margin under PM. Under Reg T they'd block more capital.
2. *Hedged positions get real relief.* If you add a protective put on a single-name long, PM recognises the hedge; Reg T doesn't.
3. *Shorting + naked options.* Not currently used but available.
4. *3-10× capital efficiency on future hedged options books.* Real prize if you start running spreads/condors/delta-neutral.

### What PM adds in risk surface

- *Margin reqs move with vol.* VIX spike → scenario widths grow → margin can jump 1.5-2× overnight on same positions. Reg T is static.
- *Concentration penalty.* 2513 at 17.5% of NLV is at/near the concentration threshold (typically 30% for "additional add-on"). Watch this if 2513 grows.
- *Faster forced liquidation.* IBKR's auto-liquidation algo runs continuous scenario calcs. Once Excess Liquidity hits zero, liquidation is immediate and merciless. Currently $110k away — comfortable, but a -25% diversified equity crash could close that gap.

### If account drops below $100k NLV (regulatory floor)

- IBKR gives 5 business days to top up.
- If not topped: forced conversion back to Reg T. Reg T margin reqs would re-apply to the options book → likely forced liquidation of options that don't fit Reg T strategy-based margin.

### Action items

- [ ] Confirm in IBKR UI: Account → Settings → Configuration → Margin Mode. Should say "Portfolio Margin".
- [ ] If on Reg T per UI but BP says PM, there's a data layer mismatch — file ticket.
- [ ] Don't actually lever up just because BP allows it. Current 1.0× leverage is healthy. The PM benefit is *unlocking hedged strategies later*, not running 3× long.
- [ ] Eventually set alerts: NLV < $130k (safety buffer above PM minimum), Excess Liquidity < $40k (well before liquidation territory). **Not needed at current debit — see Backstop Stack below.**

### Backstop Liquidity Stack (out-of-IBKR resources covering margin debit)

*Captured 2026-05-23 from Slack #automations.*

Margin debit isn't a risk in isolation — it's only a risk if Minh can't service it from sources *outside* IBKR before forced liquidation kicks in. The relevant question is therefore: "how much sustained debit can backstop liquidity cover under a worst-plausible scenario, before tripwires need to actually exist?"

**Current backstop stack (rough magnitudes):**

| Source | Amount | Liquidity timeline | Notes |
|--------|--------|---------------------|-------|
| Bank cash | ~$4k+ | T+0 | Sufficient alone to cover current $4k margin debit |
| Crypto holdings | meaningful | T+0–1 | Off-ramp via PayNow/MCA — see `architecture/crypto-setup.md` |
| Next pay cycle | HUD payroll | ~28th (~5 days out) | Pay date + Monday holiday makes timing structurally safe |
| HUD reimbursements | ~$6k | weekend / T+1–3 | Multiple expense reports pending |
| Asuka reimbursements | ~$6k | weekend / T+1–3 | Personal expense settle-up |

**Threshold reasoning (Minh's worst-case math):**

- *Under ~$10k debit:* covered by cash + crypto alone, no pay-cycle dependence.
- *Under ~$15k debit:* would consume ~all of cash + crypto + next pay cycle, *only* under a COVID-level 60% wick within a 2-week pay cycle. Anything short of that, plenty of room.
- *Reimbursements landing this weekend* (HUD + Asuka) effectively double the backstop stack from ~$15k to ~$27k for the next ~2 weeks.

**Operational implication: tripwire threshold.**

Formalized NLV / Excess-Liquidity tripwires don't need to exist until sustained margin debit approaches the backstop limit. Roughly: **once sustained debit > $15k (or > $25k post-reimbursements)** the analysis stops being trivial and the tripwire framework actually has to be wired up.

Until then, the operative rule is the simpler version: *if you can pay the entire current debit from cash + crypto without selling positions, the position is safe regardless of what NLV / Excess Liquidity look like inside IBKR.* The PM auto-liquidation machinery only matters when external backstops are exhausted.

**Trigger for actually building the tripwire framework:**

- Sustained debit > $15k (pre-reimbursement) or $25k (post-reimbursement landing), OR
- A position addition that would push projected debit above either threshold, OR
- A change in backstop composition (e.g. crypto holdings change materially, pay cycle delayed, reimbursements stuck).

At that point: instantiate alerts at NLV < $130k + Excess Liquidity < $40k, plus a quantitative max-leverage cap that scales with VIX regime.

## Reg T vs PM — quick reference

| | Reg T | Portfolio Margin |
|---|---|---|
| Min equity | $2k | $110k (IBKR), $100k (reg) |
| Margin calc | Strategy-based (fixed pct) | Risk-based (scenario shocks) |
| Long stock | 50% init / 25% maint | Worst-case ±15% scenario |
| Hedges reduce margin? | No (except recognised spreads) | Yes |
| Overnight BP | 2× equity | 6-7× equity (hedged); 2-3× (unhedged) |
| Day BP | 4× (if PDT) | Higher, vol-dependent |
| Forced liquidation | Auto, no warning | Auto, faster (real-time scenario calcs) |
| Margin moves with vol? | No | Yes |
| Concentration penalty? | No | Yes (typically >30% single-name) |

## Related

- [architecture/ibkr.md](../../architecture/ibkr.md) — TWS connection, snapshot script
- [fee-management.md](fee-management.md) — funding paths into IBKR (MCA USD→SWIFT for non-urgent, convert+PayNow for urgent, margin pay-cycle bridge math)
- [thesis.md](thesis.md) — book composition rationale
- Latest baseline snapshot (pre-margin-test): `ehoy-data/raw/ibkr/snapshots/portfolio-2026-05-22-0431.{md,json}`
- Levered-state snapshot (post-margin-test, ~$4k debit, NLV new-high $209k): `ehoy-data/raw/ibkr/snapshots/portfolio-2026-05-22-2226.{md,json}`
