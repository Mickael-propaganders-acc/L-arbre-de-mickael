# CFP-5: Retirement Savings & Income Planning

The CFP Board's fifth planning domain. Covers:
- *Singapore CPF* (Central Provident Fund) — mandatory + voluntary contributions, allocation across Ordinary / Special / MediSave accounts
- *Singapore SRS* (Supplementary Retirement Scheme) — voluntary tax-deferred. **Decision: skip for YA2027** — full analysis at [`../tax/sg/srs-decision.md`](../tax/sg/srs-decision.md). Annual revisit in Sep/Dec; trigger conditions for revisit are documented in the decision doc.
- *IBKR as de facto retirement vehicle* — since you have no 401k/IRA equivalent and don't plan to contribute to SRS yet, the brokerage *is* the retirement vehicle. Strategy decisions about it belong here when retirement-framed, in `../investments/` when investment-framed.
- *Retirement projections* (FIRE math, target nest-egg sizing)

*Mostly empty for now.* Create files as decisions get made.

## Default Files (When Populated)

- `cpf-strategy.md` — current CPF balance, contribution rate, voluntary top-up analysis
- `srs-decision.md` — SRS yes/no/how-much (or symlink/ref to `../tax/sg/srs-decision.md`)
- `projections.md` — FIRE math, target net worth, withdrawal-rate analysis
- `retirement-vehicle-mapping.md` — which accounts are retirement-tagged vs liquid (for the IBKR-as-retirement case)

## Cross-References

- *Net worth tally* at `../general/net-worth.md` should explicitly tag the retirement-vehicle portion when CPF/SRS gets material enough.
- *Tax-side of SRS* lives at `../tax/sg/srs-decision.md`.
