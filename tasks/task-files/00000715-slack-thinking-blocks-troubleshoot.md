# 00000715 — Troubleshoot Slack reasoning/thinking block visibility (Anthropic-direct ablations)

**Created:** 2026-06-01
**Due:** 2026-06-08 (1 week — defer for context/cost reasons + parallel Hermes migration)
**Owner:** carnie
**Status:** parked (HUD = primary, Anthropic-direct kept as fallback for future testing)
**Origin:** Slack #automations thread `1780192988.208999`, 2026-06-01

---

## Goal

Make the Slack reasoning-block above each Carnie reply show **actual reasoning content** instead of the placeholder text *"Native reasoning was produced; no summary text was returned."*

End state: either fixed and visible, or documented as known-unfixable with explicit decision on how to handle going forward.

---

## What we already tried (and why each didn't work / what we learned)

| Step | What | Result | Learning |
|---|---|---|---|
| 1 | `agents.defaults.reasoningDefault: "stream"` | Empty placeholder, no content | OpenClaw stream mode renders mid-turn summary which isn't always populated by provider |
| 2 | Switched to `"on"` | Empty placeholder | `"on"` collects full reasoning post-hoc but content was still empty |
| 3 | Set `models.providers.hud.models[0].params.thinking: { type: "adaptive", display: "summarized" }` | Empty placeholder | Adapter overrides model `params.thinking` field — config-level set didn't reach Anthropic |
| 4 | Read OpenClaw `anthropic-BND0seXX.js` source | Confirmed adapter already constructs correct `thinking: { type: "adaptive", display: "summarized" }` for Opus 4.7 when `thinkingEnabled` is true | OpenClaw layer is fine, suspect is HUD proxy or downstream |
| 5 | Added Anthropic-direct provider via 1Password `op://Personal - Safe/.../credential`, primary swapped, restart | (testing aborted before user could verify) | Need to redo this in a clean session |
| 6 | Deeper source dive (2026-06-01): tool-call vs thinking event flow asymmetry analysis | Confirmed asymmetry is *intentional in Anthropic's API*, not OpenClaw bug | See "Asymmetry root cause" section below |

### Asymmetry root cause (why tool calls stream rich detail but thinking is empty)

**Not an OpenClaw bug.** The OpenClaw anthropic-messages adapter (`anthropic-BND0seXX.js`) handles both event types identically and correctly:

- **Tool calls** (lines 326-378): `content_block_start` of type `tool_use` → `block.partialJson = ""` initialized. `content_block_delta` of type `input_json_delta` → `block.partialJson += partial_json` *append + emit `toolcall_delta` stream event* (this is what Slack renders as live tool-call progress). `content_block_stop` → final parse, emit `toolcall_end`.
- **Thinking blocks** (lines 299-309, 355-365, 379-385): Identical structure exists — `content_block_start` of type `thinking` initializes `block.thinking = ""`. `content_block_delta` of type `thinking_delta` would append + emit `thinking_delta` stream event. `content_block_stop` emits `thinking_end` with `content: block.thinking`.

The handlers are wired correctly. The asymmetry is that **Anthropic API itself does not emit `thinking_delta` events when `thinking.display: "omitted"`** — only a single `signature_delta` containing an encrypted signature (for multi-turn continuity). This is **intentional** in Anthropic's design: omitting thinking deltas is a deliberate latency optimization (server skips the thinking-token streaming work and starts the final text response sooner). Per Anthropic docs: *"Setting `display: "omitted"` is useful when your application doesn't surface thinking content to users. The primary benefit is faster time-to-first-text-token when streaming."*

**Opus 4.7 defaults `display` to `"omitted"`** — this is the silent change from Opus 4.6 that bites us.

**The fix** is at the API request layer: `thinking: { type: "adaptive", display: "summarized" }`. OpenClaw's adapter already does this by default — line 600 reads `const display = options.thinkingDisplay ?? "summarized";` and `options.thinkingDisplay` is never set anywhere else in the codebase (verified via `grep -rn "thinkingDisplay" dist/`), so it always falls through to the `"summarized"` default.

**Therefore the request OpenClaw sends to HUD/Anthropic SHOULD already contain `thinking.display: "summarized"`.** Three remaining hypotheses for why content is still empty:

