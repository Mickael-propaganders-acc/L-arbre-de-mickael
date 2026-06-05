# Chase Bank

*US debit — reset Feb 12, 2026*

## Access

- **Programmatic:** None. Chase killed OFX Direct Connect (Oct 2022). Plaid requires business onboarding. FDX API only for registered aggregators.
- **Manual:** chase.com login — **must log in at least once a month** or account gets locked
- **International:** Hotline doesn't work for international numbers. Bank rep said to try number on back of card (unverified). No recourse from abroad.
- **Agent (Carnie):** Browser relay possible for login automation (needs cookie session)

## Data Location

```
ehoy-data/raw/chase-bank/
└── Chase6685_Activity_*.csv    # Transaction history exports
```

## Monthly Login Requirement

Chase locks accounts after ~30 days of inactivity. Since calling from Singapore is effectively impossible, this is critical.

**Cycle:** Login once per month, check balance, screenshot or note any issues.
- Set as part of recurring spend audit cadence (see `subscriptions/README.md`)

## Alternatives Research

Charles Schwab has better international support. Ask Jay about his setup. (Task #340)

## Credit Card Status

**None yet.** Researching DBS Vantage vs Altitude for Singapore card. (Task #302)

See: `decisions/credit-card-research.md` for full analysis.

---

*Last updated: 2026-03-02*
*Migrated from banks-and-cards/README.md*
