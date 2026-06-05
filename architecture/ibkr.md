# Interactive Brokers (IBKR)

*Last verified: 2026-05-22*

Operational reference for IBKR access across the ehoy ecosystem.

> **[CUSTOM]** This file documents custom IBKR access patterns (split TWS/Gateway usage, portfolio snapshot script, agent port conventions). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Overview

We use Interactive Brokers for:
- **Portfolio snapshots** — automated markdown reports of positions, P&L, and account summary
- **Market data** — real-time quotes, historical bars, contract discovery, scanners
- **Trading** — order placement and lifecycle management (ask-first tier — real money)

## Architecture

### TWS / IB Gateway — split usage (Minh = TWS, agents = IB Gateway)

Both run on the **MacBook Pro (Behemoth)**, not the Mac Minis. As of 2026-05-22 the convention is:

- **Minh → TWS desktop app** for human trading. TWS UI is full-featured; he uses it directly. *Don't assume TWS API is open* — it usually isn't, because he doesn't want agents reaching into his interactive session.
- **Agents → IB Gateway** for CLI access. Headless, lightweight, dedicated to API. When Minh wants agents to have IBKR access he logs into IB Gateway separately; that's the socket the script should hit.

This is the inverse of what the doc said pre-2026-05-22 ("TWS is primary access point"). History: the snapshot script was written in Jan 2026 against TWS because Gateway hadn't been set up yet; TWS proved bad as a daily-driver-for-humans-AND-API surface, so the split happened.

### Connection

| Parameter | Paper (TWS) | Live (TWS) | Paper (Gateway) | Live (Gateway) |
|-----------|-------------|------------|-----------------|----------------|
| **Host** | `127.0.0.1` | `127.0.0.1` | `127.0.0.1` | `127.0.0.1` |
| **Port** | `7497` | `7496` | `4002` | **`4001`** ← *agent default in practice* |
| **Client ID** | `1` (default) | `1` | `1` | `1` |

**Agent default: pass `--port 4001` to `portfolio_snapshot.py`.** The script's hardcoded default (7497) is the old TWS-paper port; it's wrong for the current setup but kept for backward compat. Future cleanup: flip the default to 4001 when there's nothing depending on the old default.

TWS API must be enabled: TWS → Edit → Global Configuration → API → Settings → Enable ActiveX and Socket Clients. (Same setting page in IB Gateway: Configure → Settings → API → Settings.)

**Remote access from Mac Minis:** TWS binds to `127.0.0.1` by default. To connect from Carnie or Peter:
- **SSH tunnel:** `ssh -L 7497:127.0.0.1:7497 minh-macbook-pro-behemoth` then connect to `localhost:7497` on the Mini
- **Tailscale routing:** Configure TWS to bind to `0.0.0.0` (less secure) or use Tailscale's subnet routing
- **Direct Tailscale IP:** If TWS binds to all interfaces, connect to the MacBook's Tailscale IP (`100.67.86.52`)

### Currency Display

IBKR's base currency is USD (account setting). Net Liquidation and portfolio market values from the API are automatically converted to USD. However, per-currency P&L breakdowns in `accountValues()` report in native currency (HKD, EUR, SGD). The `UnrealizedPnL_BASE` field gives the USD-converted total. For portfolio snapshots, use `ib.portfolio()` which returns market values already in USD-equivalent.

The per-position P&L display in the TWS/Client Portal UI shows native currency by default for non-USD positions — this is not directly configurable in IBKR. The account-level totals are always in base currency (USD).

### Authentication

IBKR uses TWS login, not API keys. No 1Password integration needed — TWS handles auth directly.

- TWS must be **running and logged in** for any API access
- Session resets daily at **~midnight ET** (TWS auto-restarts)
- After restart, TWS requires manual re-login (or IB Gateway with auto-restart enabled)
- No token refresh, no OAuth, no service accounts — it's a desktop app session

## Tools

### OpenClaw IBKR Skill

The IBKR skill at `skills/ibkr/` provides two CLI interfaces:

**Python CLI** — `python3 scripts/ibkr_cli.py <command> [args]`
- Account services: `account-summary`, `positions`, `portfolio`, `pnl`
- Market data: `quote`, `historical`
- Contract discovery: `contract-details`
- Trading: `place-order`, `cancel-order`, `open-orders`, `executions`
- Scanners: `scanner`

**Bash CLI** — `./scripts/ibkr.sh <command> [args]` (wrapper around Python CLI)

**Legacy scripts** — `get_account_info.py`, `get_historical_data.py`, `place_order.py` (delegate to unified CLI)

Full CLI reference: [IBKR Skill SKILL.md](../../skills/ibkr/SKILL.md)

### Portfolio Snapshot Script [CUSTOM]

| Field | Value |
|-------|-------|
| **Location** | `scripts/portfolio_snapshot.py` |
| **Purpose** | Fetches all IBKR positions and generates a detailed markdown report with P&L, daily changes, and account summary |
| **Output** | `ehoy-data/raw/ibkr/snapshots/portfolio-YYYY-MM-DD-HHMM.{md,json}`. JSON is dumped by default since 2026-05-22 (use `--no-json` to suppress); the .md prints 11 key margin tags, JSON has all ~80 `accountValues` tags for niche lookups. Override location via `EHOY_DATA_DIR` env var. *Pre-2026-05-11 output went to `ehoy/scripts/snapshots/` — fixed in commit history.* |
| **Dependencies** | `ib_insync` Python package, TWS/IB Gateway running |
| **Registry** | See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) |

Usage:
```bash
python scripts/portfolio_snapshot.py --port 4001   # IB Gateway live (agent default)
python scripts/portfolio_snapshot.py --port 4002   # IB Gateway paper
python scripts/portfolio_snapshot.py --live        # TWS live (port 7496) — rarely used now
python scripts/portfolio_snapshot.py               # TWS paper (port 7497) — legacy default
python scripts/portfolio_snapshot.py --port 4001 --no-json  # skip JSON sibling (default since 2026-05-22 is to always dump both)
```

> **Note:** The snapshot script has a `--port` flag but does *not* respect the `IBKR_PORT` env var (unlike the skill CLI). When using IB Gateway (port 4001), always pass `--port 4001` explicitly.

The report includes:
- Stocks table (symbol, position, qty, market price, daily Δ, market value, % portfolio, open P&L, avg cost)
- Options table (with expiry, strike, type)
- Other positions (forex, futures)
- Summary totals (market value, daily change, unrealized/realized P&L)
- Account summary (net liquidation, cash, buying power, margins)

**Historical snapshots** also exist at `hive/finance/investments/snapshots/` (was `hive/investing/snapshots/` pre-2026-05-26 CFP refactor) from before the script was moved to `scripts/`. A small set of intermediate snapshots (2026-04-05, 2026-05-11 23:17 first run pre-fix) live in `ehoy/scripts/snapshots/` and should be migrated/archived during cleanup.

### Flex Web Service — full account history [CUSTOM, added 2026-05-25]

IBKR's TWS/Gateway API only exposes ~current-session executions. For *historical* trade-level fills, cash transactions, and dividend/withholding records, use the **Flex Web Service** — a separate REST API surface using token auth (no TWS required).