- ~~**H1 (most likely):** HUD's inference proxy *strips* `thinking.display` from the request body before forwarding to Anthropic upstream, so Anthropic falls back to the Opus-4.7 default `"omitted"`.~~ **DISPROVEN 2026-06-01 08:05 SGT.** Minh tested switching primary to `anthropic/claude-opus-4-7` (Anthropic-direct, no HUD proxy in path), still got the empty placeholder. Same content-empty behavior as HUD. HUD is not the culprit.
- ~~**H2:** HUD's proxy *strips `thinking_delta` events from the SSE response stream* before forwarding back to OpenClaw.~~ **Also disproven by the same test above** — Anthropic-direct bypasses both request and response stream layers.
- ~~**H3:** OpenClaw is running an older bundled adapter snapshot.~~ Already disproven — file mtime matches the 2026.5.28 upgrade.

**New hypothesis set (post-elimination):**

- **H4 (now most likely):** OpenClaw's `streamSimpleAnthropic` wrapper does not actually pass through to the lower-level `streamAnthropic` with `thinkingDisplay` populated. Re-read source: line 472-495 — `streamSimpleAnthropic` constructs options with `thinkingEnabled: true` and `effort`, but **never sets `thinkingDisplay`**, so it falls through to the default in `streamAnthropic` (line 600: `const display = options.thinkingDisplay ?? "summarized"`). That default should win... unless `streamSimpleAnthropic` isn't the actual entry point being called, or there's a downstream override.
- **H5:** OpenClaw's Slack channel plugin or stream renderer drops `thinking_end` blocks with empty `content` (rendering the "Native reasoning was produced; no summary text was returned" placeholder instead of suppressing the block entirely when empty). The thinking deltas ARE arriving but the renderer is treating empty-content thinking blocks as placeholder-worthy.
- **H6:** The `params.thinking.display: "summarized"` field on the model config entry that we set explicitly is being silently dropped because the adapter constructs `thinking` from scratch using `options.thinkingDisplay`, never reading the model's `params` field. So our config-level set is decorative — the actual request uses adapter-generated thinking config which defaults to `"summarized"` via the `??` fallback... but if `streamSimpleAnthropic` doesn't actually populate `options.thinkingDisplay`, then `params.thinking.display: "summarized"` is the ONLY way to get that into the request, AND the adapter ignores it. Could be a bug where both code paths assume the other handles it.
- **H7:** Provider routing on the OpenClaw side uses a different code path entirely for Slack channel runs vs DM runs vs Control UI runs, and Slack uses a path that has stripped thinking content.

**Next-week test plan in section B below** updated to start with these new hypotheses.

---

## Current state (as of 2026-06-01)

- **Primary model:** `hud/claude-opus-4-7` (reverted to HUD for cost reasons; Anthropic was test-only)
- **Fallbacks:** `anthropic/claude-opus-4-7`, then `hud-openai/kimi-k2.5`
- **Anthropic provider:** wired and ready. Just needs primary-swap for a single test session
- `agents.defaults.reasoningDefault: "on"`
- `models.providers.hud.models[0].params.thinking: { type: "adaptive", display: "summarized" }` still set
- 1Password secret resolver `op-anthropic-api` defined and SA-readable

---

## Ablation matrix to work through

Order roughly from cheapest/highest-info to most expensive:

### A. Cheap diagnostics (no Anthropic billing)

- [ ] **Check OpenClaw Control UI thinking display** — open `https://minhs-mac-mini.tailcc8211.ts.net`, send Carnie a message, see if reasoning content renders **in Control UI** even if Slack drops it. This isolates Slack-channel rendering from upstream content delivery. If reasoning shows in Control UI but not Slack → Slack plugin issue. If empty in both → upstream issue (HUD proxy or Anthropic API).
- [ ] **Read Slack channel plugin source for reasoning handling** — `grep -rn "thinking_delta\|reasoning_content\|thinking" /opt/homebrew/lib/node_modules/openclaw/dist/*slack*.js` to confirm Slack plugin actually surfaces thinking blocks.
- [ ] **Check OpenClaw plugin for HUD-specific behavior** — does OpenClaw treat HUD as "anthropic-messages compatible" but with extra normalization that strips deltas?

### B. Provider A/B (Anthropic-direct test session, ~$5-15)

- [x] ~~**Swap primary to `anthropic/claude-opus-4-7`**, restart, send a single test message in a fresh DM (not in this thread which has cached context). Observe if reasoning content surfaces.~~ **DONE 2026-06-01 08:05 SGT — result: still empty placeholder.** HUD is NOT the culprit. Test was decisive. Anthropic-direct + HUD both produce identical empty-placeholder behavior. Issue is OpenClaw-side or Slack-channel-side. **Anthropic-direct provider stays wired as fallback but is no longer the priority test path.**

