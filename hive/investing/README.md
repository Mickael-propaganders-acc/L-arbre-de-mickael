# Investing

Stock market, portfolio management, IPOs, angel investing, trading strategy, and market analysis. Watchlists, entry optimization, and brokerage setup (IBKR, MNX, etc).

**Slack channel:** `#investing`

## Setup & Architecture

Full IBKR operational reference (TWS connection, environment variables, troubleshooting): **[architecture/ibkr.md](../../architecture/ibkr.md)**

## Contents

| File | What |
|------|------|
| [monthly-buy-plan.md](monthly-buy-plan.md) | Active watchlist and DCA schedule |
| [thesis.md](thesis.md) | Overall investment thesis and allocation rationale |
| [snapshots/](snapshots/) | Historical portfolio snapshots (pre-move; new snapshots at `scripts/snapshots/`) |
| [research/](research/) | Company/market deep dives |

### Scripts (in `scripts/`)

| Script | What |
|--------|------|
| [portfolio_snapshot.py](../../scripts/portfolio_snapshot.py) | IBKR snapshot script — fetches positions, P&L, generates markdown reports |

## Related

- [Finance](../finance/) — banking, credit cards, taxes, subscriptions
- [Shopping](../shopping/) — physical purchases and wishlists
- [EV Framework](../../metrics/ev/ev-framework.md) — decision stack for all spend
- [IBKR Architecture](../../architecture/ibkr.md) — TWS connection, skill reference, troubleshooting

---

*Promoted from `hive/finance/investing/` to `hive/investing/` — 2026-04-02*
