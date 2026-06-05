# Shared OpenClaw Infrastructure

*Last verified: 2026-05-13*

Overview and navigation for all OpenClaw agents. Architecture diagram, agent roles, key version-migration changes, supply-chain security posture, and reference map to per-topic docs.

---

## Architecture

```
┌─────────────────┐     Tailscale Serve ┌─────────────────┐
│  MacBook Pro    │ ←─────────────────── │  Mac Mini       │
│  (minh-macbook- │  WSS (TLS) :443      │  (minhs-mac-    │  Carnie's PRIMARY host
│   pro-behemoth) │  → loopback :18789   │   mini)         │  (since 2026-03-29)
│  - ehoy files   │                      │                 │
│  - openclaw node│                      │  - Gateway      │
│  - Browser      │                      │  - Telegram bot │
└─────────────────┘                      │  - Slack bot    │
                                         └─────────────────┘

┌─────────────────┐                    ┌─────────────────┐
│  GCP e2-micro   │  Carnie FALLBACK   │  Mac Mini       │  Peter's PRIMARY host
│  (carnie-gcp-   │  Gateway stopped   │  (peters-mac-   │  STANDALONE GATEWAY
│   vps)          │  $0/mo free tier   │   mini)         │  (since 2026-03-23)
└─────────────────┘                    └─────────────────┘

┌─────────────────┐
│  GCP e2-micro   │     Peter's cold fallback
│  (peter-bot)    │     Gateway stopped, $0/mo free tier
└─────────────────┘
```

## Agent Roles

- **ehoy/Desktop** = Swarmlord (metacognition, coordination, memory)
- **Carnie** = Carnifex (external retrieval, integrations, always-on messaging) — primary on Mac Mini
- **Peter** = HUD automation bot (hiring, CRM, Slack-only) — standalone gateway on Mac Mini
- **MacBook** = Node host for Carnie (command execution, file access, browser)

## Key Architecture Changes

- **(2026-03-23):** Peter migrated to independent standalone gateway. Eliminates single-point-of-failure.
- **(2026-03-29):** Carnie migrated from GCP VPS to Mac Mini. VPS is cold fallback (free tier).

## Supply Chain Security

OpenClaw bundles ~58 upstream npm deps (Anthropic SDK, `@slack/bolt`, AWS SDK, Playwright, etc.) that update opaquely whenever `npm install -g openclaw@latest` runs. This is a meaningful attack surface — a compromised dep (like the May 2026 TanStack/Mini Shai-Hulud worm) would silently land on both agents.

**Current posture (as of 2026-05-13):**
- Weekly auto-update cron *replaced* with a propose-and-approve flow — see `crons/weekly-claudesday.md` Phase 2 (security sweep) + Phase 3 (proposal) + Phase 4 (apply only on Slack approval)
- Plugin deps (`~/.openclaw/npm/`) use `npm install` not `npm ci` — lockfile exists but transitive deps can float; only updates on explicit `openclaw plugins update`
- Direct Anthropic + Moonshot API keys removed from both agents' secret providers (moved to restricted 1Password vaults not accessible to service accounts)
- IOC database: rely on OSV (`api.osv.dev`) as canonical source via `osv-scanner` and batch API queries — do not maintain a local IOC list. Static names below are pre-filters only.

**Scan tooling:**
- `osv-scanner` (Google, brew install): scans declared lockfiles (`requirements.txt`, `package-lock.json`, etc.) against the OSV database. Won't pick up openclaw's `node_modules/.package-lock.json` (npm-internal format).
- For openclaw's bundled deps: dump installed tree via `npm ls --all --json` and POST to `https://api.osv.dev/v1/querybatch`. See `crons/weekly-claudesday.md` Phase 2a for the canonical script pattern.

