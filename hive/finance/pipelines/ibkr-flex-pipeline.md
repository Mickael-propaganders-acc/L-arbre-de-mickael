# IBKR Flex Pipeline — Reference

*Created 2026-05-25.*

Full-history IBKR data pipeline for entry-cohort returns, sector attribution, deposit XIRR, and dividend reconciliation. Lives separately from the live-snapshot pipeline (`portfolio_snapshot.py`) because it pulls from a different IBKR surface (Flex Web Service, not TWS/Gateway API) and answers different questions.

**Slack channel:** `#investing` (analyses), `#finance` (deposit/cashflow questions)

---

## What This Pipeline Is For

The TWS/Gateway API only gives you *current-session* fills and *current-snapshot* positions. To answer questions like:

- "What's my return on the SNDK lots I bought in Feb vs Apr?"
- "How much have I actually deposited into IBKR YTD, broken down by month?"
- "What's the XIRR on deposits made in Q4 2025 vs Q1 2026?"
- "What sectors am I most exposed to, weighted by realized + unrealized P&L?"
- "How much have I lost to FX conversion costs across SGD→USD/EUR/HKD/JPY trades?"
- "Daily equity curve since account opening — drawdown, MAR ratio, etc."

…you need persistent trade-level + cashflow-level history. That's what the Flex Web Service delivers, and what this pipeline captures and parses.

## Architecture

```
1Password "IBKR Flex Query"           (Personal - Safe vault)
        ├── credential (concealed)     → Flex Web Service token
        └── Query ID.query_id          → 1520095 (Activity Flex)
                  │
                  ▼ op read
ibkr-flexquery-full-history-export.py  (skills/ibkr/scripts/, on behemoth)
                  │
                  ├── SendRequest  → ReferenceCode
                  └── GetStatement → poll until XML ready
                  │
                  ▼
ehoy-data/raw/ibkr/ibkr-flexquery-full-history/
        ├── ibkr-flexquery-full-history_<YYYYMMDD-HHMMSS>.xml    (~10 MB)
        └── ibkr-flexquery-full-history_latest.xml                (symlink)
                  │
                  ▼ (downstream parsers — TODO)
        SQLite / Parquet derived tables
                  │
                  ▼
        Analysis notebooks in hive/finance/investments/analyses/ (TBD)
```

