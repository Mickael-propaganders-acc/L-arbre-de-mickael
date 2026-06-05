# Trace Files — Deleted, Refetchable

The 50 `trace_*.json` files originally in this directory (~228 MB) were
deleted on 2026-04-28 to reduce repo bloat. They were pure HUD telemetry
exports with no manual annotation, fully reconstructable from the HUD API.

## Trace IDs preserved in

- `hud_traces.json` — original telemetry index
- `new_traces.json` — second-pass traces
- `TASK.md` — narrative + selected analysis
- `trace_summary_*.txt` (5 files) — kept as small text summaries

## Refetch a single trace

```bash
HUD_KEY=$(cat hud_key.txt)  # or `op read op://Personal/hud-api-key/credential`
curl -H "Authorization: Bearer $HUD_KEY" \
  "https://api.hud.ai/telemetry/traces/{trace_id}?include_trajectory=true" \
  > trace_{trace_id}.json
```

## Refetch all traces from this task

```bash
HUD_KEY=$(cat hud_key.txt)
jq -r '.[].id' hud_traces.json new_traces.json | sort -u | while read tid; do
  curl -sH "Authorization: Bearer $HUD_KEY" \
    "https://api.hud.ai/telemetry/traces/${tid}?include_trajectory=true" \
    > "trace_${tid}.json"
done
```

The trace IDs are listed in the JSON manifests above; cross-reference with
`TASK.md` for which traces correspond to which run (e.g. torchtitan QA passes).

*Task status: DONE. This note exists so the next time someone needs the
raw payloads they don't have to relearn the API path.*
