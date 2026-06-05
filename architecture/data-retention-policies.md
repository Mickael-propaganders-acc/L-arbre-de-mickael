# Data Retention — Audit & Overrides

*Last verified: 2026-05-30*

Minh is a deliberate datahoarder. Most apps default to *aggressive auto-deletion* because they're optimized for the median user (limited disk, throwaway preference). This is the single page that documents *every app whose default retention setting bites datahoarders*, the override knobs, and which ones we've already mitigated.

The pattern is universal: install app → think you have history → app silently deletes after 10-90 days → realise months later when you go looking for something.

## TL;DR — what's safe and what's not

| App | Default | Risk | Status |
|-----|---------|------|--------|
| **Claude Code** | 30 days | High — silent delete of `~/.claude/projects/*.jsonl` on startup | ✅ Mitigated 2026-05-30 (`cleanupPeriodDays: 36500`, ~100 years; matches HA pattern) |
| **Home Assistant Recorder** | 10 days | Catastrophic — bit you May 2026 (lost months) | ✅ Mitigated 2026-05-17 (`purge_keep_days: 36500` + `auto_purge: false`) |
| **macOS `knowledgeC.db`** | ~30 days rolling (Apple-managed) | Medium — Apple won't budge | ✅ Mitigated via monthly archive cron |
| **Beeper Desktop** | 30 days local sync history | Medium — also has Beeper cloud as backup | ✅ Mitigated 2026-05-30 (bumped to 120 days) |
| **Cursor** | *No automatic purge* — but workspace storage grows unbounded | Low (data loss); medium (perf if state.vscdb gets huge) | ℹ️ Manual cleanup only via Dev commands; no default delete |
| **Claude Desktop (claude.ai)** | Per-conversation indefinite (cloud-backed) | Low | ℹ️ Standard claude.ai retention; local IndexedDB only ~1 MB |
| **Raycast Clipboard History** | 3 months (free), unlimited (Pro) | Medium | ⚠️ Free tier — 3-month cap |
| **macOS Screen Time** | 30 / 90 days depending on per-app/total | Low | ℹ️ Partly mitigated via knowledgeC archive |
| **Slack workspace messages** | Workspace-admin controlled | Low (cloud-backed by workspace) | n/a — not your setting |
| **Telegram local cache** | Unlimited cloud retention; local cache opportunistic | Low | ℹ️ Default OK |
| **Discord** | Server-side retention; client UI loads from cloud | Low | ℹ️ Server admin's call |
| **Oura** | Indefinite while account active | None | ✅ Default is fine |
| **Apple Mail** | Per-mailbox-policy; iCloud Mail keeps everything | Low | ℹ️ Default OK |

Anything not on this list either has indefinite retention by default or is not on this machine.

---

## Per-app details

### Claude Code (`~/.claude/`)

**Failure mode:** silently runs cleanup on startup. Anything in `~/.claude/projects/*.jsonl` older than `cleanupPeriodDays` days (default *30*) gets `unlink()`'d with no warning, no prompt, no trash. There is no first-run disclosure. The setting is not surfaced in `/config`. People have lost months of conversation history before realising what happened.

**Where it stores:**
- `~/.claude/projects/{path-of-cwd}/*.jsonl` — full session transcripts, one file per session (user + assistant + tool messages + tool outputs, everything).
- `~/.claude/history.jsonl` — recent prompts only (text only, not full sessions).
- `~/.claude/.last-cleanup` — timestamp of most recent purge run.
- `~/.claude/sessions/`, `~/.claude/file-history/`, `~/.claude/shell-snapshots/` — supporting state.

**Override (applied 2026-05-30):**
```json
// ~/.claude/settings.json
{
  "cleanupPeriodDays": 36500
}
```
Backup of pre-change settings: `~/.claude/settings.json.bak-2026-05-30`.

36500 days (~100 years) is effectively "off" and intentionally matches the `purge_keep_days: 36500` pattern used on the Home Assistant recorder — same canonical "forever" value across the fleet. The setting also controls the age cutoff for orphaned-subagent-worktree cleanup, so bumping it also keeps those around. To disable transcript writes entirely (overkill for this machine), set `CLAUDE_CODE_SKIP_PROMPT_HISTORY=1` or pass `--no-session-persistence` in non-interactive mode.