| Field | Value |
|-------|-------|
| **Location** | `skills/ibkr/scripts/ibkr-flexquery-full-history-export.py` (on Behemoth) |
| **Purpose** | Pull full account history (trades, cashflows, dividends, FX, daily NAV) as XML via Flex Web Service |
| **Output** | `ehoy-data/raw/ibkr/ibkr-flexquery-full-history/ibkr-flexquery-full-history_<YYYYMMDD-HHMMSS>.xml` (~10 MB per pull at current account size) plus `ibkr-flexquery-full-history_latest.xml` symlink |
| **Credentials** | 1Password "IBKR Flex Query" in `Personal - Safe` (resolved at runtime via `op read`). Token is 1y expiry (next rotation 2027-05-25). Will move to `Personal - Sensitive` during next bulk migration. |
| **Query template** | `ehoy-full-history` (Query ID 1520095) — Activity Flex covering Trades, CashTransactions, StmtFunds, OpenPositions, FIFO+MTM perf, FxTransactions, ConversionRates, SecuritiesInfo, ChangeInDividendAccruals (period: Last365CalendarDays — IBKR's hard max via Flex) |
| **API surface** | `https://ndcdyn.interactivebrokers.com/AccountManagement/FlexWebService` (SendRequest → GetStatement, two-step polling protocol) |
| **Rate limit** | 1 req/sec, 10 req/min per token. Suitable for daily cron, not active polling. |
| **Refresh cadence** | Activity Flex data only updates once daily at IBKR's close-of-business. No benefit to pulling multiple times/day. |
| **Dependencies** | Python 3, `op` CLI signed into personal 1Password account (already wired on Behemoth) |

Usage:
```bash
ssh minh-macbook-pro-behemoth 'python3 ~/.openclaw/workspace.node-mode-active/skills/ibkr/scripts/ibkr-flexquery-full-history-export.py --summary'
```

The script:
1. Resolves token + query ID from 1Password (with 60s `op read` timeout for Behemoth's slow-edge tail)
2. `SendRequest` → ReferenceCode
3. Polls `GetStatement` every 5s until full XML returns (handles transient error codes 1001/1004-1009/1019)
4. Saves to dated XML + updates `_latest.xml` symlink
5. `--summary` flag prints non-empty section row counts

**Parsing gotchas (write these into any analysis):**
- `CashTransactions` ships *both* a `SUMMARY` row and a `DETAIL` row for each cashflow (different `transactionID`s, different `dateTime` strings). To compute true totals, filter `levelOfDetail == 'DETAIL'`. The SUMMARY rows are aggregated views and naïve sums double-count.
- `Trades` section contains 5 row types in one container: `Trade` (individual fills), `Order` (placed orders), `Lot` (FIFO-matched lots), `SymbolSummary`, `AssetSummary`. For entry-cohort analysis use `Trade` rows only; for closed-position P/L use `Lot` rows.
- Multi-currency: every row has `currency` (native) and `fxRateToBase` (USD multiplier). Always normalize to base via `amount * fxRateToBase` before summing across currencies.
- `Last365CalendarDays` period does *not* populate `ChangeInNAV` or `AccountInformation` sections even when enabled in template — known IBKR quirk; use `EquitySummaryInBase` (daily NAV time series) for change-in-NAV analysis instead.

See [hive/finance/pipelines/ibkr-flex-pipeline.md](../hive/finance/pipelines/ibkr-flex-pipeline.md) for the full data dictionary and analysis recipes.

**TWS/Gateway API vs Flex Web Service — when to use which:**

| Need | Use |
|------|-----|
| Real-time positions, account margin, order placement | TWS/Gateway API (`ib_insync` via port 4001) |
| Today's fills, current open orders | TWS/Gateway API (current-session buffer only) |
| Historical fills (>session), cash transactions, dividends | Flex Web Service |
| Daily NAV time series for equity curve | Flex Web Service (`EquitySummaryInBase`) |
| FX conversion P/L | Flex Web Service (`FxTransactions`) |

## Environment Variables

| Variable | Default | When to override |
|----------|---------|-----------------|
| `IBKR_HOST` | `127.0.0.1` | Remote access via SSH tunnel or Tailscale |
| `IBKR_PORT` | `7497` | Live trading (`7496`), IB Gateway (`4001`/`4002`). *Note: respected by skill CLI only; `portfolio_snapshot.py` requires `--port` flag instead.* |
| `IBKR_CLIENT_ID` | `1` | Multiple simultaneous connections (each needs unique ID) |
| `IBKR_ACCOUNT` | Auto-detected | Multi-account setups (specify target account ID like `DU123456`) |

## Common Workflows

### Take a portfolio snapshot

1. **Ensure TWS is running and logged in** on the MacBook Pro
2. **If running from a Mac Mini**, set up SSH tunnel first:
   ```bash
   ssh -L 7497:127.0.0.1:7497 minh-macbook-pro-behemoth
   ```
3. **Run the snapshot script:**
   ```bash
   cd ehoy
   python scripts/portfolio_snapshot.py --live --json
   ```
4. **Output** saved to `ehoy-data/raw/ibkr/snapshots/portfolio-YYYY-MM-DD-HHMM.md` (markdown report). Pass `--json` for additional JSON dump in the same dir.

### Check positions / account summary

Using the skill CLI:
```bash
python3 skills/ibkr/scripts/ibkr_cli.py account-summary --json
python3 skills/ibkr/scripts/ibkr_cli.py positions
python3 skills/ibkr/scripts/ibkr_cli.py portfolio --json
```

### Place an order

> ⚠️ **Ask-first tier** per SOUL.md — real money. Always confirm with Minh before executing.

```bash
# Market order
python3 skills/ibkr/scripts/ibkr_cli.py place-order --symbol AAPL --sec-type STK --action BUY --quantity 10 --order-type MKT

# Limit order
python3 skills/ibkr/scripts/ibkr_cli.py place-order --symbol AAPL --sec-type STK --action SELL --quantity 10 --order-type LMT --limit-price 250 --tif GTC
```

### Get a quote or historical data

```bash
python3 skills/ibkr/scripts/ibkr_cli.py quote --symbol AAPL --sec-type STK
python3 skills/ibkr/scripts/ibkr_cli.py historical --symbol AAPL --duration "30 D" --bar-size "1 hour"
```

## Account Configuration [CUSTOM]

Reference for reproducing Minh's IBKR configuration on a new device or account. Account type: **IBKR Pro (individual)**, TWS API access enabled.

### Trading Presets

**Stocks:**

| Setting | Value | Rationale |
|---------|-------|-----------|
| Order Type | MidPrice | Pegs to bid/ask midpoint automatically. Better fills than MKT on liquid names with zero effort. |
| Price Cap | Set to ask + ~$0.10 | Prevents chasing on volatile names. Without a cap, MidPrice can theoretically walk up. |
| Time in Force | DAY | Default — unfilled orders cancel at close. |

**Options:**

| Setting | Value | Rationale |
|---------|-------|-----------|
| Order Type | LMT | Options exchanges don't support MidPrice/Adaptive natively. |
| Limit Price | Bid/Ask Midpoint +/- 0.10 | Auto-fills limit at midpoint + $0.10 offset. Fills fast on liquid names while saving vs market. |
| Time in Force | DAY | Default. |
| Precautionary | 3% price / $100k value / 100 size | Confirmation popup — not a hard block. |

**Why midpoint for options matters more than stocks:** Options spreads are routinely 2-10%+ on anything not mega-liquid. A $3.00 option with $2.90–$3.10 spread → market fills at $3.10, midpoint limit tries $3.00 first. On 10 contracts that's $100 saved per trade.

**Manual adjustment flow:** If a midpoint limit doesn't fill within 1-2 min, manually bump the price up toward the ask. This is the standard practitioner approach.

**Alternative — REL (Relative/Pegged-to-Primary):** Available for options. Pegs to the bid + offset; if bid moves, your order follows. Closest thing to MidPrice behavior for options but more complex. Not currently used — LMT at midpoint is simpler for current volume.

### Market Data Subscriptions

All fee-waived on IBKR Pro:

| Subscription | Region | Notes |
|-------------|--------|-------|
| US Real-Time Non Consolidated Streaming Quotes (IBKR-PRO) | North America | Real-time stock quotes — the essential one. |
| US Mutual Funds (NP,L1) | North America | |
| CME Event Contracts | North America | |
| PAXOS Cryptocurrency | North America | |
| Alternative European Equities (L1) | Europe | Covers SIVE.ST and similar. |
| Eurex Core (NP,L1) | Europe | |
| Hong Kong Derivatives (L1) | Asia Pacific | |
| Hong Kong Securities Exchange (L1) | Asia Pacific | |

**OPRA (options) not subscribed** — options quotes are snapshot (refreshed on click, not streaming). Fine for current trading style (a few limit orders, not intraday scalping). Subscribe if needed: ~$1.50/mo.

### Other Settings to Consider

| Setting | Where | Status | Notes |
|---------|-------|--------|-------|
| Cost Basis Method → SpecID | Account → Tax → Cost Basis | Not yet set | Allows choosing specific lots when selling for tax optimization. Default FIFO is fine but SpecID gives more control for multi-tranche entries. |
| Fractional Shares | Account → Trading Permissions | Not yet checked | Enables buying $X worth instead of rounding to whole shares. Useful for DCA. |
| Dividend Reinvestment (DRIP) | Account → Settings → DRIP | Not yet checked | Auto-reinvest dividends. Free compounding. None of the current watchlist pays dividends but useful for future positions. |

### Quick Reference

- **Stocks:** Just hit buy — MidPrice preset handles it.
- **Options:** Hit buy, glance at the auto-filled limit (mid + $0.10), adjust if the spread is unusually wide, submit.
- **If something doesn't fill:** Bump limit toward the ask in $0.05 increments. Don't switch to MKT.

*Trading presets last documented: 2026-04-16 (from iOS mobile app).*


## Troubleshooting

### Connection refused (2026-04-05)

**Status:** active
**Symptom:** Script fails immediately on connection attempt.
**Error:** `Error: Could not connect to IBKR. Is TWS/Gateway running with API enabled?`
**Affects:** All IBKR scripts and skill CLI when TWS/Gateway is not running or not configured for API access.

**Mechanism:** TWS is either not running, not logged in, or API access is disabled. The API socket only opens after successful login with API enabled in settings.

**Workaround:**
1. Verify TWS is running on the MacBook: `pgrep -f "tws"` or check Activity Monitor
2. Verify API is enabled: TWS → Edit → Global Configuration → API → Settings → "Enable ActiveX and Socket Clients" checked
3. Verify correct port: Paper = 7497, Live = 7496
4. If connecting remotely, verify SSH tunnel is active

### ModuleNotFoundError: ib_insync (2026-04-05)

**Status:** active
**Symptom:** Script fails at import time.
**Error:** `ModuleNotFoundError: No module named 'ib_insync'`
**Affects:** Any Python environment where `ib_insync` has not been installed.

**Mechanism:** `ib_insync` is not installed in the active Python environment. The script and skill CLI both depend on it.

**Workaround:**
```bash
uv pip install ib_insync
# or in a specific venv:
python -m venv ~/.venvs/ibkr && source ~/.venvs/ibkr/bin/activate && uv pip install ib_insync
```

### Session expired (2026-04-05)

**Status:** active
**Symptom:** Connection was working but suddenly fails. No error from TWS side.
**Affects:** TWS sessions running across the daily ~midnight ET restart boundary.

**Mechanism:** TWS performs a daily restart around midnight ET. The API session drops and TWS requires re-login. IB Gateway has an auto-restart option that can reduce manual intervention, but TWS does not.

**Workaround:** Re-login to TWS on the MacBook. Consider switching to IB Gateway with auto-restart for more reliable overnight operation.

**Obsolescence signal:** If IBKR ships a stable headless API that doesn't require TWS/Gateway (unlikely near-term), this entire auth model changes.

## Related

- [hive/finance/investments/](../hive/finance/investments/) — portfolio management, watchlists, historical snapshots (was `hive/investing/` pre-2026-05-26)
- [custom-scripts-and-crons.md](custom-scripts-and-crons.md) — script registry (portfolio_snapshot.py entry)
- [IBKR Skill](../../skills/ibkr/SKILL.md) — full CLI reference
- [stock-market-pro skill](../../skills/stock-market-pro/) — Yahoo Finance analysis (complements IBKR for research)
