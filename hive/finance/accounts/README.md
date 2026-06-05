# Accounts

One file per account. Each file is the canonical operational reference for that account: identifiers, wire details, access patterns, fee structure, balance-update cadence, agent access notes.

This folder isn't a CFP domain — it's an ehoy-specific accounts directory under CFP-1. Conceptually maps to ISO 20022's `Account` entity.

## Index

| File | Account | Type | Currency | Purpose |
|---|---|---|---|---|
| `dbs.md` | DBS My Account 120-747738-6 | Bank (SG) | SGD | Primary Singapore banking, payroll inbound from HUD via Warp |
| `chase.md` | Chase 6685 + 5728 | Bank (US) | USD | US debit + US credit card |
| `ibkr.md` | IBKR U8031757 | Brokerage | Multi (base USD) | Primary investment account. *State perspective; positions live in `../investments/`* |
| `ibkr-margin-status.md` | IBKR U8031757 | Brokerage operational | USD | PM tier, BP, tripwire logic. Updated when margin status changes. |
| `fee-management.md` | Cross-account | Operational | — | Fee leakage audit + payment-rail decision matrix |

## Future Files (Create When Used)

- `wise.md` — Wise multi-currency account (you have an active balance; create when you next touch the data)
- `crypto-com.md` — Crypto.com as a *cash equivalent* — but Minh's stated framing is investment-primary, so the canonical home is `../investments/crypto-com.md`. Cross-ref only if needed.
- `nexo.md` — if you reactivate Nexo
- `hud-equity.md` — illiquid equity. Canonical home is `../investments/hud-equity.md` (investment-primary).

## Convention

Each account file follows the same rough shape:
1. Identifiers (account number, SWIFT, currency)
2. Access (login URL, app, programmatic access status, agent access notes)
3. Wire / transfer details (incoming + outgoing instructions)
4. Fee structure
5. Recent operational notes (lockouts, switches, etc.)

State / balances should *not* be embedded here — they go in `../general/net-worth.md`. This file documents *how to operate* the account, not *what's currently in it*.
