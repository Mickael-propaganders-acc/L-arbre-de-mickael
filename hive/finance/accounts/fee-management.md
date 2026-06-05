# Fee Management — Bank & Card Fee Optimization

*Audit + actionable tips for reducing banking/FX/wire fees across DBS, Chase, IBKR, Wise. Written 2026-05-12 based on transaction data through May 2026.*

## TL;DR

Fee leakage past ~7 months (Oct 2025 – May 2026, Chase 6685 data):

| Fee type | Count | Total | Annualized |
|---|---:|---:|---:|
| Intl incoming wire fee (Chase side, DBS→Chase) | 9 | $135 | ~$230/yr |
| Foreign exchange adjustment (Chase debit, 3% FTF on non-USD merchants) | 62 | $116 | ~$200/yr |
| Chase Total Checking monthly service fee | 7 | $105 | $180/yr |
| Consumer Online FX intl wire fee | 2 | $10 | — |
| Non-Chase ATM | 1 | $5 | — |
| **Subtotal Chase 6685** | **81** | **$371** | **~$610/yr** |
| Chase credit 5728 foreign txn fees | 20 | $8.50 | small |
| DBS-side outgoing wire fees (~SGD25-30 × 9) | ~9 | ~$200 | ~$340/yr |
| DBS 1% FX (USD↔SGD conversions) | variable | unknown | likely $200-500/yr |

**Total observable annual leakage: ~$1,000-1,500/yr.** Most of it is avoidable.

## Root Cause Map

The single biggest cost driver is *Chase always running low*, which triggers emergency DBS→Chase wires. Fix that upstream and most of the fees vanish.

```
Warp (USD payroll)
  ↓ wires to DBS USD pocket (current flow)
DBS USD pocket
  ↓ wire to Chase ($15 Chase + SGD25-30 DBS each time, multi-day if Asuka needs USD fast)
Chase Total Checking
  ↓ daily spend (also no direct deposit → $15/mo service fee triggers)
```

The same Warp deposit could land directly in Chase via free US ACH, eliminating both the wire fees AND the service fee in one move.

## Fix Hierarchy (by $/yr saved)

### 1. Route Warp → Chase via ACH directly (~$865/yr saved)

Warp supports ACH deposit to any US bank. Set up split or full deposit to Chase Total Checking using Chase's account + routing number.

**Saves:**
- Chase $15/mo service fee: $180/yr (any ACH ≥$500 qualifies as direct deposit waiver)
- DBS→Chase wires (Chase side $15 + DBS side ~SGD30 = ~$45 round trip × ~10/yr): ~$450-685/yr
- Plus the time/cognitive cost of initiating wires

**Constraint to maintain:** If Asuka or other US emergency spend needs same-day USD, the path is now "Warp already deposited to Chase → spend directly." Stop relying on DBS→Chase emergency wires.

**Steps:**
1. Log into Warp dashboard → Payment settings
2. Add Chase Total Checking as deposit destination (routing + account from Chase app)
3. Set split: e.g. 50/50 between Chase and DBS, or 100% to Chase if you don't need SG operating cash
4. Verify next paycheck lands cleanly before stopping the DBS→Chase wire pattern

### 2. Currency-match cards to merchants (~$200/yr saved)

Chase debit/credit FTF is **currency-based, not region-based**. The 3% fires whenever a merchant bills in non-USD, regardless of where you physically are or where the merchant is located.

| Card | When to use |
|---|---|
| Chase debit/credit | USD-denominated merchants only (US sites, US-billed services, SF coffee, US Booking.com in USD) |
| DBS SGD Visa | SGD-denominated merchants (most SG retail/dining) |
| DBS Altitude (when issued) | Overseas/FCY merchants (gets miles + 2.0 mpd) |
| Trust Card (if you ever get one) | Overseas spend you don't want to put on miles card; 0% FX |

**Booking.com rule:** Whatever currency you book in must match the card's native currency. Toggle the display currency on the site.

**Cards to leave at home overseas:** Chase debit and Chase credit (both eat 3% on non-USD).

**Subscription audit:** Chase debit shows $116 FX adjustments over ~7mo on Google, POKERRITO, TAKAGI RA, Zig Salon, WWW.AIDXT. Of these:
- *POKERRITO, TAKAGI RA, Zig Salon* — one-off Japan trip spend; switch overseas spend to a no-FTF card
- *Google ** lines — check Google billing settings; some Google services bill via SG/CL entity in non-USD even though the underlying service is global. Switch the payment method on these to a no-FTF card or DBS card if the merchant is SG-entity

### 3. Optimize IBKR funding path (~$200-500/yr saved on FX)

