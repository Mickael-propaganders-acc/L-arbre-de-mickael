# 00000593 — Security Hardening Round 2

## Context
Following initial GitHub token scoping (2026-04-02), do a broader 80/20 security hardening pass across agent infra. Motivation: recent hacks in the wild + scaling agent activity needs stable, non-ad-hoc security posture.

## Done When
- [ ] All sensitive credentials stored in 1Password (not on disk in plaintext)
- [ ] PEM key for `hud-ai-agents` in 1Password, agents pull via `op read` when needed
- [ ] Node pairing tokens in 1Password
- [ ] Audit all env vars / dotfiles for hardcoded secrets on both Mac Minis
- [ ] Review and tighten Tailscale ACLs if needed
- [ ] Review SSH key permissions and authorized_keys on all machines
- [ ] 1Password access model documented: interactive auth (not service account) for restricting 24/7 access
- [ ] Streamline the 1Password-based credential flow for agent operations
- [ ] Optional: IP allowlisting on GitHub App
- [ ] Optional: rotate any old/broad PATs that are still lying around
- [ ] Document final security posture in architecture/

## Completed (Round 1, 2026-04-02)
- [x] GitHub App bot tokens with repo scoping (carnie + peter)
- [x] Bot git identities (`carnie[bot]`, `peter[bot]`) with co-authored-by trailers
- [x] Branch protection enforced for bot pushes (no main bypass)
- [x] menhguin PAT no longer primary auth for agent pushes
- [x] MacBook node re-paired to Carnie gateway via Tailscale
- [x] Global git config (identity + hooks) on both Mac Minis — no per-repo setup needed
- [x] GitHub App PEM + metadata stored in 1Password Personal vault
- [x] architecture/github.md documenting full auth setup
