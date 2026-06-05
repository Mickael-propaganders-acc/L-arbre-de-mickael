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

## Known Constraints

### US address required for payroll/deposit switching (2026-05-22)

**Status:** active
**Symptom:** Attempted to switch HUD payroll deposit from DBS USD (SG) to Chase USD. Deposit portal blocked the switch — required a US residential address tied to the account.
**Affects:** Any inbound payroll/ACH routing to Chase while Minh is SG-based without a stable US lease.
**Mechanism:** Chase (and many US payroll portals) verify deposit destination against the account holder's address of record, which must be a US residential address. Mail-forwarding services sometimes work but can fail credit-bureau-style address verification.
**Workaround options (not yet tested):**
- Mail-forwarding / virtual address (Earth Class Mail, Anytime Mailbox, friend's address) — hit-or-miss depending on portal verification strictness
- Wise USD account — provides US ACH routing details without US address; works for some payroll, not all
- Schwab — flagged below as having better international support; ask Jay
**Net effect:** Keeping HUD payroll on DBS USD is the current default. This is actually *better* for SG property/mortgage docs (TDSR paper trail lands directly in SG bank), worse for US tax simplicity. Revisit if Minh ever gets a stable US address or wants to optimize US-side.

## Alternatives Research

Charles Schwab has better international support. Ask Jay about his setup. (Task #340)

## Credit Card Status

**None yet.** Researching DBS Vantage vs Altitude for Singapore card. (Task #302)

See: `decisions/credit-card-research.md` for full analysis.

---

*Last updated: 2026-03-02*
*Migrated from banks-and-cards/README.md*
