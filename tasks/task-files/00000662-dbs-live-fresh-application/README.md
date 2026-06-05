# Task #00000662: Apply for DBS Live Fresh credit card (after NOA arrives)

## Slack Thread

Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1778611627632719
Channel: C08HLS8N831 | thread_ts: 1778611627.632719

Triggering message: https://menhguin.slack.com/archives/C08HLS8N831/p1778619799316729?thread_ts=1778611627.632719

## Context

Minh is on the hunt for an SGD credit card. Original framing was miles/perks for travel. Reframed during the thread:

- Flights already go on Chase Freedom Unlimited → frequent flyer miles less relevant on SG side
- No lounge use (Singapore base = home, no airport hotel use)
- *Real value of the card = liquidity ballast.* The S$10k Apple Store purchase coinciding with MiniMax/Zai IPO buys created a 30-day mistiming cost — credit card float would have closed that gap.
- Secondary value = cashback on existing spend

Spend analysis (May 13 2026, 9 full months of dbs-merged.csv covering Aug 2025 – Apr 2026):

| Card | Annualized cashback | Net Y2+ (AF S$192.60) |
|------|---------------------|------------------------|
| DBS Live Fresh | S$360.25 | S$167.65 if AF charged; S$360 if waived via callback |
| POSB Everyday | S$117.37 | S$117.37 (AF auto-waived at S$10k/yr spend, easily hit) |

Live Fresh wins on:
- Cashback (~3x gross, ~S$50/yr ongoing minimum)
- *Credit limit tier* — Visa Signature (S$30-70k typical) vs Everyday's Visa Classic (S$10-30k typical)

The Visa Signature tier is the decisive factor. Liquidity headroom >> cashback delta.

## Why "wait for NOA"

DBS uses IRAS Notice of Assessment (NOA) via Myinfo to confirm income and allocate the credit limit. For HUD's USD employment income, manual declaration would work but produces a more conservative initial allocation. Waiting for NOA via Myinfo = max allocated limit ("top of the income band").

Singapore tax timeline:
- YA2026 covers 2025 calendar-year income
- Filing deadline was Apr 18 2026 (online) — past
- IRAS issues NOA in batches May–Sep
- Cases with overseas employment income (Minh's HUD pay) typically take longer than auto-included locals → realistic window Jun–Jul 2026, possibly Aug

Reminder set for Jun 13 2026 to check Myinfo for NOA arrival.

## Prerequisites

- [ ] Confirm tax return for YA2026 was actually filed (check IRAS account or Minh confirmation)
- [ ] Live Fresh AF Y2+ strategy: plan to call DBS for waiver, or accept the S$192.60 charge (still net positive)
- [ ] Optional: Trust Bank Cashback card application as separate task — covers overseas spend with 0% FTF (decision to bundle or split applications TBD)

## Application Flow

1. Open DBS digibank app on phone
2. SingPass / Myinfo into the app — should pull latest NOA + employment + address
3. Credit Cards → Apply → DBS Live Fresh Card
4. Confirm Myinfo data; supplement with HUD payslip(s) if asked
5. Submit. DBS gives instant approval in most cases.
6. Note the allocated credit limit — if below S$30k, request raise immediately (DBS app or call)

## Verification

- [ ] Live Fresh card approved (notification in DBS app + email)
- [ ] Allocated credit limit ≥ S$30k (request raise if not)
- [ ] Physical card received by mail
- [ ] Card added to Apple Wallet
- [ ] First transaction posted successfully
- [ ] Apple Pay default switched from DBS debit (4284-2500-0129-7670) to Live Fresh credit
- [ ] Update `hive/finance/` to reflect new card + credit line

## Watch-outs

- *Excluded MCCs* — Booking.com, United Air, charities, insurance, hospitals do NOT earn the 5% cashback. Don't expect cashback on travel spend; that's what Chase Sapphire (post-upgrade) is for.
- *S$800/mo minimum* — Live Fresh drops to 0.3% if monthly spend is below S$800. Minh hit this 9/9 months in CSV, but watch for thin months in SG-only periods.
- *AF Y2+* — set calendar reminder for ~11 months post-approval to call DBS and negotiate waiver.

## Progress

### 2026-05-13
Task created from Slack thread analysis. Waiting on IRAS NOA. Cron reminder set for 2026-06-13 to check Myinfo.
