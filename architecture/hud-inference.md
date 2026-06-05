# HUD Inference Gateway

*Last verified: 2026-04-03*

Used by both agents for free model access (HUD employee perk).

| Property | Value |
|----------|-------|
| Base URL | `https://inference.hud.ai` |
| API | Anthropic Messages API (`anthropic-messages`) |
| Auth | `HUD_API_KEY` — stored in 1Password; on MacBook in `~/local/hud_evals/.env`, on OpenClaw agents injected via `openclaw.json` env vars |
| Primary model | `hud/claude-opus-4-6` |
| Also available | `hud/claude-sonnet-4-5`, plus GPT, Gemini, Grok (OpenAI-compatible at `/v1/chat/completions`) |
| Fallbacks | `anthropic/claude-opus-4-6` → `moonshot/kimi-k2.5` |
| Tracing | All calls traced at hud.ai/home |

To add models: add entries to `models.providers.hud.models` in openclaw.json. For OpenAI-format models, separate provider entry with `api: "openai-completions"`.
