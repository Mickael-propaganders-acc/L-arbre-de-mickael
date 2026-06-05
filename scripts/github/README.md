# GitHub App Auth Tooling

Bot identity (`hud-ai-agents[bot]`) for Carnie and Peter to make commits and API calls via a GitHub App installation token.

**Canonical source:** `ehoy/scripts/github/`
**Deployed to:** `~/.config/github-app/` on each Mac Mini (+ the PEM key, which is NOT checked into this repo).

## Scripts

| Script | Purpose |
|--------|---------|
| `get-token.sh` | Raw JWT → installation token generator. Outputs a short-lived GitHub App token to stdout. |
| `ghbot` | `gh` CLI wrapper with automatic token refresh. Caches tokens for 50 min, refreshes transparently. Use instead of `gh` for bot-authenticated commands. |
| `git-as-bot` | `git` wrapper that sets bot identity (`hud-ai-agents[bot]`) and ensures token freshness via `ghbot`. Use instead of `git` for bot-attributed commits/pushes. |

## Details

- **App name:** hud-ai-agents
- **App ID:** 2811860
- **Installation ID:** 108494799
- **Account:** menhguin (all repositories)

## Usage

```bash
# gh commands as bot
ghbot pr list
ghbot api user

# git commands as bot
git-as-bot push origin main
git-as-bot commit -m "feat: something"
```

## Deployment

Copy scripts + PEM to `~/.config/github-app/` on target machines. The PEM (`hud-ai-agents.pem`) is stored in 1Password and must NOT be committed to this repo.

## Caveats

- Installation tokens expire after 1 hour; wrappers handle refresh automatically.
- First command after expiry takes ~1s extra for token refresh.
- Commits appear as `hud-ai-agents[bot]`.
- Scripts use `base64 -w0` (GNU coreutils); on macOS this works via Homebrew coreutils or the default `base64` (which doesn't need `-w0` but the scripts handle both).
