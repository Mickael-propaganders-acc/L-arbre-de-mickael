# Asuka ↔ Minh Balance Tracker

*Last reconciled: 2026-05-11*
*Reconstructed in: Slack #finance thread <https://menhguin.slack.com/archives/C0AQ6B95UJK/p1778490264731209>*

## Current Status

***Asuka owes Minh: ~$6,000 USD*** *(locked 2026-05-11 after Nov rent confirmation)*

She is NOT being actively chased. Minh's standing position: *"Owed, not actively collected"* (per `hive/finance/README.md` and the Apr 2026 capital allocation doc).

## Transaction Ledger

Anchored to the major events Minh recalls. Money flows in *USD* unless noted; SGD converted at the rate effective on the transaction date.

| Date | Direction | USD | Channel | Purpose | Status |
|------|-----------|----:|---------|---------|--------|
| 2025-06-18 | Minh → Asuka | +1,000 | In-person (post psych visit) | Vyvanse meds, 1st refill, post Dr Lee consult | Loan |
| 2025-08-26 | Asuka requested | (untraced) | USDT↔SGD exchange | Asuka asked to exchange "1-5k", Minh agreed "comfortably 1-5k" | *No on-ledger evidence of completion* — see Open Q |
| 2025-11-06 | Minh → Asuka | +1,000 | In-person (SF visit Nov 21-24) | Vyvanse meds, 2nd refill ($1k cost, split in half) | Half-split → +$500 to balance |
| 2025-11-20 (~) | Minh → Asuka | +3,000 | **Physical cash** (SF meet-up) | Rent help — "first time she asked" | Confirmed by recall + Nov 23 WhatsApp "loan for rent" offer message. No digital trace (Chase/DBS/Wise/Crypto.com all clean for Nov 2025). Cash was likely carried from prior trip / pre-existing USD on hand. |
| 2025-11-21 | Asuka → Minh | −1,000 | Chase Zelle (Yuxi Zheng `BAClnqh60508`) | Repayment (likely Jun 2025 meds settled) | Confirmed in Chase 6685 |
| 2026-02-02 | Minh → Asuka | +4.20 | Chase Zelle (test) | Small test, negligible | Confirmed in Chase 6685 |
| 2026-02-04 | (psych visit) | — | — | 3rd Dr Lee visit, Rx for stockpile that gets handed off in Apr | (not a transfer) |
| 2026-04-?? | Minh → Asuka | +1,000 | In-person (ICLR Rio → SF meet-up) | Vyvanse meds from Feb stockpile, 3rd handoff (split in half) | Half-split → +$500 to balance |
| 2026-04-02 | Minh → Asuka | +3,000 | Chase Zelle (2× $2k + $1k, JPM99CBJ5L2R + JPM99CBLH4JT) | Rent help (2nd rent transfer) | Confirmed in Chase 6685 |
| 2026-05-03 | Minh → Asuka | +1,493 | DBS PayNow to "ryunuck" (SGD 2,000) | Rent help / cash flow | Confirmed in DBS |
| 2026-05-04 | Minh → Asuka | +1,500 | Chase Zelle (JPM99CFKAPQX) | Rent help | Confirmed in Chase 6685 |
| 2026-05-05 | Asuka → Minh | −4,015 | Nexo → Crypto.com (ERC20 USDT, 2 deposits: 4000.63 + 14.64) | Bulk repayment | Confirmed in Crypto.com (already deployed: $3k → SOL, $1k → WLD) |

## Reconciled Total

| | USD |
|---|---:|
| Jun 2025 meds | +1,000 |
| Nov 21 2025 Zelle from Asuka (settles Jun meds) | −1,000 |
| **Nov 20 2025 cash for rent** | **+3,000** |
| Nov 2025 meds (half-split rule) | +500 |
| Apr 2 2026 rent (Chase Zelle, $2k + $1k) | +3,000 |
| Apr 2026 meds (half-split rule, Feb-stock handoff) | +500 |
| May 3 2026 DBS PayNow (SGD 2k → USD) | +1,493 |
| May 4 2026 Chase Zelle | +1,500 |
| May 5 2026 USDT crypto inflow (Asuka → Minh) | −4,015 |
| **Outstanding balance** | **+5,978 (≈ $6,000)** |

