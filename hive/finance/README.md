# Personal Finance

The personal financial chart. All money state, cashflows, decisions, and optimization.

This folder is organised to mirror the **CFP Board's 8 Personal Financial Planning domains** (the framework used by every CFP — both the US CFP Board and Singapore FPAS issue identical curricula under the Financial Planning Standards Board / FPSB). The benefit is the same as the FHIR move for `hive/health/`: a future CFP, accountant, or specialist advisor — or any agent reading the chart cold — can navigate it in the same shape they use for any other client. When Minh eventually hands a subset of this to a financial planner in Singapore or the US, the structure already matches the sections that planner expects.

**Default for future additions:** CFP placement is the sensible default unless Minh specifies otherwise. When new financial data lands — a new account, a tax document, a property purchase, an insurance policy, an estate decision — file it under the CFP domain it belongs to. The Index table below maps each CFP domain to its folder home. If a new data type doesn't obviously fit any existing domain, surface the gap rather than guessing; Minh can either map it or authorise a new subfolder.

**Standards stack:**
- *Organisation:* CFP Board 8 Planning Domains (FPSB-licensed; identical in US + Singapore)
- *Entity vocabulary:* ISO 20022 (`Account`, `Position`, `Transaction`, `CashFlow`, `Party`)
- *Dates:* ISO 8601 (`YYYY-MM-DD` in filenames + bodies)
- *Currency notation:* ISO 4217 codes as suffix in bodies (`100 USD`, not `$100` — except in tables where context is obvious). Existing filenames keep their current convention (`SGD1227`) for backward compat.
- *Data interchange:* best-available per source — OFX for Chase, SGFinDex / DBS native exports for DBS, Wise CSV, IBKR Flex for IBKR

**Slack channel:** `#finance` for cash/banking/tax/subscriptions, `#investing` for investments. Both route here.

*Last updated: 2026-05-26 (CFP refactor).*

---

## Index — CFP 8 Domains

| Domain | Folder | What goes here |
|---|---|---|
| **CFP-1: General Principles** (cash flow, net worth, goals) | [`general/`](general/) | Net worth tally, capital allocation, pay/income, spending, cashflow ledgers (Asuka, cash loans), receivables |
| **CFP-2: Risk Management & Insurance** | [`risk-management/`](risk-management/) | Health, travel, property, liability insurance. *Empty for now — slot exists for future policies.* |
| **CFP-3: Investments** | [`investments/`](investments/) | All investment activity, thesis, watchlist, positions, postmortems, IBKR snapshots, HUD equity, crypto |
| **CFP-4: Tax Planning** | [`tax/`](tax/) | Singapore IRAS (NOAs, returns), US IRS (future) |
| **CFP-5: Retirement Planning** | [`retirement/`](retirement/) | CPF, SRS, IBKR-as-retirement-vehicle. *Mostly empty — slot exists for when retirement-planning decisions get made.* |
| **CFP-6: Estate Planning** | [`estate/`](estate/) | Wills, trusts, beneficiaries. *Empty — slot exists.* |
| **CFP-7: Education Planning** | [`education/`](education/) | 529s, education loans, funding strategies. *Mostly empty — undergrad finished, on leave.* |
| **CFP-8: Special Situations / Behavioral** | [`special-situations/`](special-situations/) | Psychology of finance, family-finance conversations, one-off non-standard situations |

## Index — ehoy-specific (not CFP)

| Folder | Purpose |
|---|---|
| [`accounts/`](accounts/) | *Operational state of each account.* CFP doesn't standardise account-listing because it's expected to live in a planner's CRM. For our agent-driven setup, having one file per account (`dbs.md`, `chase.md`, `ibkr.md`, etc.) is load-bearing. Conceptually a CFP-1 sub-domain. |
| [`pipelines/`](pipelines/) | Data-ingestion architecture (IBKR Flex, future OFX parsers). Documentation for how `ehoy-data/raw/*` gets turned into structured numbers. |

## The Net Worth Hub

**`general/net-worth.md`** is the *canonical source of truth* for the net worth tally. Every other file (capital-allocation docs, README rough numbers, margin-status doc) references it. When numbers disagree across files, the net-worth doc is right.

This follows standard CFP-1 convention: the *net worth statement* is one of the named deliverables of CFP Domain 1, alongside the *cash-flow statement*. Both live under `general/`.

## Notable Cross-References

- *IBKR has account-state at [`accounts/ibkr.md`](accounts/ibkr.md) (account perspective: NAV, deposits, FX exposure, margin) + position-content at [`investments/`](investments/) (thesis, watchlist, snapshots, postmortems).* The two perspectives are deliberately separated per CFP convention — a brokerage is both a `CashAccount` (CFP-1) and an `InvestmentPortfolio` (CFP-3). [`accounts/ibkr-margin-status.md`](accounts/ibkr-margin-status.md) is operational state (PM tier, BP, tripwires) sitting on the accounts side.
- *Crypto.com* is *investment-primary* per Minh's framing (treated as investment vehicle, not payment rail). Lives at [`investments/crypto-com.md`](investments/crypto-com.md). When that file gets created.
- *HUD equity* is *investment-primary* (it's an illiquid equity Position). Lives at [`investments/hud-equity.md`](investments/hud-equity.md). When that file gets created.
- *Goals + EV framework* live at `../goals/ev/`. Spending-decision logs cross-reference back from [`general/`](general/) because EV is a *general heuristic for actions* (not just dollar amounts — includes signalling, opportunity costs, etc.), and CFP-1 is its conceptual home.

## Architecture & Pipelines

- *Live snapshots* (`portfolio_snapshot.py`): [`investments/snapshots/`](investments/snapshots/) (archive) + `ehoy-data/raw/ibkr/snapshots/` (fresh)
- *Full IBKR history* (Flex Web Service): [`pipelines/ibkr-flex-pipeline.md`](pipelines/ibkr-flex-pipeline.md) → `ehoy-data/raw/ibkr/ibkr-flexquery-full-history/`
- *Bank exports:* `ehoy-data/raw/dbs/`, `ehoy-data/raw/chase-bank/`, `ehoy-data/raw/wise/`
- *Architecture refs:* [`architecture/ibkr.md`](../../architecture/ibkr.md), [`architecture/1password.md`](../../architecture/1password.md)

## Related Sibling Hives

- [`hive/shopping/`](../shopping/) — physical purchases / wishlists. Outflows that *cross the threshold from "subscription/regular spend" to "discrete decision"* land here.
- `goals/ev/` — EV / decision framework. Reasoning for spending choices.

---

## History

- *2026-05-26:* CFP 8-domain refactor. Absorbed `hive/investing/` (left stub README in old location). Resolved several conflicting-numbers cases by routing to `general/net-worth.md`. Task #671.
- *2026-04-02:* Investing and shopping promoted from subfolders to sibling hives. **Partially reverted 2026-05-26** — investing folded back under CFP-3 since the new structure is more recognisable to outside professionals.
