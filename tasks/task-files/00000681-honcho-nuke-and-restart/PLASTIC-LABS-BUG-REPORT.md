# Honcho hosted (api.honcho.dev) — Deriver appears stuck after bulk backfill

Workspace: `openclaw`
Discovered: 2026-05-22 (SGT)

## Symptoms

After bulk-ingesting ~1,332 sessions / ~17,200 messages over ~7 minutes (full historical conversation backfill, all with non-default `created_at` timestamps in the past), the deriver effectively stopped processing both backfill AND live writes.

Observed via `GET /v3/workspaces/openclaw/queue/status` polled every 20s for 3 min:

```
t=0s    total=6423  done=86  in_progress=0  pending=6337
t=20s   total=6423  done=86  in_progress=0  pending=6337
...
t=180s  total=6423  done=86  in_progress=0  pending=6337
```

*No counter changed across 10 samples* spanning 3 minutes. `in_progress` was 0 the entire time, which means no worker was holding any work unit.

Additionally:
- `done` counter went DOWN from earlier samples: 96 → 85 → 86 over a 6h window. Not just slow — counter decreasing.
- A currently-live session (`thread-slack-main-ac9c204bb91f7250add3fc16`) shows 1 done / 21 pending. Even *new* writes from the active plugin aren't being picked up.
- Owner peer card has grown by 1 item in the past 8h (from 39 → 40).

## Phantom queue entries

Per-session breakdown via `queue/status` showed 1,552 sessions in the queue. Sampling 30 randomly: **100% had `pending_work_units > 0` but 0 actual messages** when queried via `/sessions/{id}/messages/list`.

DELETE on these sessions returns 404 "Session not found in workspace" — the sessions are already deleted but their work units persist in the queue. This appears to be the same class of bug PR #456 (March 2026) addressed, but may not be fully fixed on hosted.

10 such phantoms had ~38 pending work units between them. Extrapolating: most of the 6,337 "pending" are phantoms.

## Reproduce

1. Take an existing workspace with some derived content (we had ~97 conclusions / 34-item peer card pre-nuke)
2. Bulk-insert 1k+ sessions via SDK `session.add_peers([peer]) + session.add_messages([list])` with historical `created_at` timestamps
3. Wait. Deriver appears to make a small amount of initial progress then stop entirely.

## Workarounds tried (none worked)

- Set `WorkspaceConfiguration` with `summary=SummaryConfiguration(enabled=True, messages_per_short_summary=10)` (the minimum allowed) and `reasoning=ReasoningConfiguration(enabled=True)`. Briefly saw ~70/hr throughput, then frozen.
- Tried setting `messages_per_short_summary=1` — server rejects with `greater_than_equal=10` validation.
- Tried DELETE on phantom sessions — all 404.

## What we'd love

1. **Force a deriver restart for our workspace** OR a queue cleanup that drops phantom entries (PR #456 deployed to hosted?)
2. **Per-workspace `DERIVER_FLUSH_ENABLED=true`** setting exposed to clients (your gist user [brav0charlie](https://gist.github.com/brav0charlie/1a63824e842a26a7873b6e0645c48cc7) hit the same scenario self-hosted)
3. Confirmation on whether bulk-backfill is officially supported on hosted — if not, what's the recommended pattern (chunked over time? specific endpoint?)

## Use case (for context)

Personal-agent backfill: importing ~7 weeks of historical OpenClaw agent conversations into Honcho to seed peer-card representation. The data is already in Honcho (verified via `session.messages()` reads). What's stuck is post-ingestion derivation.

## Contact

Workspace `openclaw` — Minh Nguyen ([@menhguin](https://github.com/menhguin)). Happy to provide trace logs, full queue dumps, sample session IDs etc. on request.