**2026-05-13 close call — Mini Shai-Hulud / @mistralai/mistralai:**
- OSV record MAL-2026-3432 (alias GHSA-3q49-cfcf-g5fm) flagged `@mistralai/mistralai` with a blanket SEMVER range `introduced: 0` and no `fixed` field. Naive scan flagged Carnie + Behemoth (both on 2.2.1).
- The actual compromised versions per `database_specific.versions` and the per-source `versions` arrays: **2.2.2, 2.2.3, 2.2.4** — not 2.2.1. We were one patch version below.
- Compromise published 2026-05-11; Carnie's openclaw (with 2.2.1 transitively via `@mariozechner/pi-ai@0.73.0`) was installed 2026-05-08.
- If the auto-update cron had fired Sun 2026-05-17, it would have pulled openclaw@latest which would have re-resolved `pi-ai` and likely landed on `@mistralai/mistralai@2.2.2+`. This is the exact failure mode the new propose-and-approve flow exists to prevent.
- *Lesson:* OSV's blanket SEMVER range is a precautionary upper bound, not a confirmed match. **Always cross-check `database_specific.versions` or the per-source `versions` array** before treating an MAL-* finding as an actual hit. The OSV CLI doesn't surface this distinction; the JSON API does.

**IOCs to watch for** (Mini Shai-Hulud worm, 2026-05; canonical list lives at OSV — these are pre-filter names only):
- npm packages: `@tanstack/*` (84 versions across 42 pkgs), `@opensearch-project/opensearch@3.5.3–3.8.0`, `@squawk/{mcp,weather,flightplan}`, `@tallyui/connector-{medusa,vendure}@1.0.1–1.0.3`, `@mistralai/mistralai@2.2.2–2.2.4`
- pypi packages: `guardrails-ai@0.10.1`, `mistralai@2.4.6`
- C2 domains: `filev2.getsession.org`, `api.masscan.cloud`, `seed1.getsession.org`, `git-tanstack.com`
- C2 IP: `83.142.209.194`
- Malicious filenames: `router_init.js` (obfuscated JS payload), `setup.mjs` (preinstall hook in PyPI mistralai variant)
- Attacker git identity: `claude@users.noreply.github.com` — collision with legitimate Claude noreply patterns. Our legit Claude co-author commits use `noreply@anthropic.com`, never `users.noreply.github.com`. Grep for that exact attacker email when sweeping git history.
- Unexpected files in `~/.claude/`, `~/.vscode/`
- Gateway startup errors referencing unexpected secret providers

## Cross-Agent `op` CLI Risk: macOS GateKeeper OCSP Stall

**Affects:** All macOS OpenClaw hosts (Carnie, Peter, any future host). Not Linux.

macOS automatic security content updates (pushed via `mobileassetd`) can re-quarantine the `op` binary with `com.apple.quarantine: 0181`. GateKeeper then tries to OCSP-validate 1Password's Developer ID certificate before allowing execution. If the OCSP server (`ocsp.apple.com`) is unreachable or slow, `syspolicyd` holds the process at 32 bytes RSS indefinitely — `op` never runs, the gateway crash-loops, the agent goes offline.

**Standing fix to apply on every macOS agent host:**
```bash
sudo defaults write com.apple.security OCSPStyle SoftFail
```
This persists across reboots. If `op` starts hanging again after a macOS update, also run:
```bash
xattr -d com.apple.quarantine /opt/homebrew/Caskroom/1password-cli/$(brew list --versions 1password-cli | awk '{print $2}')/op
xattr -c /opt/homebrew/bin/op
```

**Full incident writeup + diagnosis steps:** `architecture/1password.md` § "macOS GateKeeper OCSP stall re-quarantines op binary after security update (2026-06-04)"

---

## Reference Map

| Topic | File |
|-------|------|
| Tailscale IPs, hostnames | `tailscale.md` |
| SSH configs between agents | `ssh.md` |
| GitHub App auth, bot identities | `github.md` |
| HUD inference gateway | `hud-inference.md` |
| Cron delivery, best practices | `openclaw/cron.md` |
| Browser relay (Chrome) | `openclaw/browser-relay.md` |
| Migration history, version fixes | `openclaw/migration-history.md` |
| Plugins (Honcho, Exa, etc.) | `openclaw/plugins.md` |
| Carnie config + troubleshooting | `openclaw/carnie/` |
| Peter config + troubleshooting | `openclaw/peter/` |
