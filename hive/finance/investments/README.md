# CFP-3: Investments

The CFP Board's third planning domain. All investment activity: thesis, watchlist, research, brokerage selection, position monitoring, postmortems.

**Slack channel:** `#investing` (routes here as of 2026-05-26 — was previously at `hive/investing/`)

## Index

| File / folder | Role |
|---|---|
| `thesis.md` | Master investment thesis. One source for "why am I in this market right now / at this stage" + per-position rationale rollup. |
| `watchlist.md` | Active candidates + pending orders + followed-trader picks |
| `research/` | Deep dives (per company, per sector, per market structure question) |
| `postmortems/` | After-action analyses of completed trades — what worked, what didn't, sizing lessons |
| `snapshots/` | Pre-2026-04 portfolio snapshots (archive). Fresh snapshots land in `ehoy-data/raw/ibkr/snapshots/`. |

## Future Files (Create When Used)

- `hud-equity.md` — illiquid 1.5% @ $110M HUD equity. 83(b) filing, vesting terms. Cross-ref from `../accounts/`.
- `crypto-com.md` — WLD + SOL positions. Investment-primary per Minh's framing.
- `strategy.md` — single living doc for options framework, sizing rules, trim discipline, IV-rank thresholds (currently overlaps with thesis.md; consolidate when task #636 ships)
- `brokers/` or `brokers.md` — broker comparison (IBKR vs Schwab eval per task #688)
- `positions/` — per-ticker deep-dive files (create only for positions that need >1 paragraph; most stay in `thesis.md`)

## Cross-References (Standard CFP Convention)

A brokerage is *both* CFP-1 (it's an `Account`) and CFP-3 (it's an `InvestmentPortfolio`). Two perspectives, two file homes:

| Perspective | Location | Question it answers |
|---|---|---|
| Account state | `../accounts/ibkr.md` | "How do I wire money in/out?" |
| Margin operational | `../accounts/ibkr-margin-status.md` | "What's my BP, am I close to liquidation?" |
| Investment positions | `thesis.md`, `watchlist.md`, `snapshots/` | "What do I hold and why?" |
| Per-position deep-dive | `positions/<ticker>.md` (future) | "What's the bull/bear case for this name?" |

## Conventions

- *Postmortems are dated* (`YYYY-MM-DD-<symbol>-<event>-postmortem.md`).
- *Living docs are not dated* (`thesis.md`, `watchlist.md`, `strategy.md`).
- *Snapshots are dated AND archived to `ehoy-data/raw/ibkr/snapshots/`* — the version here is summarised commentary, not raw.
- *Research files* can be dated (one-shot deep dive at a point in time) or undated (living reference) depending on intent.
