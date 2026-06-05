# GitHub Authentication & Bot Identity

*Last verified: 2026-04-03*

How agents authenticate with GitHub, commit as bots, and maintain audit trails.

> **[CUSTOM]** This file documents the custom GitHub App auth stack (token generation, ghbot wrapper, git-as-bot, credential helper, co-authored-by hook). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

---

## Motivation

1. **Contribution graph:** Co-authored-by trailers ensure Minh's GitHub graph stays green from bot commits
2. **Agent accountability:** As more agents run async, distinct bot identities (`carnie[bot]`, `peter[bot]`) create a clear audit trail of which agent did what. Critical for debugging when multiple agents touch the same repos.
3. **Security scoping:** GitHub App installation limits blast radius to specific repos per org, with 1-hour expiring tokens instead of long-lived PATs

---

## Architecture

```
GitHub App: hud-ai-agents (App ID: 2811860)
  └── Installation on menhguin (ID: 108494799)
  └── Installation on hud-evals (ID: TBD — pending)

Agent Machines:
  Carnie (Mac Mini)     Peter (Mac Mini)
  ├── git identity       ├── git identity
  │   carnie[bot]        │   peter[bot]
  ├── ~/.config/         ├── ~/.config/
  │   github-app/        │   github-app/
  │   ├── hud-ai-        │   ├── (same files,
  │   │   agents.pem     │   │  copied from Carnie)
  │   ├── get-token.sh   │   └── ...
  │   ├── ghbot          │
  │   └── git-as-bot     │
  └── .git/hooks/        └── .git/hooks/
      prepare-commit-msg     prepare-commit-msg
      (co-authored-by)       (co-authored-by)
```

---

## Authentication Options (Decision Record)

| Method | Identity | Token Lifetime | Repo Scoping | Used For |
|--------|----------|---------------|--------------|----------|
| **GitHub App** (`hud-ai-agents`) | `hud-ai-agents[bot]` | 1 hour (auto-refresh) | Per-installation (org/account) | Agent commits (target state) |
| **Fine-grained PAT** | Your account (cosmetic override via git config) | Configurable | Per-repo | Quick setup, single-user |
| **OAuth App** | User impersonation | Long-lived | User's full access | "Login with GitHub" — not for bots |
| **Classic PAT** | Your account | Configurable | All repos or scoped | Legacy, avoid |

**Decision (2026-04-02):** GitHub App for all agents. Proper bot identity, per-org repo scoping, and audit trail. The 1-hour token expiration is handled by auto-refresh scripts.

---

## Per-Agent Setup

### Git Identity (global — applies to all repos)

Each agent sets **global** git config so every repo (including new clones) gets the right identity:

```bash
git config --global user.name "carnie[bot]"    # or "peter[bot]"
git config --global user.email "carnie-bot@openclaw.local"  # or "peter-bot@openclaw.local"
```

**Convention:** `{agent-name}[bot]` for name, `{agent-name}-bot@openclaw.local` for email.

No per-repo setup needed.

### GitHub App Credentials

Stored at `~/.config/github-app/` on each agent machine:

| File | Purpose | Permissions |
|------|---------|-------------|
| `hud-ai-agents.pem` | App private key (signs JWTs) | `600` (owner read only) |
| `get-token.sh` | Generates installation token | `755` |
| `ghbot` | `gh` CLI wrapper with auto-refresh | `755` |
| `git-as-bot` | `git` wrapper with bot identity | `755` |
| `.token-cache` | Cached token (auto-generated) | `600` |
| `README.md` | Usage docs | `644` |

**The PEM key is also in 1Password** (Work vault → "GitHub App - hud-ai-agents Private Key").

### Co-authored-by Hook (global — applies to all repos)

A global `prepare-commit-msg` hook auto-appends:
```
Co-authored-by: Minh Nguyen <menhguin@users.noreply.github.com>
```

This ensures Minh's GitHub contribution graph gets green squares from bot commits.

**Setup (one-time per machine):**
```bash
mkdir -p ~/.config/git/hooks
# Create the hook script at ~/.config/git/hooks/prepare-commit-msg
git config --global core.hooksPath ~/.config/git/hooks
```

Applies to ALL repos automatically — no per-repo hook installation needed.

### gh CLI Auth

