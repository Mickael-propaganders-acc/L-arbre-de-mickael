# DBS Multiplier — Salary Routing Suggestion

*Status: suggestion / parked — not actively pursued. Captured from #finance thread 2026-05-25, parked 2026-06-04.*

## TL;DR

DBS Multiplier salary leg has been **broken since March 2026** because incoming pay is now arriving as SWIFT FX wires ("TRF FT…MB…") instead of GIRO with a `SAL` code. To fix it, payroll would need to land in SGD via an SG payroll rail (Deel / Remote / DBS Remit GIRO code 22) — not a US-entity SWIFT wire.

**Note:** IBKR USD cash already pays ~3.13% (BM − 0.5%) above the $10k threshold once NAV ≥ USD 100k. That is *almost as good* as anything DBS Multiplier would unlock on the small SGD float currently held, so this is low priority.

## Finding (from DBS history, export 11 May 2026)

```
Jan–Feb 2026: credits tagged "SALA" → DBS recognized as SALARY
  - 26 Feb: SGD 8,386.43  "ICT 20260226ISPTSGSGBRT0123439 ... SALA"
  - 12 Feb: SGD 8,367.84  "ICT 20260212ISPTSGSGBRT0122987 ... SALA"
  -  3 Feb: SGD 8,445.52  "ICT 20260202ISPTSGSGBRT0034725 ... SALA"
  - 15 Jan: SGD 8,546.43  "...SALA"

Mar 2026 onwards: NO more "SALA" credits.
  All inflows now arrive as "TRF FT...MB..." (inbound FX wires from IBKR or Wise relays)
  → DBS does NOT categorize these as salary.
```

Looks like the payroll route changed in March (employer switch / direct US-entity SWIFT). Since then, Multiplier has been earning **base rate only (~0.05% p.a.)** on the SGD float — fine in absolute terms (cents on ~S$1–3k average balance), but the infra is broken.

## The Rule (formalised)

DBS doesn't care where the employer is — it cares **how the funds arrive**. To count as salary income for Multiplier, the inbound transaction needs:

1. Hit an SGD-denominated DBS/POSB account (not USD).
2. Arrive via GIRO / FAST / PayNow (not SWIFT MT103 wire).
3. Carry GIRO transaction code `SAL` / `PAY`, *or* a description containing `SALARY` / `PAYROLL` / `COMMISSION` / `BONUS`.

US entity paying directly via SWIFT wire → fails. Shows as `TRF FT…MB…` with no SAL code → treated as a generic credit.

## Ways US-Entity Pay Can Still Qualify

- **SG payroll provider** (Deel / Remote / Multiplier-the-company / Papaya) processes GIRO with code 22. The Jan–Feb `ISPTSGSG` prefix suggests this is what was happening previously. → Ask HUD / OpenClaw HR whether SGD payroll routing is available.
- **Wise SGD → DBS via FAST.** Can carry a salary tag if labelled correctly, but hit-or-miss; DBS has historically rejected most Wise/Revolut salary credits. The Mar+ `TRF FT…MB…` entries are this pattern and are not recognized.
- **DBS Remit / Pay-To-DBS** with GIRO code 22 in the payment file (HR-side configuration).

## Why This Is Parked

- Liquid SGD float averages ~S$1–3k (per May 2026 capital allocation snapshot). Even at the 4.10% top tier on first S$100k, S$3k → ~S$120/yr. Bonus interest only applies to balance actually held at DBS — and almost everything is deployed in IBKR.
- Multiplier requires (a) salary leg fixed, (b) ≥ S$500/mth on a DBS card (DBS Live Fresh in flight, helps), (c) ideally DBS investments / insurance — both worse than IBKR.
- **IBKR USD cash pays 3.13%** on cash above $10k once NAV ≥ USD 100k. Zero hoops. That's already the high-yield home for the USD pile. Don't move it.
- SGD float at S$1–3k: even 4% is ~S$5–10/month. Not worth the operational tax.

## When To Revisit

Only worth re-opening if either of these becomes true:

- Planning to hold ≥ S$30–50k SGD float at DBS (not deployed to IBKR).
- Payroll rail naturally changes back to an SG-side provider (Deel / Remote / etc.) and the `SALA` tag comes back for free — at which point Multiplier becomes a "tick the boxes already partly ticked" exercise rather than a re-architecture.

## Action If Pursued

1. Ask HUD / OpenClaw HR: can payroll route via Deel / Remote / Papaya in SGD with GIRO code 22 (or DBS Remit Pay-To-DBS)?
2. If yes, re-route 1 month and verify the next DBS statement shows `SALA` again.
3. Pair with DBS Live Fresh ≥ S$500/mth (task 662) → "income + 1 category" tier.
4. Skip DBS insurance / investments. Don't degrade product mix to chase bonus rate.

---

*Source: #finance Slack thread, 2026-05-25. Captured at user request 2026-06-04.*
