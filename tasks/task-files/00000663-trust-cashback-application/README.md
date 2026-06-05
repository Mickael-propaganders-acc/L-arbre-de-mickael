# Task #00000663: Apply for Trust Cashback credit card

## Slack Thread

Channel: #finance (C0AQ6B95UJK)
Triggering thread: https://menhguin.slack.com/archives/C0AQ6B95UJK/p1780408608587009

## Context

Companion application to task #662 (DBS Live Fresh). Trust Cashback covers the foreign-currency spend gap that DBS cards eat (3.25% FTF) and Chase Freedom Unlimited eats (3% FTF on non-USD).

**Decision matrix from #finance thread (2026-06-02):**

| Spend bucket | Card |
|---|---|
| SG online + contactless | DBS Live Fresh (5%) |
| US-billed online (United US site, Booking USD, AWS, etc.) | Chase Freedom Unlimited (1.5%, 0% FTF) |
| Foreign currency (KRW, AUD, JPY, EUR) | **Trust Cashback (0% FTF + 0.5-15% cashback)** |
| Currency transfers / pre-funding | Wise (keep existing usage) |

## Why Trust (and not Wise alone)

- Trust = MAS-licensed digital bank (StanChart 40% + NTUC FairPrice 60%, launched Sep 2022). Real bank, SDIC-insured.
- 0% FTF + Visa exchange rate on foreign spend → beats Wise's ~0.5% FX fee
- 0.5% unlimited cashback on FCY spend (Wise gives nothing)
- 15% bonus cashback on chosen category, capped S$250/qtr (S$1k/yr potential)
- Full Mastercard chargeback protection on hotel/airline disputes (Wise debit has weaker recourse)
- No annual fee, ever. No issuance fee. No monthly fee.

Wise still wins for: transfers, treasury, pre-funding currency wallet, ATM cash withdrawals when planned ahead.

## Application Flow (~10 minutes)

1. Download **Trust Bank SG** app from App Store
2. "Get started" → SingPass MyInfo auto-fills personal + income
3. Apply for Trust Cashback Credit Card (can skip the savings account if not interested, but pairing unlocks free overseas ATM)
4. Submit. Instant approval typical for MyInfo applications with verified income.
5. Apple Pay token issued immediately on approval → can spend before physical card arrives
6. Physical Mastercard ships in 5-7 days

## Bonus Category Selection

Choose **Travel** as the 15% category for ICML Korea + NeurIPS Australia trips. Covers airlines, hotels, transport.

(Other options: dining, shopping, wellness, transport, entertainment. Can change category monthly in-app.)

## Verification

- [ ] Trust Cashback approved (app notification + email)
- [ ] Allocated credit limit noted (typical S$2-10k initial)
- [ ] Category set to "Travel" (or whichever current biggest spend)
- [ ] Card added to Apple Wallet
- [ ] First test transaction posted (any S$1+ purchase to confirm activation)
- [ ] Physical card received
- [ ] Update `hive/finance/` with new card details

## Watch-outs

- **Bonus 15% only triggers** at S$2,000/mo total eligible spend for 3 consecutive months. Below that you only get base 1% local / 0.5% foreign.
- **15% capped at S$250/qtr** in the bonus category (= S$1,667/qtr spend to max it)
- **FCY base dropped from 1% to 0.5%** as of 1 Mar 2026 (was higher historically)
- Credit limit will be **smaller than DBS** initially — Trust doesn't have your 2yr transaction history. Request raise in-app after a few months of usage if needed.

## Progress

### 2026-06-02
Task created from #finance thread analysis. Companion to #662. Apply tonight alongside Live Fresh.
