# HUD Inference Gateway

*Last verified: 2026-05-22*

Used by both agents for free model access (HUD employee perk).

| Property | Value |
|----------|-------|
| Base URL | `https://inference.hud.ai` |
| API | Anthropic Messages API (`anthropic-messages`) |
| Auth | `HUD_API_KEY` — stored in 1Password; on MacBook in `~/local/hud_evals/.env`, on OpenClaw agents injected via `openclaw.json` env vars |
| Primary model | `hud/claude-opus-4-7` (1M context — see below) |
| Also available | `hud/claude-sonnet-4-5`, plus GPT, Gemini, Grok (OpenAI-compatible at `/v1/chat/completions`) |
| Fallback | `hud-openai/kimi-k2.5` (262k context, 65536 maxTokens) |
| Tracing | All calls traced at hud.ai/home |

To add models: add entries to `models.providers.hud.models` in openclaw.json. For OpenAI-format models, separate provider entry with `api: "openai-completions"`.

## Context Window Configuration — 1M Opus

**Opus 4.7 should run at 1M context.** Both the config `contextWindow` value *and* the Anthropic beta header are required — setting one without the other silently caps you at 200k.

**Required config** (under `models.providers.hud`):

```json
{
  "baseUrl": "https://inference.hud.ai",
  "api": "anthropic-messages",
  "headers": {
    "anthropic-beta": "context-1m-2025-08-07"
  },
  "models": [
    {
      "id": "claude-opus-4-7",
      "contextWindow": 1000000,
      "maxTokens": 128000
    }
  ]
}
```

**How to verify it's actually 1M:**
1. `gateway config.get path=models.providers.hud` — confirm both `headers.anthropic-beta` contains `context-1m-2025-08-07` AND the opus model has `contextWindow: 1000000`.
2. The header value is the gate. The Anthropic API rejects context >200k unless `anthropic-beta: context-1m-2025-08-07` is on the request. Without the header, your config claim of 1M is a lie — requests will 400 or truncate.
3. Watch for compaction triggers in long sessions. If compaction fires well before ~900k tokens of usage, the header isn't being sent.

**Incident 2026-05-22:** Config had `contextWindow: 1000000` but no beta header. Requests were silently capped at 200k. Fix: add `headers.anthropic-beta: "context-1m-2025-08-07"` to the `hud` provider block, then `gateway restart`.

**Kimi K2.5 ceiling:** `maxTokens: 65536` is the verified working ceiling per OpenRouter spec. `contextWindow: 262144`. Do not set `maxTokens` higher — server returns 400.

## Known Issues

**`hud-openai/kimi-k2.6` returns silent `400 status code (no body)` on cron-isolated sessions (2026-05-19).** Do not pin unattended crons to this model — failures are invisible in HUD usage logs because zero tokens are billed. Full bug entry with mechanism and obsolescence signal: `architecture/openclaw/carnie/troubleshooting.md` § *hud-openai/kimi-k2.6 returns 400 status code...*. Anthropic-format models on `hud/*` are unaffected and remain the safe default for crons.

**`kimi-k2.6` is not actually a HUD model id (2026-05-22).** HUD ships `kimi-k2.5`, not `kimi-k2.6` — every K2.6 request 404s with `Model 'kimi-k2.6' is not supported`. If you're seeing fallback failures, check the model id first. Fallback chain should be `hud-openai/kimi-k2.5`, period.
