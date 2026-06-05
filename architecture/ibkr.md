# Interactive Brokers (IBKR)

Operational reference for IBKR access across the ehoy ecosystem.

## Overview

We use Interactive Brokers for:
- **Portfolio snapshots** — automated markdown reports of positions, P&L, and account summary
- **Market data** — real-time quotes, historical bars, contract discovery, scanners
- **Trading** — order placement and lifecycle management (ask-first tier — real money)

## Architecture

### TWS / IB Gateway

TWS (Trader Workstation) runs on the **MacBook Pro (Behemoth)**, not the Mac Minis. TWS requires a GUI/display, and the Mac Minis are headless servers with no display attached.

IB Gateway is the headless alternative but still requires initial login via a GUI. For our setup, TWS on the MacBook is the primary access point.

### Connection

| Parameter | Paper | Live |
|-----------|-------|------|
| **Host** | `127.0.0.1` | `127.0.0.1` |
| **Port** | `7497` | `7496` |
| **Client ID** | `1` (default) | `1` (default) |

TWS API must be enabled: TWS → Edit → Global Configuration → API → Settings → Enable ActiveX and Socket Clients.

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
| **Output** | `scripts/snapshots/portfolio_YYYY-MM-DD_HHMMSS.md` (and `.json` with `--json` flag) |
| **Dependencies** | `ib_insync` Python package, TWS/IB Gateway running |
| **Registry** | See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) |

Usage:
```bash
python scripts/portfolio_snapshot.py          # Paper trading (port 7497)
python scripts/portfolio_snapshot.py --live   # Live trading (port 7496)
python scripts/portfolio_snapshot.py --json   # Also output raw JSON
python scripts/portfolio_snapshot.py --port 4001  # IB Gateway (live)
```

> **Note:** The snapshot script has a `--port` flag but does *not* respect the `IBKR_PORT` env var (unlike the skill CLI). When using IB Gateway (port 4001), always pass `--port 4001` explicitly.

The report includes:
- Stocks table (symbol, position, qty, market price, daily Δ, market value, % portfolio, open P&L, avg cost)
- Options table (with expiry, strike, type)
- Other positions (forex, futures)
- Summary totals (market value, daily change, unrealized/realized P&L)
- Account summary (net liquidation, cash, buying power, margins)

**Historical snapshots** also exist at `hive/investing/snapshots/` from before the script was moved to `scripts/`.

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
4. **Output** saved to `scripts/snapshots/`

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

## Troubleshooting

### Connection refused (2026-04-05)

**Status:** active
**Symptom:** `Error: Could not connect to IBKR. Is TWS/Gateway running with API enabled?`

**Mechanism:** TWS is either not running, not logged in, or API access is disabled. The API socket only opens after successful login with API enabled in settings.

**Workaround:**
1. Verify TWS is running on the MacBook: `pgrep -f "tws"` or check Activity Monitor
2. Verify API is enabled: TWS → Edit → Global Configuration → API → Settings → "Enable ActiveX and Socket Clients" checked
3. Verify correct port: Paper = 7497, Live = 7496
4. If connecting remotely, verify SSH tunnel is active

### ModuleNotFoundError: ib_insync (2026-04-05)

**Status:** active
**Symptom:** `ModuleNotFoundError: No module named 'ib_insync'`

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

**Mechanism:** TWS performs a daily restart around midnight ET. The API session drops and TWS requires re-login. IB Gateway has an auto-restart option that can reduce manual intervention, but TWS does not.

**Workaround:** Re-login to TWS on the MacBook. Consider switching to IB Gateway with auto-restart for more reliable overnight operation.

**Obsolescence signal:** If IBKR ships a stable headless API that doesn't require TWS/Gateway (unlikely near-term), this entire auth model changes.

## Related

- [hive/investing/](../hive/investing/) — portfolio management, watchlists, historical snapshots
- [custom-scripts-and-crons.md](custom-scripts-and-crons.md) — script registry (portfolio_snapshot.py entry)
- [IBKR Skill](../../skills/ibkr/SKILL.md) — full CLI reference
- [stock-market-pro skill](../../skills/stock-market-pro/) — Yahoo Finance analysis (complements IBKR for research)