Reference: <https://code.claude.com/docs/en/settings> · <https://code.claude.com/docs/en/data-usage>.

**Repeat on every machine that runs Claude Code.** This is a per-user-home setting, not synced. Behemoth is done; check whenever a new machine joins the fleet.

### Home Assistant Recorder

Already documented at `architecture/home-assistant.md` §Recorder & Retention. Setting: `recorder.purge_keep_days: 36500` + `recorder.auto_purge: false`. Bit Minh hard May 2026 — the 10-day default had been silently rolling away data for months before he noticed during the silent-Companion-outage post-mortem. **The strongest cautionary tale in this folder. Read that section.**

Daily snapshot backup at `~/local/ehoy-data/raw/home-assistant/*.config-snapshot.tar.gz` via `com.carnie.ha-daily-backup` (90-day local retention, indefinite in ehoy-data git/LFS). Independent location archive at `location-daily/YYYY-MM-DD.jsonl` via `com.carnie.ha-location-archive`. Long-term Statistics (LTS) gives hourly aggregates regardless of recorder retention.

### macOS `knowledgeC.db`

Apple's per-app usage tracker. Rolling ~30-day retention, **not user-tunable.** Mitigated via `~/local/bin/knowledgec-export --snapshot` (Swift binary), scheduled monthly by `com.ehoy.knowledgeC-monthly-archive` LaunchAgent. Snapshots write to `~/local/ehoy-data/raw/knowledgec/` (full DB sqlite backup).

Already documented at `architecture/custom-scripts-and-crons.md` (see `knowledgec-export` entry).

### Beeper Desktop

**Default 30-day local sync history.** Older messages still exist in Beeper cloud (Matrix homeserver `beeper.com`) — the local cap only governs how much your desktop client keeps cached and searchable. If you scroll back past 30 days, the client fetches from cloud on demand.

**Bumped to 120 days on 2026-05-30** in Settings → Advanced → "Local data retention." Hopefully never lower again. There's no public CLI for this setting; it lives in the LevelDB at `~/Library/Application Support/BeeperTexts/Local Storage/leveldb/` (binary, not human-editable from outside the app).

**Why 120 not 365 or unlimited:** Beeper devs cap the slider at 120 in the UI. To go higher would require a custom build. 120 days × your message volume on the slower-tail networks (Signal/Discord/iMessage) is probably enough.

**Pair with the Beeper cloud, which retains everything** — so even if local cache rolls, the messages aren't lost from the network. Local cache controls *desktop search* and *offline access* only.

### Cursor

**Good news:** *No automatic purge of chat history* as of 2026-04-21 (per Cursor forum). Workspace storage in `~/Library/Application Support/Cursor/User/workspaceStorage/{hash}/state.vscdb` (per-workspace SQLite) and `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb` (global SQLite) just grow unbounded until you manually clean them.

**Bad news:** the unbounded growth can cause performance issues (forum reports of `state.vscdb` reaching 1 GB+, hanging app launch). The proper cleanup is via Command Palette:
- `Developer: Delete Old Chats…` — prompts for age cutoff, deletes older, runs VACUUM
- `Developer: GC Agent KV Blobs` — cleans orphaned blob storage

Run both periodically. **Do not delete `state.vscdb` directly via filesystem** — breaks chat history loading.

**Cursor 3.0 migration note:** the per-workspace `allComposers` array is removed on first launch and a single central index lives in the global DB at `composer.composerHeaders`. Chats not opened since the migration aren't in the central index but the underlying data still exists in `cursorDiskKV`. If a chat looks "missing" after 3.0 upgrade, it's usually just not indexed.

Current sizes on behemoth (2026-05-30): globalStorage 8.3 MB, workspaceStorage 840 KB. Healthy.

### Claude Desktop (claude.ai app)