IBKR-side FX is ~interbank + USD 2 commission. DBS FX is ~1%. On every SGD↔USD conversion you do at DBS instead of IBKR, you lose ~1%.

**Break-even table for IBKR top-ups:**

| Amount | DBS convert + PayNow SGD | DBS USD wire to IBKR | PayNow SGD (if you have SGD) + IBKR FX |
|---|---|---|---|
| $500 | $5 (1% FX) | $20 (wire fee dominates) | $2 (IBKR commission) |
| $1,000 | $10 | $20 | $2 |
| $2,300 | $23 | $20 | $2 |
| $5,000 | $50 | $20 | $2 |
| $10,000 | $100 | $20 | $2 |

**Rules:**
- *Trading USD-denominated assets only* (US equities, ETFs): pre-position a USD float in IBKR. Wire once (eat $20 once), trade from float. Top up in bulk every few months. Amortizes to ~$0/trade.
- *Need SGD in IBKR fast:* PayNow SGD from DBS SGD account direct to IBKR. Free. Only convert at IBKR side if/when needed.
- *Avoid:* Converting USD→SGD at DBS to then PayNow to IBKR. That's the 1% leak path.

**Constraint:** Above paths assume you actually have SGD at DBS (not all USD). If income is 100% USD via Warp into DBS USD pocket, the "no DBS FX" path requires *either* keeping a USD float in IBKR (preferred) or routing through Wise USD→IBKR (different rails).

### 4. Chase service fee waiver (covered by #1 above)

If you don't fully route Warp to Chase, alternative waivers:
- Keep $1,500 minimum daily balance in Chase Total Checking (capital opportunity cost: at 5% T-bill rates, idle $1,500 loses ~$75/yr — still better than $180 fee)
- $5,000 in combined Chase deposits + investments

## Quick Reference Card

| Action | Card/account | Why |
|---|---|---|
| US Booking.com (book in USD) | Chase debit/credit | No FTF on USD |
| SG Booking.com (book in SGD) | DBS Altitude (or DBS Visa) | SGD merchant, miles if Altitude |
| Overseas hotel direct (Japan/Asia) | DBS Altitude | 2.0 mpd FCY |
| Overseas hotel via Agoda/Expedia | UOB PRVI if held | 6 mpd |
| United domestic flights (book in USD) | Chase Sapphire (if held) → United transfer partner | Direct UR→United transfer |
| United international (mile redemption) | DBS Altitude points → KrisFlyer → Star Alliance award | DBS doesn't transfer to United directly |
| Overseas cash withdrawal | Schwab debit (if opened) | Refunds all ATM fees globally |
| IBKR top-up <$2,300 | PayNow SGD from DBS, IBKR-side FX | Cheapest under break-even |
| IBKR top-up >$2,300 | DBS USD wire (no FX), or pre-position float | Wire fee gets amortized |
| Asuka emergency USD | Pre-positioned Chase balance | Don't trigger fresh wire |

## What NOT to Do

- *Don't keep using DBS Visa debit (4284-2500-...) for overseas spend.* Zero rewards + 1% DBS FX on every overseas-merchant hit. On S$52k/yr travel spend that's potentially S$500/yr lost vs a basic SG miles card.
- *Don't book travel in foreign currency on Chase.* 3% FTF. Either match currency to card, or use a no-FTF card.
- *Don't convert USD→SGD at DBS to fund IBKR.* Use IBKR's own FX or PayNow native SGD.
- *Don't let Chase sit empty and rely on emergency wires.* Pre-position via direct deposit instead.

## IBKR SG Deposit Methods — Empirical Matrix (2026-05-19, updated 2026-05-22)

IBKR SG account does *not* expose US ACH as a deposit method, despite IBKR US offering it. Established options ranked by total cost for ~$4k deposit:

