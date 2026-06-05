# IBKR Account — U8031757

Interactive Brokers Singapore. Primary investment brokerage. Multi-currency (base USD).

*This file is the **account perspective** (state, operational, identifiers). Positions + thesis + watchlist live at [`../investments/`](../investments/). Margin tier + tripwires live at [`ibkr-margin-status.md`](ibkr-margin-status.md). Current balance is in [`../general/net-worth.md`](../general/net-worth.md) — do not restate here.*

## Identifiers

- *Account ID:* U8031757
- *Type:* Individual
- *Base currency:* USD
- *Margin tier:* Portfolio Margin (PM) — see [`ibkr-margin-status.md`](ibkr-margin-status.md)
- *Currencies held:* USD, SGD, HKD, JPY, EUR (multi-currency book; FX exposure managed separately)

## Access

### Programmatic
- *TWS API / IB Gateway* via `ib_insync` — see [`architecture/ibkr.md`](../../../architecture/ibkr.md). Agent default port 4001 (IB Gateway live), Minh uses TWS on 7496 for human trading.
- *Flex Web Service* for historical data — see [`../pipelines/ibkr-flex-pipeline.md`](../pipelines/ibkr-flex-pipeline.md). Token in 1Password "IBKR Flex Query" (Personal - Safe, expires 2027-05-25).

### Manual / UI
- Web: https://www.interactivebrokers.com Client Portal
- Mobile: IBKR Mobile (iOS)
- Desktop: TWS on Behemoth (MacBook Pro)

## Deposits / Funding

*Primary funding rail:* DBS → PayNow → IBKR Singapore receiving account → settles same-day or next-day in SGD, auto-converted to USD by IBKR.

*Secondary rail:* USD wires from Chase to IBKR via Wise — used for direct USD deposits when avoiding SGD→USD conversion. Two USD wires logged 2026-05-19, $2,000 each.

*Cumulative deposits-to-date:* see [`../general/net-worth.md`](../general/net-worth.md) "Total IBKR Deposits-To-Date" section.

## FX Exposure

The book holds positions in multiple non-USD currencies. Each fill records `currency` (native) and `fxRateToBase` (USD multiplier as-of trade date). Reported values in `EquitySummaryInBase` are USD-normalised. Per-currency P/L breakdowns in `accountValues()` are in *native* currency — easy gotcha when reading raw API.

Notable non-USD positions (as of latest snapshot):
- *JPY:* 2513 (Japanese ETF — large single-name concentration ~17.5% NLV)
- *HKD:* HY9H, 3037
- *EUR:* AIXA, HY9H (wait — let me re-check this; some symbols appear on multiple exchanges)
- *USD:* everything else (US stocks + options)

## Margin

Currently on *Portfolio Margin* (PM). Detailed status, BP, excess liquidity, tripwire logic at [`ibkr-margin-status.md`](ibkr-margin-status.md).

## Fees

See [`fee-management.md`](fee-management.md) for the cross-account fee leakage audit. IBKR-specific:
- *Commission:* tiered. Single-name US stocks ~$0.0035/share with floor.
- *FX conversion:* very competitive (~0.002% spread) — this is part of why IBKR is the canonical foreign-market access point.

## Architecture / Operational Docs

- [`architecture/ibkr.md`](../../../architecture/ibkr.md) — TWS/Gateway connection, environment variables, troubleshooting, Flex Web Service
- [`architecture/1password.md`](../../../architecture/1password.md) — credential locations
- [`architecture/custom-scripts-and-crons.md`](../../../architecture/custom-scripts-and-crons.md) — `portfolio_snapshot.py` + `ibkr-flexquery-full-history-export.py` registry

## Recent Operational Events

- *2026-05-22:* Portfolio Margin auto-promotion detected. See [`ibkr-margin-status.md`](ibkr-margin-status.md).
- *2026-05-25:* Flex Web Service pipeline shipped. Full account history (Last 365d) pullable to `ehoy-data/raw/ibkr/ibkr-flexquery-full-history/`.
