# Task 280: Agent Reference Structure Migration

## Objective
Create `.claude/reference/` with platform-specific instruction files, migrate relevant instructions from existing files, document carnie architecture.

## Structure to Create
```
.claude/reference/
  core.md       # universal: philosophy, principles (pulled from CLAUDE.md / CPP)
  desktop.md    # conversation patterns, no-tools context
  code.md       # task workflow, filesystem, commits
  carnie.md     # heartbeat, groups, messaging, VPS architecture + debugging
```

## Phases

### Phase 1: Scaffold + Clawdbot Docs
1. Create `.claude/reference/` directory
2. Create `carnie.md` with comprehensive architecture docs:
   - VPS location, SSH access command
   - Tailscale URL / how to find it
   - Config location: `~/.openclaw/openclaw.json`
   - Key config fields: `gateway.model`, `gateway.controlUi.enabled`, etc.
   - Restart commands
   - Log locations for debugging
   - Workspace structure on VPS (`/home/minh1228_gmail_com/.openclaw/workspace/`)
   - Relationship between local ehoy and VPS carnie workspace

### Phase 2: Migrate Clawdbot Instructions
- Search `.claude/` files for carnie-specific references
- Move to `reference/carnie.md`
- Update source files to point to reference

### Phase 3: Create code.md
- Extract Claude Code specific patterns from CLAUDE.md
- Task workflow references
- Filesystem navigation
- Commit patterns
- Tool selection guidance

### Phase 4: Create desktop.md (First Pass)
- Search CPP and CLAUDE.md for desktop-specific instructions
- Move clearly standalone instructions
- Flag ambiguous ones for second pass

### Phase 5: Create core.md
- Universal philosophy (Gekokujo, Kaizen, Makoto)
- Reading-Minh signals
- Anti-patterns
- Anything that applies to ALL surfaces

### Phase 6: Update CLAUDE.md
- Add reference loading instructions
- Point each agent type to load core.md + their specific file

## Notes
- CPP has interleaved content — be conservative on what's "desktop-specific" vs universal
- Clawdbot VPS files: `AGENTS.md`, `SOUL.md`, `USER.md`, `IDENTITY.md` exist separately
- Goal: each agent loads CLAUDE.md → reference/core.md → reference/{surface}.md

## Verification
- [ ] reference/ directory exists with 4 files
- [ ] carnie.md has actionable debugging instructions
- [ ] CLAUDE.md updated with reference loading pattern
- [ ] No orphaned instructions in original locations