| Route | Currency | Fees | Speed | Notes |
|---|---|---|---|---|
| **DBS USD bucket → convert SGD at DBS → PayNow SGD → IBKR → (keep SGD or IBKR FX)** | USD-source, SGD-rail, USD-end | ~1% on the DBS USD→SGD step + $2 IBKR FX commission (if converting back to USD at IBKR) | Few hours | **Current default for Warp-funded USD.** Eats the 1% for speed. Use when timing matters (margin top-up, entry urgency). |
| **DBS MCA USD bucket → SWIFT to IBKR USD** | USD end-to-end | ~SGD 30 DBS TT fee, no FX spread | 1-3 business days | **New cheap path confirmed 2026-05-22.** MCA USD bucket already auto-receives Warp without DBS conversion. Use when timing doesn't matter (scheduled monthly top-up). Pencils break-even with the 1%-spread path at ~$3k, wins clearly at $5k+. |
| **DBS PayNow SGD → IBKR → IBKR FX** | SGD-source, USD-end | ~$2 IBKR FX commission | Few hours | *Optimal when starting from native SGD at DBS.* IBKR FX is near-interbank. Only loses if you have to first convert from USD—see row 1. |
| **Chase → Wise (USD) → IBKR (USD)** | USD end-to-end | ~$6.80 Wise fee for $4k (~0.17%), instant Chase→Wise via ACH, free Wise→IBKR | Chase→Wise instant; Wise→IBKR few hours | *Theoretical optimum for USD-source.* **Currently blocked**: Chase needs US-number for new recipient adds, Warp requires US number to send Wise, US numbers annoying to maintain from SG. |
| **DBS USD TT direct → IBKR** | USD | ~SGD 30-50 DBS TT fee + correspondent deduction (~$35-55 total) | 1-3 business days | Superseded by MCA USD→SWIFT row above (same currency path, MCA explicitly named for clarity). |

### DBS MCA confirmed (2026-05-22)

Verified via mobile app screenshot: **DBS My Account 120-747738-6** is already a Multi-Currency Account. Holds SGD/GBP/JPY/USD wallets. Warp USD payroll auto-routes to the USD bucket *without* conversion at receipt. **SGD $7.50 fall-below fee is waived for under-29 account holders**, so the SGD $3k threshold is non-binding for Minh.

This means the MCA USD→SWIFT cheap-path is *already enabled*, no setup needed. The convert+PayNow leak is a *speed-vs-cost choice*, not a forced step.

### Decision rule by transfer size & urgency

| Scenario | Use | Cost | Speed |
|---|---|---|---|
| Urgent IBKR top-up (margin call risk, time-sensitive entry) | DBS USD→SGD→PayNow | ~1% (e.g. $50 on $5k) | Few hours |
| Non-urgent monthly top-up | MCA USD→SWIFT | ~SGD 30 flat | 1-3 biz days |
| Already-SGD funds at DBS | PayNow SGD direct, IBKR-side FX | ~$2 | Few hours |
| Margin pay-cycle bridge (e.g. ~$10k borrowed, paid back on next paycheck) | Just wait for Warp → MCA USD → SWIFT to repay. Interest carry @ 5.5% APR on $10k for 14 days = ~$21 — cheaper than the 1% convert leak (~$100) | ~$21 interest vs ~$100 FX | Pays itself off automatically |

**Constraint still open:** USD-native deposit path (Warp→Chase or Warp→Wise) blocked by US-number / US-address requirements. Reopening is task-tracked under credit/banking improvements. Until then, the MCA→SWIFT path is the best available USD-native option, and the convert+PayNow path stays as the fast-when-urgent escape hatch.

## Decision Log

- **2026-05-12:** Initial fee audit. ~$1k/yr leakage identified. Priority order: (1) Warp→Chase ACH, (2) currency-card matching, (3) IBKR funding path, (4) SG credit card application (see `decisions/credit-card-research.md`).
- **2026-05-19:** Mapped IBKR SG deposit methods empirically (table above). PayNow SGD + IBKR-side FX confirmed optimal for SGD-source funds; Chase→Wise→IBKR confirmed optimal for USD-source — but blocked by US-number + Chase-lockout risk. Created follow-up task to bundle US number + Chase risk + IBKR USD pipeline resolution.
- **2026-05-22:** *Margin trading context.* IBKR auto-promoted account to Portfolio Margin (PM) on the 22nd — NLV $209k, $684k BP. PM unlocks 3-10x capital efficiency on *hedged* structures (backspreads, spreads, condors); near-useless for unhedged long-equity leverage. Active small-margin test (~$4k debit) confirmed PM mechanics in practice. Established the **margin pay-cycle bridge** pattern: use IBKR margin (~$10k cap) to take quick entries without selling existing positions or waiting for salary; pay back on next Warp deposit. Interest carry @ 5.5% APR on $10k over 14 days = ~$21, cheaper than eating the 1% convert+PayNow leak (~$100) when MCA→SWIFT route is too slow. Floor rule: do not let NLV drop below $110k while holding PM-dependent structures (none currently, but will matter if call backspreads enter the book). **MCA confirmed** as already-active (account 120-747738-6, USD bucket auto-receives Warp, sub-29 fee waiver). See `ibkr-margin-status.md` for the PM mechanics breakdown.

---

*Last updated: 2026-05-22 by Carnie*
*Related: `chase.md`, `dbs.md`, `../../goals/ev/log/2026-02-05_credit-card-research.md`, `ibkr-margin-status.md`*