Agents are logged into `gh` as `hud-ai-agents[bot]` (active) with `menhguin` as fallback:

```bash
# Refresh bot token and login
TOKEN=$(~/.config/github-app/get-token.sh)
echo "$TOKEN" | gh auth login --with-token

# Check status
gh auth status

# Switch accounts if needed
gh auth switch --user menhguin     # fallback to personal
gh auth switch --user hud-ai-agents[bot]  # back to bot
```

---

## Token Refresh Flow

```
Agent needs to push
  → ghbot checks token cache age
  → If > 50 min: refresh
    → Read PEM from ~/.config/github-app/hud-ai-agents.pem
    → Sign JWT (RS256) with App ID as issuer
    → POST to GitHub: /app/installations/{ID}/access_tokens
    → Cache new token (valid 1 hour)
  → Run git/gh command with fresh token
```

Tokens are **fungible** — not tied to a specific agent. Any call to the token endpoint with the same app credentials produces a valid token. The agent identity comes from git config, not the token.

---

## Installation Scoping

The GitHub App must be installed separately on each GitHub account/org:

| Account/Org | Installation ID | Status | Repos |
|-------------|----------------|--------|-------|
| `menhguin` (personal) | `108494799` | ✅ Active | carnie-the-carnifex, ehoy, peter-bot-workspace |
| `hud-evals` (org) | `121051907` | ✅ Active | Needs org admin to install |

**To add repos to an existing installation:**
Settings → Applications → hud-ai-agents → Configure → Repository access

**To install on a new org:**
1. Go to the App's public page or Settings → Applications → Install
2. Select the org → choose "Only select repositories"
3. Note the new installation ID (in the URL after install)
4. Update `get-token.sh` if the agent needs to push to that org's repos

### Multi-Org Token Generation

**Status (2026-04-03): Implemented on Peter.** Both `get-token.sh` and `ghbot` on Peter now support multi-org token generation. Carnie's scripts still use menhguin-only (no need for hud-evals access yet).

**How it works:**
- `get-token.sh` accepts an optional installation ID argument (defaults to hud-evals on Peter, menhguin on Carnie)
- `ghbot` auto-detects org from `git remote get-url origin` and picks the correct installation
- A custom credential helper (`git-credential-ghapp`) handles the same org detection for raw `git` commands
- `credential.useHttpPath = true` is required globally so git passes the repo path to the credential helper

**Installation IDs:**
| Account/Org | Installation ID |
|-------------|----------------|
| `menhguin` | `108494799` |
| `hud-evals` | `121051907` |

**Bug fixed (2026-04-03):** Peter's scripts were hardcoded to `121051907` (hud-evals only), which meant Peter couldn't pull/push to `menhguin/ehoy`. Additionally, `gh auth git-credential` was set as the github.com credential helper but had an expired bot token. Fixed by: (1) multi-org credential helper, (2) clearing stale osxkeychain entries, (3) setting `credential.useHttpPath=true`.

---

## Current State (2026-04-02)

| Agent | Identity | Auth | Co-author Hook | Push Status |
|-------|----------|------|---------------|-------------|
| **Carnie** | `carnie[bot]` | `hud-ai-agents[bot]` (active) | ✅ | ✅ Working (menhguin repos) |
| **Peter** | `peter[bot]` | `hud-ai-agents[bot]` (active) + `menhguin` (fallback) | ✅ | ✅ Working (menhguin + hud-evals via multi-org credential helper) |

**Peter auth:** Custom `git-credential-ghapp` detects org from repo URL and generates the correct installation token. `gh auth` has both `hud-ai-agents[bot]` and `menhguin` configured. The credential helper bypasses `gh auth` for git operations.

**Token expiry note:** Cached `gh` tokens expire hourly. The `ghbot` wrapper auto-refreshes, but `gh auth status` may show stale tokens as invalid. This is normal, not a bug.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `remote: Repository not found` | Bot token doesn't have access to this repo/org | Check `get-token.sh` INSTALL_ID matches the repo's org. If multi-org, ensure `credential.useHttpPath=true` and `git-credential-ghapp` is the credential helper. |
| `403 Forbidden` on push | Token expired or wrong active account | `gh auth status` → refresh or switch |
| Two "Minh Nguyen" authors | No git identity set → falls back to OS username | Set `git config user.name/email` in workspace |
| No green squares | Commit email not linked to GitHub account | Ensure co-authored-by hook is installed |
| `jwt` module not found | Python deps missing (only affects `get-token.py` if used) | Scripts use bash/openssl — no Python needed |
| `Authentication failed` on `git fetch` (HTTPS) | `gh auth` active account has stale/invalid token | `gh auth status` → if active account fails, `gh auth switch -u <good-account> -h github.com`, then retry. (Hit on Carnie VPS 2026-04-28: bot token invalid, switched active to `menhguin`.) |

