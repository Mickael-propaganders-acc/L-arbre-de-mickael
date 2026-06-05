# CFP-1: General Principles of Financial Planning

The CFP Board's first planning domain. Covers:
- *Net worth statement* (the canonical tally — at `net-worth.md`)
- *Cash flow statement* (monthly burn, income, savings rate)
- *Financial goal-setting* (links to `../../goals/ev/`)
- *Income tracking* (in `pay/`)
- *Spending tracking* (in `spending/`)
- *Cashflow ledgers* (Asuka balance, cash loans, receivables — non-standard but they belong here per the ISO 20022 `CashFlow` entity)

## Index

| File / folder | Role |
|---|---|
| `net-worth.md` | **Source of truth for net worth.** Other files reference this, not the other way around. |
| `asuka-balance.md` | Bidirectional Asuka ↔ Minh balance ledger. Locked figure: see file. |
| `cash-loans-log.md` | Off-rail flows (physical cash, in-person USDT, IOU) that don't show in any bank trail. |
| `capital-allocation/` | Monthly snapshots of capital deployment — historical record, *not* current state. |
| `pay/` | HUD pay + reimbursements + travel receipts. The income-side of CFP-1 cash flow. |
| `spending/` | Subscriptions, big purchases, spending analyses. The outflow-side. |

## Net Worth Source Of Truth

The current net worth tally lives in `net-worth.md`. Every other file that references current liquid totals, current Asuka balance, current HUD equity valuation, etc. should *link to net-worth.md* — never restate. This is the rule that prevents the conflicting-figures problem that motivated the 2026-05-26 refactor.

If you're writing a new file and need a current number, either:
1. Pull the number from `net-worth.md` and link, OR
2. If the file is a *dated snapshot* (capital-allocation, postmortem, daily review), restate the number with the date AND note that net-worth.md may have a fresher figure.

## EV Framework Cross-Reference

Spending and capital-allocation decisions are framed through the EV framework at `../../goals/ev/`. That's the *reasoning* layer — this folder is the *bookkeeping* layer. They link, they don't merge.
