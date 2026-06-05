# Personal Finance

Personal banking, credit cards, taxes, spending analysis, reimbursements, and subscriptions. All spending decisions are subordinate to the EV framework (now at `metrics/ev/`).

**Monthly burn:** ~SGD 172/mo (~USD 130) — as of Mar 2026 audit
**Slack channel:** `#finance`

> **Split rationale (2026-04-02):** Investing and shopping were promoted from subfolders here to their own hive-level peers (`hive/investing/`, `hive/shopping/`) to match the 1:1 Slack channel ↔ hive folder mapping. Finance, investing, and shopping are genuinely different cognitive domains — you think about portfolio allocation differently than credit card optimization differently than product purchases. If this split causes more friction than clarity, merge them back. The git history preserves everything.

---

## Sections

| Area | What's There |
|------|-------------|
| [Banks](banks/) | DBS (primary, SG) + Chase (US debit) |
| [Subscriptions](subscriptions/) | Active subs, audit log, spending analysis history |
| [Pay](pay/) | Salary, backpay, reimbursements |

## Sibling Domains (formerly subfolders)

| Domain | Location | Slack |
|--------|----------|-------|
| Investing | [`hive/investing/`](../investing/) | `#investing` |
| Shopping | [`hive/shopping/`](../shopping/) | `#shopping` |

## Quick Reference

- **Hourly rate:** S$100/hr (S$800/day focused) — see `metrics/ev/ev-framework.md` for full tables
- **Friction multiplier:** 2-3x for ADHD context-switch overhead
- **Capital opportunity cost:** Aggressive — idle cash loses real money

## Net Worth Tally (Rough — as of 2026-04-08)

*Snapshot, not audited. See task #618 for detailed itemization due May 8.*

### Assets

| Account | Amount | Currency | ~USD | Notes |
|---------|-------:|----------|-----:|-------|
| IBKR portfolio | $99,902 | USD | $99,902 | 32 positions, net liq. See `investing/snapshots/` |
| DBS savings | ~$5,000 | SGD | ~$3,750 | Rough estimate |
| Chase checking | ~$2,500 | USD | ~$2,500 | From recent statement |
| Crypto.com | S$1,584 | SGD | ~$1,190 | 4,719 WLD tokens |
| HUD equity | 150k shares | — | ~$1.7M pref | Illiquid. 83(b) filed at $0.005/share. See pay/ |
| **Liquid total** | | | **~$107,300** | Excludes equity |

### Receivables

| From | Amount | Status |
|------|-------:|--------|
| Asuka | ~$4,000 | Owed, not actively collected |
| Kei | Claude API credits | On-request access, from backed-out O1 bet |
| HUD backpay (Mar-Jun 2025) | ~$26,000 | Expected starting Apr 13, 2026. See pay/ and `2026-04-capital-allocation.md` |
| HUD reimbursements | ~$25,257 | Submitted to CEO, pending |

### Liabilities

| Item | Amount | Notes |
|------|-------:|-------|
| Student loan | ~S$30,000 (~$22,500) | Minimum repayments; parents likely to cover |
| Debt to Chavez | ~S$5-10k | ~5 years old, informal "if you ever pay me back" — Minh helped him get job offers since, not pressing |
| Negotiation professor (Michael Schaerer, SMU) | ~$10,550 USD | Success-fee for HUD salary/equity negotiation. Itemized in `pay/2026-04-capital-allocation.md` |
| YA 2026 tax | S$4,710 | Filed Apr 9, 2026 |

### Other Context

- Parents willing to help with first house down payment
- Savings rate ~50% gross ($150k/yr target on ~$300k HH income)
- Runway: ~2 years if fully liquidated (task #617)
- SRS contribution decision deferred to Sep 2026 (cron set)

## Emergency Fund / Liquidity Architecture (2026-04-13)

*Derived from actual stress-testing (Asuka rent fronting, cross-border moves) rather than the generic "3-6 months" rule.*

**Design philosophy:** Distribute across tiers and geographies. Keep checking balances deliberately low (fraud/compromise risk). The emergency fund isn't one account — it's the full stack below.

| Tier | Assets | ~USD | Access Time | Notes |
|------|--------|-----:|-------------|-------|
| 0 — Cash | Physical cash | ~$1,500 | Instant | No app, no network, no bank hours. Keep ~$500-1k when crossing borders |
| 1 — Checking | DBS (~S$5k) + Chase (~$2.5k) | ~$6,250 | 0-1 day | Both work in US and SG. Primary buffer. |
| 1.5 — Credit | Chase credit card + parents' emergency card | ~$2,500+ | Instant | Break-glass only. Parents' card never used — pure insurance. |
| 2 — Near-liquid | Crypto.com (~S$1.5k) | ~$1,190 | 1-2 days | Volatile; don't count as emergency money |
| 3 — Brokerage | IBKR portfolio | ~$100k | 3-5 days | Never liquidate under duress — that's what Tiers 0-1.5 prevent |

**Effective instant liquidity:** ~$10k+ (cash + checking + credit lines) before touching brokerage.

**Insurance layer:** Overseas health insurance covers the scariest US-side tail risk (medical). Between this and the parents' card, the two most expensive emergencies (medical abroad + total card lockout) are covered independently of liquid cash.

**Main predictable drain:** Asuka occasionally needs rent fronted. Even after absorbing this, balance stays ~$3k+ — the actual stress test of the system, and it passes.

**Target (July 2026):** Pad Chase to ~$5k when income allows. Optimization, not gap-filling — current setup is robust.

## Audit Cadence

- **Monthly (1st):** DBS CSV export, subscription scan, Chase login
- **Quarterly:** Full subscription audit + review
- **Ad hoc:** IBKR portfolio snapshot (via Carnie or `portfolio_snapshot.py`)

## Data Sources

- **DBS transaction CSVs:** `ehoy-data/raw/dbs/` (SG — 6mo rolling exports)
- **DBS PDF statements:** `ehoy-data/raw/dbs/DBS_POSB Consolidated Statement_*.pdf`
- **Chase transaction CSVs:** `ehoy-data/raw/chase-bank/` (US — ad hoc exports)
- **Portfolio snapshots:** `investing/snapshots/`

## Related

- [EV Framework](../../metrics/ev/ev-framework.md) — the philosophy and decision stack (moved to `metrics/ev/`)
- [EV Calculations Log](../../metrics/ev/log/) — individual analyses including credit card research, kei bet (moved to `metrics/ev/log/`)
- [EV Metric Definition](../../metrics/ev/METRIC.md) — what we're measuring and how

---

*Consolidated: 2026-03-02 | Restructured: 2026-03-04*