---

## History Rewrites — Downstream Sync Playbook

*Added 2026-04-28 after the ehoy Phase 2 bloat purge.*

When we rewrite a repo's history (`git filter-repo`, BFG, etc.) every commit
from the rewrite point onward gets a new SHA. The remote takes the new
history via force-push; every other clone needs to *re-sync*, not pull.

### Sync procedure for downstream clones

For each host with a clone of the rewritten repo:

```bash
cd <path-to-repo>
git fetch origin
git reset --hard origin/<branch>     # discards local SHAs, picks up new ones
```

*Do NOT run `git reflog expire --expire=now --all && git gc --prune=now` on
downstream clones.* That sequence is only needed on the host that ran
`filter-repo` (to actually shrink its pack). On a downstream clone it does
nothing useful and *will silently delete every stash older than `stash@{0}`*
(stash entries past index 0 live only in the reflog of `refs/stash`;
expiring the reflog renders them unreachable and gc prunes them). Burned by
this on Behemoth 2026-04-28 — lost one old WIP stash.

Downstream `.git` packs end up oversized after a rewrite-driven reset; git's
background `gc.auto` will compact them over time. If you want it sooner,
`git gc --aggressive` is safe (no `reflog expire` step → stashes survive).

### Diagnostic pitfall: "is this clone really diverged?"

After a rewrite, downstream clones look wildly diverged. Example from the
2026-04-28 ehoy purge:

```
Peter Mac mini: ahead 846, behind 1085 of origin/main
Carnie VPS:     ahead 769, behind 1085 of origin/main
```

*Almost always this is just SHA churn from the rewrite, not real divergence.*
The `ahead` count is every old-SHA commit on the clone that no longer
exists by hash on origin; the `behind` count includes both genuinely new
origin commits and the corresponding new-SHA versions of those same
commits.

*Verifying it's just SHA churn (don't skip this step):*

```bash
# 1. Subject overlap — sanity-check, BUT against full origin history,
#    not just the last N commits. Older commits will only match deep history.
git log --format='%s' origin/<branch>           > /tmp/origin-subjects.txt
git log --format='%s' origin/<branch>..HEAD     > /tmp/clone-ahead.txt
while IFS= read -r s; do
  grep -qxF "$s" /tmp/origin-subjects.txt && echo "OK: $s" || echo "DIVERGED: $s"
done < /tmp/clone-ahead.txt

# 2. Tree-SHA confirmation — pick a clone-ahead commit, find the matching
#    origin commit by message, diff the trees:
clone_sha=$(git rev-parse HEAD)            # or some specific clone-ahead commit
clone_subj=$(git log -1 --format='%s' "$clone_sha")
origin_sha=$(git log --format='%H %s' origin/<branch> | grep -F " $clone_subj" | head -1 | cut -d' ' -f1)
git diff --stat "$clone_sha" "$origin_sha"
```

If the diff is *only* the paths that were purged in the rewrite, the clone
is SHA-stale, not content-stale. Plain `git reset --hard` is safe and
lossless. *If the diff shows other paths*, the clone has real local-only
work — push it to a backup branch on origin first:

```bash
git push origin HEAD:refs/heads/<host>/main-backup-YYYY-MM-DD
# then reset; mine the backup branch later.
```

*Failure mode I hit:* checked subjects against only the last 60 commits of
origin and concluded Peter and Carnie VPS had massive (846 / 769 commits)
real divergence. Pushed two backup branches "out of paranoia." After full-
history check + tree-diff, *every* ahead-commit was a filter-repo
artifact — the backup branches were redundant. Cheap insurance, but
follow the verification steps before announcing "stale work" anywhere.

### See also

- `architecture/ehoy-data.md` § *History rewrite events* — chronological log
  of which paths were purged when, and per-host re-sync notes.
