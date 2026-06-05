"""
IBKR Portfolio Snapshot — Full Detail Version

Fetches portfolio positions from Interactive Brokers and generates a markdown report.
Requires TWS or IB Gateway running with API enabled.

Usage:
    python portfolio_snapshot.py                  # IB Gateway live (port 4001) — agent default
    python portfolio_snapshot.py --paper          # IB Gateway paper (port 4002)
    python portfolio_snapshot.py --tws            # TWS desktop paper (port 7497)
    python portfolio_snapshot.py --tws --live     # TWS desktop live (port 7496)
    python portfolio_snapshot.py --port 4001      # explicit port override
    python portfolio_snapshot.py --no-json        # skip JSON sibling (default: dump both)

Default flipped 2026-05-22 from TWS:7497 → Gateway:4001. Reason: Minh uses TWS
as the human-trading app; agents access IBKR through IB Gateway. See
architecture/ibkr.md for the split.
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from ib_insync import IB, util


def format_currency(value, include_sign=False):
    """Format a number as currency with optional sign."""
    if value is None or value != value:  # Check for None or NaN
        return "N/A"
    sign = "+" if include_sign and value > 0 else ""
    return f"{sign}${value:,.2f}"


def format_percent(value, include_sign=False):
    """Format a number as percentage with optional sign."""
    if value is None or value != value:
        return "N/A"
    sign = "+" if include_sign and value > 0 else ""
    return f"{sign}{value:.2f}%"


def format_position(position, sec_type):
    """Format position size with long/short indicator."""
    if position is None:
        return "N/A"
    
    # For options, position of 1 = 1 contract = 100 shares exposure
    if position > 0:
        direction = "LONG"
    elif position < 0:
        direction = "SHORT"
    else:
        direction = "FLAT"
    
    qty = abs(position)
    if qty == int(qty):
        qty_str = str(int(qty))
    else:
        qty_str = f"{qty:.4f}"
    
    return f"{direction} {qty_str}"


def format_option_desc(contract):
    """Format option description: SYMBOL YYYYMMDD STRIKE P/C"""
    if contract.secType != 'OPT':
        return None
    
    expiry = contract.lastTradeDateOrContractMonth or "?"
    strike = contract.strike or "?"
    right = contract.right or "?"  # C or P
    
    right_full = "CALL" if right == "C" else "PUT" if right == "P" else right
    
    return f"{expiry} ${strike} {right_full}"


def get_portfolio_data(ib):
    """Fetch portfolio positions and account summary from IB."""
    positions = []
    
    # Get portfolio items (includes P&L data)
    portfolio = ib.portfolio()
    
    # Get account values for total calculations
    account_values = {}
    for av in ib.accountValues():
        account_values[av.tag] = av.value
    
    total_market_value = 0
    
    for item in portfolio:
        contract = item.contract
        market_value = item.marketValue or 0
        total_market_value += market_value
        
        # Build position record with ALL available fields
        pos_data = {
            # Contract identification
            'symbol': contract.symbol,
            'local_symbol': contract.localSymbol,
            'sec_type': contract.secType,  # STK, OPT, FUT, CASH, etc.
            'con_id': contract.conId,
            'currency': contract.currency,
            'exchange': contract.exchange,
            'primary_exchange': contract.primaryExchange,
            
            # Option-specific fields
            'strike': contract.strike if contract.secType == 'OPT' else None,
            'right': contract.right if contract.secType == 'OPT' else None,  # C or P
            'expiry': contract.lastTradeDateOrContractMonth if contract.secType in ('OPT', 'FUT') else None,
            'multiplier': contract.multiplier or (100 if contract.secType == 'OPT' else 1),
            'option_desc': format_option_desc(contract),
            
            # Position data
            'position': item.position,  # Quantity (negative = short)
            'position_formatted': format_position(item.position, contract.secType),
            
            # Pricing
            'market_price': item.marketPrice,  # Per share/contract
            'market_value': market_value,  # Total value
            'average_cost': item.averageCost,  # Cost basis per unit
            
            # P&L
            'unrealized_pnl': item.unrealizedPNL,
            'realized_pnl': item.realizedPNL,
            
            # Account
            'account': item.account,
        }
        
        positions.append(pos_data)
    
    # Calculate portfolio percentages
    for pos in positions:
        if total_market_value != 0:
            pos['pct_portfolio'] = (pos['market_value'] / total_market_value) * 100
        else:
            pos['pct_portfolio'] = 0
    
    return positions, account_values, total_market_value


def get_daily_pnl(ib):
    """Request daily P&L data for the account."""
    account = ib.managedAccounts()[0] if ib.managedAccounts() else None
    if not account:
        return {}, None
    
    # Request account PnL
    pnl = ib.reqPnL(account)
    ib.sleep(1)  # Wait for data
    
    daily_pnl_by_conid = {}
    total_daily_pnl = None
    
    if pnl:
        total_daily_pnl = pnl.dailyPnL
    
    # Request PnL for each position
    portfolio = ib.portfolio()
    for item in portfolio:
        contract = item.contract
        pnl_single = ib.reqPnLSingle(account, '', contract.conId)
        ib.sleep(0.2)  # Brief wait for data
        if pnl_single and pnl_single.dailyPnL:
            daily_pnl_by_conid[contract.conId] = {
                'daily_pnl': pnl_single.dailyPnL,
                'unrealized_pnl': pnl_single.unrealizedPnL,
                'realized_pnl': pnl_single.realizedPnL,
                'value': pnl_single.value,
            }
    
    return daily_pnl_by_conid, total_daily_pnl


def generate_report(positions, account_values, total_market_value, total_daily_pnl):
    """Generate markdown report from portfolio data."""
    timestamp = datetime.now()
    
    # Separate stocks and options
    stocks = [p for p in positions if p['sec_type'] == 'STK']
    options = [p for p in positions if p['sec_type'] == 'OPT']
    other = [p for p in positions if p['sec_type'] not in ('STK', 'OPT')]
    
    # Sort each by daily P&L (biggest movers first), handle None
    def sort_key(x):
        return x.get('daily_pnl') or 0
    
    stocks_sorted = sorted(stocks, key=sort_key, reverse=True)
    options_sorted = sorted(options, key=sort_key, reverse=True)
    other_sorted = sorted(other, key=sort_key, reverse=True)
    
    lines = [
        f"# Portfolio Snapshot — {timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
        "",
    ]
    
    # === STOCKS ===
    if stocks_sorted:
        lines.extend([
            "## Stocks",
            "",
            "| Symbol | Position | Qty | Mkt Price | Daily Δ | Mkt Value | % Port | Open P&L | Avg Cost |",
            "|--------|----------|-----|-----------|---------|-----------|--------|----------|----------|",
        ])
        
        for pos in stocks_sorted:
            symbol = pos['symbol']
            direction = "LONG" if pos['position'] > 0 else "SHORT" if pos['position'] < 0 else "FLAT"
            qty = abs(pos['position'])
            qty_str = str(int(qty)) if qty == int(qty) else f"{qty:.4f}"
            mkt_price = format_currency(pos['market_price'])
            daily = format_currency(pos.get('daily_pnl'), include_sign=True)
            mv = format_currency(pos['market_value'])
            pct = format_percent(pos['pct_portfolio'])
            open_pnl = format_currency(pos['unrealized_pnl'], include_sign=True)
            avg_cost = format_currency(pos['average_cost'])
            
            lines.append(f"| {symbol} | {direction} | {qty_str} | {mkt_price} | {daily} | {mv} | {pct} | {open_pnl} | {avg_cost} |")
        
        lines.append("")
    
    # === OPTIONS ===
    if options_sorted:
        lines.extend([
            "## Options",
            "",
            "| Symbol | Expiry | Strike | Type | Position | Contracts | Mkt Price | Daily Δ | Mkt Value | % Port | Open P&L |",
            "|--------|--------|--------|------|----------|-----------|-----------|---------|-----------|--------|----------|",
        ])
        
        for pos in options_sorted:
            symbol = pos['symbol']
            expiry = pos['expiry'] or "?"
            strike = f"${pos['strike']}" if pos['strike'] else "?"
            opt_type = "CALL" if pos['right'] == 'C' else "PUT" if pos['right'] == 'P' else pos['right']
            direction = "LONG" if pos['position'] > 0 else "SHORT" if pos['position'] < 0 else "FLAT"
            contracts = abs(pos['position'])
            contracts_str = str(int(contracts)) if contracts == int(contracts) else f"{contracts:.2f}"
            mkt_price = format_currency(pos['market_price'])
            daily = format_currency(pos.get('daily_pnl'), include_sign=True)
            mv = format_currency(pos['market_value'])
            pct = format_percent(pos['pct_portfolio'])
            open_pnl = format_currency(pos['unrealized_pnl'], include_sign=True)
            
            lines.append(f"| {symbol} | {expiry} | {strike} | {opt_type} | {direction} | {contracts_str} | {mkt_price} | {daily} | {mv} | {pct} | {open_pnl} |")
        
        lines.append("")
    
    # === OTHER (Forex, Futures, etc.) ===
    if other_sorted:
        lines.extend([
            "## Other Positions",
            "",
            "| Symbol | Type | Position | Qty | Mkt Price | Daily Δ | Mkt Value | % Port | Open P&L |",
            "|--------|------|----------|-----|-----------|---------|-----------|--------|----------|",
        ])
        
        for pos in other_sorted:
            symbol = pos['local_symbol'] or pos['symbol']
            sec_type = pos['sec_type']
            direction = "LONG" if pos['position'] > 0 else "SHORT" if pos['position'] < 0 else "FLAT"
            qty = abs(pos['position'])
            qty_str = str(int(qty)) if qty == int(qty) else f"{qty:.4f}"
            mkt_price = format_currency(pos['market_price'])
            daily = format_currency(pos.get('daily_pnl'), include_sign=True)
            mv = format_currency(pos['market_value'])
            pct = format_percent(pos['pct_portfolio'])
            open_pnl = format_currency(pos['unrealized_pnl'], include_sign=True)
            
            lines.append(f"| {symbol} | {sec_type} | {direction} | {qty_str} | {mkt_price} | {daily} | {mv} | {pct} | {open_pnl} |")
        
        lines.append("")
    
    # === TOTALS ===
    total_unrealized = sum(p['unrealized_pnl'] or 0 for p in positions)
    total_realized = sum(p['realized_pnl'] or 0 for p in positions)
    
    # Daily change percentage
    if total_market_value and total_daily_pnl:
        prev_value = total_market_value - total_daily_pnl
        if prev_value != 0:
            daily_pct = (total_daily_pnl / prev_value) * 100
            daily_pct_str = f" ({format_percent(daily_pct, include_sign=True)})"
        else:
            daily_pct_str = ""
    else:
        daily_pct_str = ""
    
    lines.extend([
        "## Summary",
        "",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| **Total Market Value** | {format_currency(total_market_value)} |",
        f"| **Daily Change** | {format_currency(total_daily_pnl, include_sign=True)}{daily_pct_str} |",
        f"| **Unrealized P&L** | {format_currency(total_unrealized, include_sign=True)} |",
        f"| **Realized P&L** | {format_currency(total_realized, include_sign=True)} |",
        f"| **Stock Positions** | {len(stocks)} |",
        f"| **Option Positions** | {len(options)} |",
        f"| **Other Positions** | {len(other)} |",
        "",
    ])
    
    # === KEY ACCOUNT VALUES ===
    key_account_tags = [
        ('NetLiquidation', 'Net Liquidation'),
        ('EquityWithLoanValue', 'Equity with Loan Value'),
        ('TotalCashValue', 'Cash'),
        ('BuyingPower', 'Buying Power'),
        ('GrossPositionValue', 'Gross Position Value'),
        ('InitMarginReq', 'Init Margin Req'),
        ('MaintMarginReq', 'Maint Margin Req'),
        ('AvailableFunds', 'Available Funds'),
        ('ExcessLiquidity', 'Excess Liquidity'),
        ('Cushion', 'Cushion'),
        ('Leverage-S', 'Leverage (-S)'),
    ]
    
    account_lines = []
    for tag, label in key_account_tags:
        if tag in account_values:
            try:
                val = float(account_values[tag])
                account_lines.append(f"| **{label}** | {format_currency(val)} |")
            except (ValueError, TypeError):
                pass
    
    if account_lines:
        lines.extend([
            "## Account Summary",
            "",
            "| Metric | Value |",
            "|--------|-------|",
        ] + account_lines + [""])
    
    return "\n".join(lines), timestamp


def main():
    parser = argparse.ArgumentParser(description="Fetch IBKR portfolio snapshot")
    parser.add_argument('--tws', action='store_true', help='Use TWS desktop ports (paper 7497 / with --live: 7496) instead of Gateway')
    parser.add_argument('--paper', action='store_true', help='Use paper port (Gateway 4002, or TWS 7497 with --tws)')
    parser.add_argument('--live', action='store_true', help='Use live port — default for Gateway anyway; only meaningful with --tws (7496)')
    parser.add_argument('--port', type=int, help='Custom port (overrides all other flags)')
    parser.add_argument('--no-json', action='store_true', help='Skip raw JSON sibling file (default: always dump both .md and .json)')
    args = parser.parse_args()
    
    # Determine port. Default: IB Gateway live (4001).
    # Matrix:
    #              | live (default) | paper
    #   Gateway    |     4001       |  4002
    #   TWS (--tws)|     7496       |  7497
    if args.port:
        port = args.port
    elif args.tws:
        port = 7497 if args.paper else 7496
    else:
        port = 4002 if args.paper else 4001  # Gateway default
    
    print(f"Connecting to IBKR on port {port}...")
    
    ib = IB()
    
    try:
        ib.connect('127.0.0.1', port, clientId=1, timeout=10)
        print("Connected successfully.")
    except Exception as e:
        print(f"Error: Could not connect to IBKR. Is TWS/Gateway running with API enabled?")
        print(f"Details: {e}")
        return 1
    
    try:
        print("Fetching portfolio data...")
        positions, account_values, total_market_value = get_portfolio_data(ib)
        
        if not positions:
            print("No positions found in portfolio.")
            ib.disconnect()
            return 0
        
        print(f"Found {len(positions)} positions. Fetching daily P&L...")
        daily_pnl_by_conid, total_daily_pnl = get_daily_pnl(ib)
        
        # Merge daily P&L into positions
        for pos in positions:
            con_id = pos['con_id']
            if con_id in daily_pnl_by_conid:
                pos['daily_pnl'] = daily_pnl_by_conid[con_id]['daily_pnl']
        
        print("Generating report...")
        report, timestamp = generate_report(positions, account_values, total_market_value, total_daily_pnl)
        
        # Save report
        # Default: write to ehoy-data/raw/ibkr/snapshots/ (canonical location for IBKR archives).
        # The script lives at <repo>/ehoy/scripts/portfolio_snapshot.py; ehoy-data is its sibling repo.
        # Override with EHOY_DATA_DIR env var if your layout differs.
        import os
        env_dir = os.environ.get("EHOY_DATA_DIR")
        if env_dir:
            output_dir = Path(env_dir).expanduser() / "raw/ibkr/snapshots"
        else:
            # Resolve sibling: script is at ehoy/scripts/, ehoy-data/ is sibling of ehoy/
            output_dir = Path(__file__).resolve().parent.parent.parent / "ehoy-data/raw/ibkr/snapshots"
        output_dir.mkdir(parents=True, exist_ok=True)
        # Filename format matches existing convention: portfolio-YYYY-MM-DD-HHMM.md (hyphens, 24h time)
        filename = f"portfolio-{timestamp.strftime('%Y-%m-%d-%H%M')}.md"
        output_path = output_dir / filename
        
        output_path.write_text(report, encoding='utf-8')
        print(f"\nReport saved: {output_path}")
        
        # Save raw JSON sibling (default on — all ~80 account_values tags + raw positions).
        # Use --no-json to suppress.
        if not args.no_json:
            json_filename = f"portfolio-{timestamp.strftime('%Y-%m-%d-%H%M')}.json"
            json_path = output_dir / json_filename
            
            json_data = {
                'timestamp': timestamp.isoformat(),
                'total_market_value': total_market_value,
                'total_daily_pnl': total_daily_pnl,
                'positions': positions,
                'account_values': account_values,
            }
            
            json_path.write_text(json.dumps(json_data, indent=2, default=str), encoding='utf-8')
            print(f"JSON saved: {json_path}")
        
        print("\n" + report)
    
    finally:
        ib.disconnect()
        print("\nDisconnected from IBKR.")
    
    return 0


if __name__ == "__main__":
    exit(main())