**Where things live:**
- *Script*: `skills/ibkr/scripts/ibkr-flexquery-full-history-export.py` (Behemoth only — `op` CLI must be signed into personal account)
- *Raw output*: `~/local/ehoy-data/raw/ibkr/ibkr-flexquery-full-history/` (gitignored — contains PII)
- *Architecture docs*: [architecture/ibkr.md](../../architecture/ibkr.md#flex-web-service--full-account-history-custom-added-2026-05-25)
- *Query template editor*: IBKR Client Portal → Performance & Reports → Flex Queries → Activity Flex Query "ehoy-full-history"

## Running a Pull

```bash
# One-off, with quick summary:
ssh minh-macbook-pro-behemoth \
  'python3 ~/.openclaw/workspace.node-mode-active/skills/ibkr/scripts/ibkr-flexquery-full-history-export.py --summary'

# Silent (suitable for cron):
ssh minh-macbook-pro-behemoth \
  'python3 ~/.openclaw/workspace.node-mode-active/skills/ibkr/scripts/ibkr-flexquery-full-history-export.py'
```

Constraints:
- IBKR rate limit: 1 req/sec, 10 req/min per token
- Activity Flex data only refreshes once daily at close of business (US) — no benefit to pulling >1×/day
- Token expires 2027-05-25 (1y from creation); rotate via Client Portal → Flex Web Service Configuration
- *Each pull is a fresh full snapshot of the last 365 calendar days* — not incremental. Older data outside that window is *not* recoverable via Flex (IBKR cap). For pre-2025-05-23 data, fall back to monthly Activity Statements (manual download from Client Portal, separate path).

## Data Dictionary

Top-level XML structure:
```xml
<FlexQueryResponse queryName="ehoy-full-history" type="AF">
  <FlexStatements count="1">
    <FlexStatement accountId="U8031757" fromDate="..." toDate="..." period="Last365CalendarDays">
      <!-- ~50 sections, ~20 typically non-empty for this trading style -->
    </FlexStatement>
  </FlexStatements>
</FlexQueryResponse>
```

### Sections (in order of typical row counts)

| Section | Typical rows | Purpose | Notes |
|---------|-------------:|---------|-------|
| `ConversionRates` | ~12k | Daily FX rates for every currency touched | Needed to USD-normalize multi-currency transactions across time |
| `PriorPeriodPositions` | ~5k | Carry-forward positions from before report start | For continuity when stitching multiple Flex pulls |
| `StmtFunds` | ~1.5k | Statement of Funds — master cash ledger reconciling every movement | Per-currency, ordered chronologically |
| `Trades` | ~1.3k mixed | **5 row types**: `Trade` (fills), `Order`, `Lot`, `SymbolSummary`, `AssetSummary` | See parsing gotcha below |
| `FxTransactions` | ~600 | FX conversion events (SGD↔USD, etc.) | Needed for currency P/L attribution |
| `UnbundledCommissionDetails` | ~270 | Per-fill commission breakdown (clearing, exchange, regulatory) | Granular cost analysis |
| `SalesTaxes` / `TransactionTaxes` | ~270 each | Tax components on trades (SG, HK stamp duties etc.) | Per-jurisdiction |
| `EquitySummaryInBase` | ~260 | **Daily NAV time series** in base (USD) | The equity curve. ~98 fields per row covering cash, stock, options, accruals, divs, etc. |
| `OpenPositions` | ~160 | Current open positions at report end-date | Includes options + zero-qty entries |
| `CashTransactions` | ~100 | Deposits, withdrawals, dividends, withholding tax, fees | **Filter `levelOfDetail=='DETAIL'`** — see gotcha |
| `MTMPerformanceSummaryInBase` | ~80 | Mark-to-market performance per symbol | Period total |
| `FIFOPerformanceSummaryInBase` | ~75 | FIFO-based realized P/L per symbol | Period total |
| `SecuritiesInfo` | ~70 | Static security reference data (description, ISIN, listingExchange) | Enrichment lookup table |
| `ChangeInDividendAccruals` | ~65 | Dividend accruals and reversals | For dividend reconciliation |
| `MTDYTDPerformanceSummary` | ~60 | Month-to-date / year-to-date P/L per symbol | Period perspectives |
| `CashReport` | ~7 | Cash balance summary by currency | End-of-period |
| `FxPositions` | ~6 | Open FX positions | Multi-currency cash holdings |
| `OptionEAE` | ~2 | Options exercise/assignment events | Sparse for now |

Empty sections (despite being enabled — IBKR quirks or genuinely no activity):
- `AccountInformation` — known IBKR bug with `Last N Days` periods; section is enabled but ships empty. Account number is available in `accountId` attribute on every other row anyway.
- `ChangeInNAV` — only populates on Monthly/Quarterly/Annual period types. `EquitySummaryInBase` covers same data daily.
- `CorporateActions`, `Transfers`, `ComplexPositions`, `SLB*`, `HKIPOSubscriptions`, `CFDCharges`, `StockGrantActivities`, `DebitCardActivities`, `MutualFundDividendDetails`, `HardToBorrowDetails`, `IBGNoteTransactions`, `IncentiveCouponAccrualDetails`, `PendingExercises`, `TierInterestDetails` — no activity in account, expected empty for this trading style.

### Parsing Gotchas

**1. CashTransactions ships duplicate SUMMARY + DETAIL rows.**
Each cashflow appears twice with different `transactionID` and different `dateTime` format. Always filter:
```python
detail = [x for x in cash_transactions if x.get('levelOfDetail') == 'DETAIL']
```
If you skip this, totals double-count. Found the hard way 2026-05-25 (initially reported $188k of deposits when true was $94k).

**2. Trades container has 5 row tag types.**
```python
fills          = [c for c in trades if c.tag == 'Trade']           # individual executions
orders         = [c for c in trades if c.tag == 'Order']           # placed orders
lots           = [c for c in trades if c.tag == 'Lot']             # FIFO-matched closed lots
symbol_sums    = [c for c in trades if c.tag == 'SymbolSummary']   # per-symbol aggregates
asset_sums     = [c for c in trades if c.tag == 'AssetSummary']    # per-asset-class aggregates
```
For entry-cohort analysis use `Trade`. For closed-position realized P/L use `Lot`.

**3. Multi-currency normalization.**
Every row has `currency` (native: USD/SGD/HKD/JPY/EUR) and `fxRateToBase` (multiplier to USD).
```python
usd_amount = float(row.get('amount', 0)) * float(row.get('fxRateToBase', 1))
```
The `fxRateToBase` is *as-of the row's date*, not today. Don't reuse one row's fxRate for another row.

**4. Date format.**
`fromDate` / `toDate` / `tradeDate` etc. are `YYYYMMDD` (no separators).
`dateTime` is `YYYYMMDD;HHMMSS` (semicolon-separated), occasionally `YYYYMMDD` only.
`whenGenerated` is `YYYYMMDD;HHMMSS`.

## Snapshot of Current State (as of first full pull, 2026-05-25)

- **Period covered**: 2025-05-23 → 2026-05-22 (Last 365 Calendar Days)
- **First fill in history**: 2025-09-12 (so ~9 months of active trading captured)
- **Total deposits (USD-base)**: ~$94,413 across 22 wires (Sep 2025 → May 2026)
- **Total fills**: 585 individual executions
- **Open positions at report end**: 162 (147 STK + 15 OPT, mixed currencies)
- **Daily NAV data points**: 262 (EquitySummaryInBase)

## Analyses Enabled (TODO — not yet built)

Once a parser lands files into SQLite/Parquet, these become straightforward:

| Question | Section(s) needed |
|----------|-------------------|
| Lot-level return (open lots) | `Trades` (Trade rows) + current marks from `OpenPositions` |
| Realized P&L per closed lot | `Trades` (Lot rows) |
| Returns by sector | Above + sector tagging via `SecuritiesInfo.listingExchange` and external sector lookup (yfinance/finnhub) |
| Returns by entry month | `Trades` (Trade rows) grouped by `tradeDate.substr(0,6)` |
| XIRR per deposit cohort | `CashTransactions` (DETAIL only) + `EquitySummaryInBase` |
| Daily equity curve + drawdown | `EquitySummaryInBase` |
| FX conversion costs | `FxTransactions` + `ConversionRates` |
| Dividend yield realized | `CashTransactions` (type=Dividends) + position size at ex-date |

## Related

- [architecture/ibkr.md](../../architecture/ibkr.md) — TWS/Gateway architecture + the Flex section
- [architecture/1password.md](../../architecture/1password.md) — credential location
- [investments/snapshots/](../investments/snapshots/) — current-snapshot pipeline (different surface)
- [accounts/ibkr-margin-status.md](../accounts/ibkr-margin-status.md) — PM/margin reference
- IBKR docs: [Flex Web Service](https://www.interactivebrokers.com/campus/ibkr-api-page/flex-web-service/) | [Activity Flex Reference](https://www.ibkrguides.com/clientportal/performanceandstatements/flex.htm)
