# Investing Tools

Portfolio tracking and analysis for Interactive Brokers.

## Setup

**Requirements:**
- TWS or IB Gateway installed and running
- API connections enabled in TWS/Gateway settings:
  - Edit → Global Configuration → API → Settings
  - Enable "Enable ActiveX and Socket Clients"
  - Note the Socket port (Paper: 7497, Live: 7496)

**Install dependencies:**
```bash
uv pip install --system ib_insync
```

## portfolio_snapshot.py

Fetches current portfolio positions and generates a timestamped markdown report.

**Usage:**
```bash
# Paper trading (port 7497)
python portfolio_snapshot.py

# Live trading (port 7496)
python portfolio_snapshot.py --live

# Custom port
python portfolio_snapshot.py --port 7500
```

**Output:** Creates `portfolio_YYYY-MM-DD_HHMMSS.md` in this folder.

**Report includes:**
- Position table sorted by daily change (biggest movers first)
- Per-position: symbol, daily P&L, market value, % of portfolio, unrealized P&L
- Portfolio totals: total value, daily change with %, total unrealized P&L

## Troubleshooting

**"Could not connect to IBKR"**
- Ensure TWS or IB Gateway is running
- Check API is enabled in settings
- Verify correct port (paper=7497, live=7496)
- Make sure no other client is using clientId=1

**Missing daily P&L data**
- Daily P&L requires market data subscriptions
- May show "N/A" outside market hours

---

*Created: 2026-01-05*
