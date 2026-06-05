# 00000700 — Audit & export skills/plugins for Hermes-Lily migration

**Created:** 2026-05-24 20:35 SGT
**Due:** 2026-05-31 (Hermes-prep week, alongside #693)
**Status:** idea
**Assigned:** human+agent / carnie
**Cross-refs:** #693 (Hermes migration parent), #696 (ehoy path migration), #697 (frontmatter refactor)
**Origin:** Slack #main thread 1779477946.197479, 2026-05-24 ~20:46 SGT

## Why

Today's #693 migration plan covers OpenClaw → Hermes-Lily session migration + plugin/integration re-validation (P5). But it doesn't explicitly enumerate **which skills travel**. Skills live in three places on the current host, with three different portability profiles:

1. **Bundled OpenClaw skills** (`/opt/homebrew/lib/node_modules/openclaw/skills/`, ~57 of them) — ship with OpenClaw, Hermes-Lily may have its own equivalents or may be missing them entirely.
2. **Custom workspace skills** (`~/.openclaw/workspace/skills/`, ~28 of them) — these are the ones we wrote or curated, definitively not in Hermes-Lily by default.
3. **ehoy `.claude/skills/`** (`~/local/ehoy/.claude/skills/`, ~10) — already in the right place, travels with the repo via `skills.load.extraDirs`, no migration action needed.

The "workspace wins" semantics mean we have several skills overridden locally (peekaboo, github, obsidian, gifgrep, gog, spotify-player, apple-notes) — the workspace versions are the canonical ones for our setup.

Also: **Honcho is not a skill** — it's an OpenClaw memory backend (config-level integration with the `honcho_*` tool family). Migration concern is config-side (does Hermes point at the same Honcho workspace ID?), not skill-side. Treating it as a sub-bullet here for completeness.

Plus: **1password vault hygiene** — currently bootstrap-convenience secrets (X API key, Claude API key, etc.) live in more visible vaults to make Hermes-Lily bootstrap smoother. Post-migration we want to move them back to properly-scoped vaults.

## Acceptance Criteria

All of:

1. **Inventory diff completed** — Document which of the ~57 bundled OpenClaw skills Hermes-Lily already ships vs. which we need to port. Diff lives at `architecture/hermes-skill-inventory.md` (new file) or appended to `tasks/task-files/00000693-...md`.
2. **Missing bundled skills copied** to `~/local/ehoy/.claude/skills/` — at minimum: `mcporter`, `peekaboo`, `xurl`, `sag` (TTS). Likely others depending on diff result.
3. **Custom workspace skills copied** to `~/local/ehoy/.claude/skills/` — at minimum the ones explicitly called out by Minh (1password-sa, web-search-exa, slack-custom) plus the heavily-used: home-assistant, ibkr, oura-analytics, reddit, reddit-read-only, bird-twitter, resend-custom, crypto-com-app, stock-market-pro, us-stock-analysis, pocket-ai-custom, roadrunner, ralph-mode, sixtyfour-skill, deep-research-orchestration, frontend-design-3, yuyonghao-summarize. Plus workspace-override versions of bundled (peekaboo, github, obsidian, gifgrep, gog, spotify-player, apple-notes) — workspace wins.
4. **Workspace-override conflicts resolved** — for each skill present in both bundled + workspace dirs, keep the workspace version, document which one we picked + why in inventory file.
5. **slack-custom diff'd against Hermes default slack** — Minh explicitly flagged that Hermes ships its own default slack skill. Do we need slack-custom on top, or does the default cover us? Diff before deciding. Likely keep slack-custom for ehoy-specific channel routing, interactive button helpers, slack-mrkdwn nuances.
6. **Honcho integration verified Hermes-side** — config patch (or doc) confirming Hermes is configured to use the same Honcho workspace/peer ID Carnie uses (so user memory survives migration). NOT a skill action, a config action — but document it here for completeness.
7. **browser-automation plugin-skill resolved** — currently at `~/.openclaw/plugin-skills/browser-automation/`. Does Hermes have an equivalent, or do we port this too? Check + act.
8. **Each ported skill loads cleanly in Hermes-Lily** — run a skill audit inside a Hermes-Lily session, confirm zero load errors, frontmatter parses, `SKILL.md` discoverable.
9. **1password reconfigured post-migration** — move the bootstrap-convenience secrets (X API key, Claude API key, anything else Minh moved to visible vaults during migration window) back to properly-scoped vaults. Audit which secrets are currently in which vault, decide proper home, move them. Skill references (`op://VAULT/...`) updated where needed.

## Sequencing

**Phase 1: pre-Hermes (this week, before #693 P3)** — write inventory diff. Don't actually copy anything yet — figuring out the diff might reveal Hermes-Lily ships more than we expect, in which case we copy less.

**Phase 2: at #693 P5 (plugin/integration re-validation)** — actually do the copies + workspace-override resolution + Honcho config check + browser-automation resolution. This is the natural execution point because it's already where we're re-validating plugin coverage in the existing migration plan.

**Phase 3: post-soak (#693 P8 done, ~48h after migration)** — run the skill audit in Hermes-Lily, fix any load errors. Then do the 1password reconfigure.

**Phase 3.6: gog `GOG_KEYRING_PASSWORD` hardening sweep (added 2026-05-31)** — every process on Carnie that calls `gog` must resolve `GOG_KEYRING_PASSWORD` to the *same* canonical 1Password value (`op://Personal - Safe/d26fb2xy5di4q3jranh4fv3jz4/password`). If any process resolves to a different value (or empty), the next ~1h token-refresh will silently re-wrap the on-disk encrypted blobs under the wrong key, bricking `gog` for every other process. *Already happened twice* (2026-05-18 personal-account env-ref pointed at deleted 1P item; 2026-05-31 all three accounts re-wrapped at 03:17–03:30 SGT, full re-OAuth required to recover). Audit and verify:
  1. `openclaw-launch.sh` — confirm it `op run --env-file=~/.openclaw/.env.op` wraps everything, or has both `GOG_KEYRING_PASSWORD` + `GOG_ACCOUNT` set directly.
  2. LaunchAgent plist for the openclaw gateway — verify env vars are present (April 2026 daily log noted they were missing; unclear if ever fixed).
  3. Sub-agent spawn paths (`sessions_spawn`, isolated cron agentTurn) — confirm they inherit `GOG_KEYRING_PASSWORD` from the parent gateway process, or have explicit re-resolution.
  4. Crontab + LaunchAgents that call `gog` directly (not via gateway) — these often inherit a *clean* env and silently break.
  5. Manual shell sessions — if Minh runs `gog` from a fresh terminal without `op run`, it'll use whatever's in `.zshenv` / `.zshrc`. Either populate it there from the 1P ref, or document a `op-shell` alias.
  6. Behemoth (MacBook) — if it ever calls gog, same audit applies; tokens are per-host but the brick path is identical.
  7. Lock-down test: temporarily set `GOG_KEYRING_PASSWORD` to a wrong value in one suspect environment, do a deliberate token refresh, see if the on-disk blob breaks. If yes, that path is unsafe.
  8. Documentation: append to `architecture/gog.md` a section titled *Why this breaks* + the canonical re-OAuth procedure + the resolved-value invariant.

*Completion criterion:* every gog call path on Carnie has been traced to a single canonical password resolution, documented, and the brick scenario cannot be triggered by env-drift alone.

*KIV (Minh 2026-05-31): no new dedicated gog smoke-test cron.* Cron count is being kept lean — recurring crons only land if they fold into something already running. If we want drift detection, fold a 1-line `gog calendar events ... --limit 0` check into an existing daily-cadence job (e.g. daily-review preflight, or a heartbeat) and route `aes.KeyUnwrap` failures into the same alert path as other infra errors. Don't ship a standalone cron.

## Skills inventory (full)

### Bundled OpenClaw (`/opt/homebrew/lib/node_modules/openclaw/skills/`)

1password, apple-notes, apple-reminders, bear-notes, blogwatcher, blucli, camsnap, canvas, clawhub, coding-agent, diagram-maker, discord, eightctl, gemini, gh-issues, gifgrep, github, gog, goplaces, healthcheck, himalaya, imsg, mcporter, meme-maker, model-usage, nano-pdf, node-connect, node-inspect-debugger, notion, obsidian, openai-whisper, openai-whisper-api, openhue, oracle, ordercli, peekaboo, python-debugpy, sag, session-logs, sherpa-onnx-tts, skill-creator, slack, songsee, sonoscli, spike, spotify-player, summarize, taskflow, taskflow-inbox-triage, things-mac, tmux, trello, video-frames, voice-call, wacli, weather, xurl

### Custom workspace (`~/.openclaw/workspace/skills/`)

1password-cli, 1password-sa, apple-notes, bird-twitter, crypto-com-app, deep-research-orchestration, frontend-design-3, gifgrep, github, gog, home-assistant, ibkr, obsidian, oura-analytics, peekaboo, pocket-ai-custom, ralph-mode, reddit, reddit-read-only, resend-custom, roadrunner, sixtyfour-skill, slack-custom, spotify-player, stock-market-pro, us-stock-analysis, web-search-exa, yuyonghao-summarize

### Already-portable ehoy (`~/local/ehoy/.claude/skills/`) — no action

agent-path-navigation-reviewer, agent-task-workflow, beep-boop-call-your-human, carnie-peter-swap, expected-value-calculation, heartbeat, prompt-refactor, remindme-custom, send-to-archive, skill-creator-anthropic

### Plugin-skills (`~/.openclaw/plugin-skills/`)

browser-automation — needs explicit Hermes-equivalent check.

## 2026-05-24 evening — pre-migration ClawHub → bundled sweep

*⚠️ Non-exhaustive — requires verification at #693 P5 (Hermes-side coverage check)*

During Slack thread 1779589059.120999 (#automations) we audited workspace skills against Hermes built-ins + ClawHub official/first-party alternatives. The following swaps were *executed tonight on Carnie* (workspace skills moved to `~/.openclaw/workspace/archive/skills/`, replacements pulled via `openclaw skills update --all`):

### Archived workspace → Hermes bundled equivalent confirmed

| Workspace skill (archived) | Hermes bundled equivalent | Notes |
|---|---|---|
| `apple-notes` | `apple-notes` (Hermes built-in) | Same `memo` CLI |
| `gifgrep` | `gif-search` (Hermes built-in) | Tenor via curl+jq, narrower scope but bundled |
| `gog` | `google-workspace` (Hermes built-in, `gws` CLI) | Broader scope than gog |
| `peekaboo` | Hermes ships `macos-computer-use` for desktop automation; openclaw bundled has `peekaboo` already. Verify which Hermes ships — may need to re-add workspace copy if `peekaboo` is not first-party-bundled in Hermes |
| `spotify-player` | `spotify` (Hermes built-in) | Broader, less spogo-specific |
| `1password-cli` | `1password` (Hermes optional skill via `hermes skills install official/security/1password`) | `1password-sa` (service-account variant) *kept* in workspace because Hermes' default flow assumes desktop app integration; we need SA for headless. |
| `obsidian` (wrapped community `yakitrak/obsidian-cli`) | ClawHub `obsidian-cli` v2.0.0 (wraps *official* Obsidian CLI v1.12+ shipped Feb 2026) | Already pulled via `openclaw skills update --all`. ~15× more coverage (90+ commands vs ~6). Switch is upgrade-not-sidestep. |

### Archived (Hermes has better-maintained replacement, but not strict bundled equivalent)

| Workspace skill (archived) | Replacement | Notes |
|---|---|---|
| `bird-twitter` | Hermes bundled `xurl` (X's *official* CLI, replaces older `xitter` wrappers) | Minh: "send to archive, it's another way to access that has weird non overlaps sometimes" — confirmed user intent. Hermes `xurl` is official from X dev team. |

### Not yet archived — deferred or kept

*Switch candidates (verify post-migration, low urgency)*:
- `resend-custom` → ClawHub `resending-emails` (Tristan Manchester, wraps official `resend` CLI). Workspace kept tonight as zero-install REST fallback. Switch *after* confirming `resend` CLI is on all relevant nodes.

*Hybrid keep + supplement*:
- `oura-analytics` (workspace, 17 modules with alerting/baseline/correlation) — *keep as primary*. github.com/ouraring has zero public repos; no first-party Oura CLI/SDK exists. Add ClawHub `oura-data` as supplement for endpoints workspace lacks (SpO2, stress, VO2max, workouts).

*Confirmed first-party already, NO action needed*:
- `crypto-com-app` — SKILL.md frontmatter `author: "Crypto.com"`. Verified upstream `github.com/crypto-com/crypto-agent-trading`.
- `sixtyfour-skill` — ClawHub owner `rxhxm` = Roham Mehrabi, Head of Growth at Sixtyfour (confirmed via stackforce.co + GitHub bio).
- `web-search-exa` — ClawHub owner `theishangoswami` = Ishan Goswami, Exa team (per Minh's recollection of commissioning a v2.0.0 upgrade).

*Kept as workspace (no equivalent or workspace-specific patterns)*:
- `home-assistant`, `slack-custom`, `stock-market-pro`, `us-stock-analysis`, `ibkr` (consider ClawHub `ibkr Investing with Permission Gate` at Phase 2), `pocket-ai-custom`, `ralph-mode`, `roadrunner`, `deep-research-orchestration`, `frontend-design-3`, `yuyonghao-summarize`, `reddit`, `reddit-read-only`, `1password-sa`, `github` (workspace has more PR doc detail than bundled)

### Verification needed post-Hermes (cross-check this list against Hermes' actual bundled catalog)

1. Does Hermes ship `peekaboo` bundled? If not, re-pull from archive or grab from `openclaw skills`.
2. Does Hermes' bundled `1password` skill cover SA flow, or is `1password-sa` workspace still needed?
3. Does Hermes' built-in browser tooling cover what `~/.openclaw/plugin-skills/browser-automation/` did, or do we port?
4. `xurl` may need OAuth re-auth on Hermes side (separate `~/.config/xurl/` profile).
5. ClawHub on Hermes is `community` trust; the third-party warning panel + non-dangerous-overrideable-with-`--force` posture applies to anything we pull from there.

### Spring cleaning candidate (deferred — separate session)

*Minh quote 2026-05-24*: "later we should do a skill spring cleaning session at some point to remove skills we don't currently use/make sure the transition is smooth"

Spring-cleaning needs: invocation tracking (which skills did Carnie actually use in last 30/90 days), not just inventory diff. Defer to post-#693 stabilization, possibly as a new task. Skills suspected unused: `crypto-com-app` (one-time setup), `ibkr` (rare), `sixtyfour-skill` (rare), `pocket-ai-custom` (status?), `yuyonghao-summarize` (status?), `frontend-design-3` (status?).

## Notes / Open Questions

- Does Hermes-Lily use the same `skills.load.extraDirs` pattern as OpenClaw, or a different discovery mechanism? Check Hermes docs before copying.
- For skills like `1password-sa` that wrap a CLI binary — confirm the underlying binary is available in the Hermes-Lily exec environment. Probably yes (same host) but verify.
- Some workspace skills are partial-copies / forks of upstream skills (e.g. `apple-notes` workspace version may differ from bundled). When porting, diff first — if workspace is just an older bundled copy, skip the workspace one. If workspace has real divergence, keep workspace.
- `resend-custom` is currently being evaluated for migration to a ClawHub Resend skill (see Honcho memory 2026-05-24 conversations). May not need to port if we adopt ClawHub `resending-emails` first — coordinate with that decision.
- 1password vault hygiene is its own substantial workstream — could spin out as a sub-task `#7XX 1password vault audit + secrets re-scoping` if it turns out to be > 30min of work.
- *2026-05-31 — gog keyring fragility (folded into Phase 3.6 above).* Caused two outages (May 18 personal-account re-ref, May 31 full triple-account re-OAuth). Root cause: `GOG_KEYRING_PASSWORD` is the AES-wrap key for on-disk tokens; auto-refresh (~hourly) re-wraps under whatever env value the calling process has, which drifts silently when any caller resolves to a different value than the canonical 1P ref. Real cost so far: ~30 min wasted, three OAuth click-throughs, broken calendar reminders for ~13 days. Estimated frequency under current setup: *~1 major break every 1-3 weeks* depending on how often sub-agents spawn with stripped env. Estimated frequency after Phase 3.6 audit completes: *~0* (drift becomes impossible if all callers resolve the same value).

## Triggering messages

- Minh 2026-05-24 20:46 SGT: "can we export bundled skills like mcporter, peekaboo, and xurl for twitter as well"
- Minh 2026-05-24 20:50 SGT: "yeah add that+any custom plugins we have like i'm aware of 1password which we heavily integrate honcho obv, exa for search, i forget what else but prolly a lot"
- Minh 2026-05-24 20:51 SGT: "oh, slack, ofc (i think we use slack custom skill and hermes def has default slack tho)"
- Minh 2026-05-24 20:30 SGT: "also add at the end of the task to reconfigure 1password properly. i'm putting some secrets like x api and claude api in the more visible vaults to make bootstrap more convenient, but eventually we wanna properly secure them"
