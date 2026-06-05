# IBKR - Interactive Brokers API

**Status:** Operational ✓  
**Location:** `Obsidian Vault/Projects/side-projects/investing/`

---

## Prerequisites

- **TWS running** — Must be logged into live account (U8031757)
- **API enabled** — Edit → Global Config → API → Settings:
  - ☑️ Enable ActiveX and Socket Clients
  - ☑️ Read-Only API
  - Port 7497
- **ib_insync installed** — `uv pip install --system ib_insync`

---

## Commands

```powershell
cd "C:\Users\minh1\local\ehoy\Obsidian Vault\Projects\side-projects\investing"

# Portfolio snapshot (default)
python portfolio_snapshot.py

# With JSON export for programmatic use
python portfolio_snapshot.py --json
```

**Output:** `portfolio_YYYY-MM-DD_HHMMSS.md` in same directory

---

## What's in the snapshot

- All positions with quantities (negative = short)
- Options: symbol, strike, expiry, put/call, long/short
- Per-position: market value, % portfolio, unrealized P&L
- Totals: market value, daily change, unrealized P&L
- Account cash and buying power

---

## Limitations

- **Watchlists not accessible via API** — Use manual CSV export from TWS or 1-share proxy positions
- **Requires TWS running** — No cloud API; localhost socket only
- **Live vs paper:** Port 7497 = paper, 7496 = live (but you're logged into live on 7497)

---

## When to use

- "What are my positions?" / "Show my portfolio"
- "How's NVDA doing in my account?"
- "What's my P&L today?"
- Before making investment decisions (verify current holdings)
