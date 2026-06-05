# Data Pipelines

Data-ingestion architecture for raw financial data → canonical representation.

This folder is *not* a CFP domain — it's an ehoy-specific concern about how `ehoy-data/raw/*` exports get parsed, normalised, and made queryable. The CFP-aligned organisation of `hive/finance/` describes *what* the data represents; this folder documents *how* it gets in.

## Index

| File | Source | Purpose |
|---|---|---|
| `ibkr-flex-pipeline.md` | IBKR Flex Web Service | Full-history XML export pipeline. Trades, cashflows, daily NAV, FX, dividends. |

## Future Files (Create When Built)

- `dbs-pipeline.md` — when DBS CSV → canonical parser exists
- `chase-pipeline.md` — when Chase CSV → canonical parser exists (Chase killed OFX Direct Connect 2022; manual CSV download)
- `wise-pipeline.md` — when Wise CSV → canonical parser exists
- `ofx-mapping.md` — once we have ≥2 OFX-style sources, document the cross-source canonical schema (account / transaction / position entities aligned to ISO 20022 + OFX)
- `sgfindex-pipeline.md` — if/when adopting SGFinDex (Singapore's gov-backed multi-source financial data API)

## Convention

When adding a new pipeline doc:
1. Document the *source* (which institution, which API/export, which credentials, where raw data lands in `ehoy-data/raw/`)
2. Document the *parser* (script location, dependencies, run command, output location)
3. Document the *canonical mapping* (which raw fields map to which ISO 20022 / canonical entities)
4. Document *gotchas* (SUMMARY+DETAIL row dedup, multi-currency normalisation, date format quirks, etc.)

See `ibkr-flex-pipeline.md` for the reference template.