## Cross-checks

**Apr 13 2026 documented baseline:** `capital-allocation/2026-04-capital-allocation.md` notes *"Asuka repayment | ~$4,000 USD | $3k owed + $1k long-term loan | Tuesday Apr 15 meeting (expected)"*. The Apr 15 repayment did NOT show up in any ledger.

Reconciling:
- *Scenario B baseline at Apr 13:* +$500 Nov meds + $3k Apr rent = $3.5k. Doc said $4k. *Reconciles within $500.* The "$1k long-term loan" line is consistent with rounded meds/admin balance.
- *Scenario A baseline at Apr 13:* +$3.5k Nov + $3k Apr = $6.5k. Doc said $4k. *Does NOT reconcile* — would be $2.5k short.

*The Apr 13 doc you wrote yourself is more consistent with Scenario B.* Doesn't disprove the Nov $3k cash event, but it didn't make it into your contemporaneous notes.

## Open Questions

1. ~~**Nov 2025 $3k cash for rent — did it happen?**~~ → **Resolved 2026-05-11: YES, physical cash given at SF meet-up Nov 20.** Crypto.com app history checked (screenshots in Slack #finance) — zero outbound to Asuka 2024-2025. Chase Nov 2025 only had the hotel charges. So Nov $3k was off-rail cash (likely USD bills carried from prior trip). Now baked into ledger as Scenario A.
2. **Aug 26 2025 USDT↔SGD exchange — completed or not?**
   - WhatsApp: Asuka asked, Minh said "comfortably 1-5k rn", offered to forward + settle USDT later
   - No on-ledger evidence in DBS or Chase Aug-Sep 2025
   - Could be an "off-rail" exchange that completed in person — would reduce Asuka's debt
3. **Nov 2025 meds split — full $1k or half?**
   - Your stated rule: "idm splitting bc i used some of the meds, or fronting all"
   - Working assumption: $500 (half-split). If you decide to forgive the other half = no change. If you decide to ask for full $1k: add $500.
4. **Apr 2026 meds split — same as Nov.**

## Cross-references

- WhatsApp archive (Feb 2025 – May 2026): `ehoy-data/raw/whatsapp/WhatsApp Chat with Asuka/_chat.txt`
- X DM archive: `ehoy-data/raw/x/dms-2758050649-2026-05-11.json`
- Chase 6685 transactions: `ehoy-data/raw/chase-bank/chase-6685-merged.csv`
- DBS transactions: `ehoy-data/raw/dbs/dbs-transaction-history-export/dbs-merged.csv`
- Crypto.com inflow (May 5): visible via `crypto-com-app` skill, `npx tsx scripts/trade.ts history`
- Psych visits (gmail): emails from `joanne@psychwellnesscentre.com` (3 confirmations, Jun 18 / Nov 6 / Feb 4)
- Apr 2026 capital allocation doc: `capital-allocation/2026-04-capital-allocation.md`
- Prior tracking note: `pay/README.md` (had the "❓ Unknown Yuxi $1k Zelle" item, now resolved: Nov 21 = June meds settlement)

## Decision Log

- 2026-05-11: Reconstructed the full ledger from WA + X DMs + Chase + DBS + Crypto.com. Established Scenario A/B framework pending Nov $3k cash verification.
- 2026-05-11: Refined meds attribution — your rule is "$1k per visit, Nov + Apr split half/half." June 2025 = full $1k loan (settled Nov 21).
- 2026-05-11: **Nov 2025 $3k cash for rent confirmed.** Crypto.com app history reviewed — no Asuka outbound 2024-2025, so not crypto. Chase clean. Physical cash at SF meet-up Nov 20. Scenario A locked. **Final balance: ~$6,000 owed.**
