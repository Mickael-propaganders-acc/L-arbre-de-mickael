# Task #285: Rename Clawdbot to Carnie-the-Carnifex

## For Claude Code CLI

**Read this first:** `.claude/reference/carnie.md` — contains all current setup details for Carnie's VPS.

**Current state:**
- Repo renamed: `clawdbot` → `moltbot` → `openclaw` (github.com/openclaw/openclaw)
- System package: Still `clawdbot` installed (needs migration to `openclaw`)
- Carnie's skills: Already migrated (see carnie-the-carnifex/OPENCLAW_MIGRATION.md)
- GCP VM: Still named `clawdbot` (immutable)
- Tailscale: Renamed to `carnie-the-carnifex`

## Phase 2: VPS Migration (Current)

### Prerequisites
1. Read `carnie.md` for full context
2. Check current package status on VPS

### Migration Steps

#### Step 1: Install openclaw package
```bash
# SSH to VPS
gcloud compute ssh clawdbot --zone=us-central1-a

# Install openclaw (requires sudo)
sudo npm install -g openclaw@latest

# Verify installation
openclaw --version
```

#### Step 2: Run doctor to check config
```bash
openclaw doctor
# Fix any issues:
openclaw doctor --fix
```

#### Step 3: Update config location
- Old: `~/.clawdbot/clawdbot.json`
- New: `~/.openclaw/openclaw.json` (verify this)

Copy or symlink config:
```bash
mkdir -p ~/.openclaw
cp ~/.clawdbot/clawdbot.json ~/.openclaw/openclaw.json
# OR if moltbot already migrated:
cp ~/.moltbot/config.json ~/.openclaw/openclaw.json
```

#### Step 4: Test gateway with new package
```bash
# Stop old gateway
pkill -f entry.js

# Start with openclaw
openclaw gateway --port 18789
```

#### Step 5: Update Carnie's workspace files
Files to update in `/home/minh1228_gmail_com/clawd/`:
- `IDENTITY.md` — Update any package references
- `SOUL.md` — Update if needed
- `OPENCLAW_MIGRATION.md` — Mark Phase 3 complete

#### Step 6: Update remind-me scripts
Already done — scripts use `clawdbot` command which should work as shim, or update to `openclaw`:
- `skills/remind-me/create-reminder.sh`
- `skills/remind-me/create-recurring.sh`

### Verification Checklist

- [ ] `openclaw --version` works
- [ ] Gateway starts with `openclaw gateway`
- [ ] Telegram bot responds
- [ ] Slack integration works
- [ ] Carnie can receive messages
- [ ] No errors in gateway logs

### Rollback Plan

If issues arise:
```bash
# Stop openclaw gateway
pkill -f entry.js

# Return to clawdbot
clawdbot gateway --port 18789
```

## Important Notes

1. **GCP VM name is immutable** — stays as "clawdbot" instance
2. **Tailscale already renamed** — `carnie-the-carnifex.tailcc8211.ts.net`
3. **Config migration** — openclaw may auto-migrate, or manual copy needed
4. **Backward compatibility** — old `clawdbot` CLI should still work as shim

## Phase 3: Cleanup (Sunday Task)

After wearing in openclaw for a few days:
- [ ] Uninstall old `clawdbot` package: `sudo npm uninstall -g clawdbot`
- [ ] Remove old config dirs if no longer needed
- [ ] Update any remaining references
- [ ] Verify all skills work with `openclaw` command

## Current Status (2026-01-30)

**✅ TASK COMPLETE**

**Completed:**
- ✅ ehoy-side renaming (Phase 1)
- ✅ Carnie's skills migrated (metadata, keywords, examples)
- ✅ OPENCLAW_MIGRATION.md created
- ✅ GCP VM instance renamed to `carnie-the-carnifex`
- ✅ RAM upgraded to 7.8GB (e2-standard-2)
- ✅ openclaw@2026.1.29 installed
- ✅ Config auto-migrated via `openclaw doctor`
- ✅ Systemd service `openclaw.service` created and enabled
- ✅ Gateway running and connected (Slack + Telegram)
- ✅ ehoy reference docs updated (carnie.md)

**Deferred to Phase 3 (Sunday cleanup):**
- ⏳ Uninstall old `clawdbot` package
- ⏳ Remove old `clawdbot.service` file
- ⏳ Clean up legacy config dirs

## Instructions for Claude Code

1. **Read carnie.md first** for full context on current setup
2. **SSH to VPS** using gcloud command from carnie.md
3. **Install openclaw** (will need to ask Minh for sudo or use elevated permissions)
4. **Test the migration** — check that openclaw works
5. **Don't uninstall clawdbot yet** — we'll do that Sunday after testing
6. **Report back** any issues or successes

**Key files to check:**
- `~/.clawdbot/clawdbot.json` or `~/.moltbot/config.json` (current config)
- `~/.openclaw/openclaw.json` (new config location, may not exist yet)
- `/usr/lib/node_modules/` (check if openclaw installed)
- `/tmp/gateway.log` (gateway logs)
