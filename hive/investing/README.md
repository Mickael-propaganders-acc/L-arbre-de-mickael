# Investing — Stub (Moved 2026-05-26)

This folder has been *moved* to [`hive/finance/investments/`](../finance/investments/) as part of the 2026-05-26 CFP 8-domain refactor (task #671).

**Slack channel mapping update:** `#investing` now routes to `hive/finance/investments/`. Channel topic updated accordingly.

This stub exists to catch any stale references during the next ~30 days of agent-habit + cron-routing settling. *If you see this and want to write something here, write it under `hive/finance/investments/` instead.*

**Remove on next cleanup cycle if no routing issues surface** (target: 2026-06-26 or first daily-review after that).

## What moved where

| Old path | New path |
|---|---|
| `hive/investing/README.md` | `hive/finance/investments/README.md` (full CFP-3 hub) |
| `hive/investing/thesis.md` | `hive/finance/investments/thesis.md` |
| `hive/investing/watchlist.md` | `hive/finance/investments/watchlist.md` |
| `hive/investing/research/*` | `hive/finance/investments/research/*` |
| `hive/investing/snapshots/*` | `hive/finance/investments/snapshots/*` |
| `hive/investing/2026-05-22-band-leaps-postmortem.md` | `hive/finance/investments/postmortems/2026-05-22-band-leaps-postmortem.md` |
| `hive/investing/2026-05-22-intc-undersizing-postmortem.md` | `hive/finance/investments/postmortems/2026-05-22-intc-undersizing-postmortem.md` |
| `hive/investing/2026-05-22-margin-status.md` | `hive/finance/accounts/ibkr-margin-status.md` *(it's account-state, not investment-thesis)* |

## Why the move

The 2026-04-02 promotion of investing-out-of-finance was reasonable at the time (no recognised organisational standard, 1:1 Slack ↔ hive folder mapping was load-bearing). The 2026-05-26 refactor anchored finance to the **CFP Board's 8 Personal Financial Planning domains** — the same framework used by every CFP in both the US and Singapore. CFP-3 *is* Investments. Folding investing back under finance/ now matches a recognised professional structure (FHIR-equivalent for personal finance) that any future advisor can navigate without re-orientation.

See [`hive/finance/README.md`](../finance/README.md) for the full standards-stack rationale.