Standard claude.ai conversation retention applies — managed by Anthropic server-side. The local `~/Library/Application Support/Claude/IndexedDB/` is only ~1 MB on behemoth and contains session/auth state, not full conversation history (which lives in the cloud and streams in on demand).

The `~/Library/Application Support/Claude/claude-code/` subdirectory (~205 MB) and `local-agent-mode-sessions/` (~9.3 MB) are *not* chat history — they're the bundled Claude Code CLI binary and local-agent-mode session metadata (tool use traces for the in-app "Code" tab). Don't confuse with `~/.claude/`.

**No action needed.** Cloud-backed; client is mostly a thin shell.

### Raycast Clipboard History

- Free tier: **3 months**. Per `architecture/macbook-pro-behemoth/mods.md`, already documented.
- Pro tier ($8/mo): unlimited + semantic search.
- Upgrade-trigger condition: if 3 months ever proves insufficient. Until then, free is fine.

### macOS Screen Time

System Settings → Screen Time → "App Limits / Usage" → toggle "Share across devices" + retention is implicitly 30 days (Apps & Categories) / 90 days (Notifications) / managed-by-iCloud-only. Not user-tunable.

Partly mitigated through `knowledgeC.db` archive (covers the underlying data store), but the higher-level Screen Time aggregations are *not* re-derivable from knowledgeC alone — they require macOS Family Sharing UI to display.

### Slack workspace messages

Workspace admin's call. Not your machine, not your knob. If you're in a workspace with short retention (90 days standard for Pro), important threads should be exported / saved manually. Slack's export tool is at workspace-settings → Import/Export Data.

### Telegram / Discord / WhatsApp

Cloud-side: indefinite (Telegram), 90 days deleted-message audit window (Discord servers), forever for delivered messages (WhatsApp E2EE).

Local cache: opportunistic, generally not user-tunable, and not the source of truth.

### Apple Mail

Per-mailbox-policy. iCloud Mail and Gmail both keep messages indefinitely server-side. Local Mail.app caches what you've configured (Mailbox → Edit "Take All Accounts Offline" status). Not auto-purged unless explicitly configured.

### Oura

Indefinite cloud retention while account active. No app-side purge to worry about. Local OAuth tokens at `op://Personal - Safe/Oura OAuth Application/credential` + `Oura PAT` — both are credentials, not data.

---

## Periodic check (cron-able)

Run this quarterly to verify settings haven't been reverted by app updates:

```bash
# Claude Code
jq '.cleanupPeriodDays' ~/.claude/settings.json
# Expect: 36500

# Home Assistant Recorder
ssh minh-mac-mini 'grep -A2 "^recorder:" ~/.homeassistant/configuration.yaml | head -3'
# Expect: purge_keep_days: 36500, auto_purge: false

# knowledgeC monthly archive
ls -la ~/local/ehoy-data/raw/knowledgec/ | tail -3
# Expect: recent snapshot in current month

# Beeper retention (manual — open Settings → Advanced; check slider position)
# Expect: 120 days
```

This *should* be a cron, but several of the checks require human eyeballs (Beeper's slider) or live ssh into another node. Quarterly manual sweep is fine until a regression actually happens.

## Related docs

- `architecture/home-assistant.md` — HA recorder hardening (the strongest cautionary tale)
- `architecture/custom-scripts-and-crons.md` — knowledgeC archive cron
- `architecture/macbook-pro-behemoth/mods.md` — Raycast clipboard 3-month cap
- `architecture/macbook-pro-behemoth/cleanup-2026-05-30.md` — session that surfaced the Claude Code default
- `architecture/beeper.md` — Beeper-specific config (see this audit for the retention bump)

## Migration footprint

The Claude Code retention fix is **per-machine** (`~/.claude/settings.json` is not synced). When provisioning a new Mac (or after a fresh `claude` install), re-apply:

```bash
python3 -c "import json,os; p=os.path.expanduser('~/.claude/settings.json'); d=json.load(open(p)) if os.path.exists(p) else {}; d['cleanupPeriodDays']=36500; json.dump(d, open(p,'w'), indent=2)"
```

Add to behemoth `setup.md` provisioning checklist (done in this session).