### B2. NEW: Confirm where in OpenClaw the thinking content is dropped (free, no API calls needed)

- [ ] **Check OpenClaw Control UI display first** — open `https://minhs-mac-mini.tailcc8211.ts.net`, send Carnie a message *via the Control UI chat* (not Slack), see if reasoning content renders THERE. If yes → isolated to Slack channel plugin (H5/H7). If no → OpenClaw upstream provider adapter or stream layer (H4/H6).
- [ ] **Inspect raw stream events:** add a debug logger or use `openclaw doctor`/trace flags to capture the actual SSE events received from the Anthropic API. Confirm whether `thinking_delta` events with content text are arriving from upstream or not. This single test settles H4/H6 vs H5/H7 conclusively.
  - One option: `tail -f` the gateway logs while sending a test message, look for `thinking_delta` event lines.
  - Another: tcpdump/mitmproxy the outbound request to api.anthropic.com to see if `thinking.display: "summarized"` is in the actual body.
- [ ] **Read Slack channel plugin source** — `grep -rn "thinking\|reasoning" /opt/homebrew/lib/node_modules/openclaw/dist/*slack*.js` (or equivalent channel-plugin file). Check what the Slack plugin does with `thinking_delta` / `thinking_end` events. Specifically look for: empty-content suppression, placeholder text generation, channel-specific gating.
- [ ] **Check if any other channel works** — try Telegram or Control UI — to confirm Slack-specific drop. If Telegram shows reasoning content but Slack doesn't → Slack plugin issue confirmed.

### C. Model A/B (HUD-billed, free)

- [ ] **Try Sonnet 4.6** — display defaults to `summarized` on Sonnet 4.6 (not `omitted` like Opus 4.7), so this should "just work" without the display fix. Set `models.providers.hud.models[1]` to Sonnet 4.6 (need to add the model entry) and test.
- [ ] **Try Sonnet 4.5** — older, supports `thinking: { type: "enabled", budget_tokens: N }` manual mode which doesn't require display fix.
- [ ] If reasoning works on a non-Opus-4.7 HUD model → HUD-proxy issue is Opus-4.7-specific, not blanket.

### D. Upstream escalations (if all above point to HUD)

- [ ] Open HUD support ticket: *"Does inference.hud.ai proxy strip `thinking.display: 'summarized'` or `thinking_delta` events when forwarding to Anthropic upstream for Opus 4.7?"*
- [ ] If HUD confirms yes / no-fix → make decision on switch to Anthropic-direct or accept limitation.

### E. Wait-and-see

- [ ] **Hermes migration may obviate this entirely.** If we migrate Carnie's runtime to Hermes within the next 2-3 weeks, the entire pipeline changes — Hermes may handle reasoning differently (or not support it at all in chat surfaces). Worth checking Hermes capabilities before sinking more time here.

---

## Decision tree (end-state)

```
                Is reasoning content visible after fix?
                            |
            +---------------+---------------+
            |                               |
           Yes                              No
            |                               |
   Document working config           Was it HUD proxy?
   in architecture/slack.md                 |
   + close task                  +----------+----------+
                                 |                     |
                                Yes                    No
                                 |                     |
                      Decide: stay on Anthropic    Document as
                      (cost) OR revert to HUD      known-limitation
                      (no visibility) OR ticket    in architecture/
                      HUD upstream                 slack.md, close
                                                   task with
                                                   "deferred indefinitely"
```

---

## Cost guardrails for testing

- **Single test session per swap** — don't leave Anthropic-direct as primary for long-running ambient work.
- **Use Carnie DM, not #automations thread** — cached context in this thread is already huge (210k+), would pay full Anthropic rates on every reply.
- **Track spend in Control UI usage tab** during Anthropic test sessions.
- **Revert to HUD as primary** immediately after test session concludes.

---

## Cross-references

- `architecture/slack.md` § Configs Live — current `streaming.progress`, `reasoningDefault: "on"`, naming caveats
- Task #00000714 — CLAUDE.md visibility-of-actions section (cap-setting principle + Control UI token-audit workflow). #00000715 is the *specific instance* of the broader transparency-tooling theme that #00000714 codifies.
- Anthropic docs: https://platform.claude.com/docs/en/build-with-claude/extended-thinking
- OpenClaw source: `/opt/homebrew/lib/node_modules/openclaw/dist/anthropic-BND0seXX.js` lines 590-620 (adapter `thinking` construction logic)

---

## Reminder

Cron job set for 2026-06-08 to surface this task back into chat as a reminder. See `cron list | grep 00000715` to verify or adjust timing.
