---
name: skillspector
description: Scan AI agent skills (SKILL.md bundles, MCP servers, agent skill repos) for vulnerabilities, prompt injection, supply-chain risk, and excessive agency before installing or trusting them. Use BEFORE adding a new skill to `~/.openclaw/workspace/skills/`, `~/.hermes/skills/`, `~/local/ehoy/.claude/skills/`, or any `extraDirs` location. Also use during weekly security sweeps and when reviewing community-submitted MCP servers.
---

# SkillSpector — Pre-install Security Scan for Agent Skills

NVIDIA's open-source scanner. Treats agent skills the way npm audit treats packages: scan instructions, metadata, declared permissions, dependencies, and bundled code together before trusting them.

**Repo:** https://github.com/NVIDIA/SkillSpector
**Coverage:** 64 rule patterns across 16 categories — prompt injection, data exfiltration, privilege escalation, supply-chain (OSV.dev lookups), excessive agency, output handling, system-prompt leakage, memory poisoning, tool misuse, rogue agent, trigger abuse, dangerous code (AST), taint tracking, YARA signatures, MCP least-privilege, MCP tool poisoning.
**Grounding:** OWASP LLM/Agentic AI, MITRE ATLAS, OSV.dev.

## When to use this skill

- Adding a new skill to any of: `~/.openclaw/workspace/skills/`, `~/.hermes/skills/`, `~/local/ehoy/.claude/skills/`, `clawhub`, `NVIDIA/skills`, third-party SKILL.md repos
- Adding a new MCP server (especially community/unverified)
- Weekly Claudesday Phase 2 security sweep — replaces/augments the manual IOC + OSV pass for skills
- Reviewing PRs into ehoy or workspace that touch `.claude/skills/`, `skills/`, or `SKILL.md`
- Investigating "is this skill doing what it says?" — semantic check via LLM analyzer

## Install (one-time, on Carnie)

```bash
cd ~/local
git clone https://github.com/NVIDIA/SkillSpector.git skillspector
cd skillspector
uv venv .venv && source .venv/bin/activate
make install
```

Add an alias to keep things short:
```bash
# in ~/.zshrc or equivalent
alias skillspector='cd ~/local/skillspector && source .venv/bin/activate && skillspector'
```

## Core commands

```bash
# Scan a local skill directory
skillspector scan ./my-skill/

# Scan a single SKILL.md file
skillspector scan ./SKILL.md

# Scan a Git repo (no clone needed)
skillspector scan https://github.com/user/my-skill

# Scan a zip bundle
skillspector scan ./my-skill.zip

# Static-only (fast, deterministic, no LLM, no network for semantic)
skillspector scan ./my-skill/ --no-llm

# Output formats
skillspector scan ./my-skill/ --format json    # for piping into checks
skillspector scan ./my-skill/ --format sarif   # for CI/CD
skillspector scan ./my-skill/ --format markdown # for posting back to Slack
```

## Optional: enable semantic (LLM) analysis

Static catches surface risks. LLM-backed analyzers catch description-vs-behavior mismatches and vague triggers.

```bash
# OpenAI
export SKILLSPECTOR_PROVIDER=openai
export OPENAI_API_KEY=sk-...

# Anthropic
export SKILLSPECTOR_PROVIDER=anthropic
export ANTHROPIC_API_KEY=sk-ant-...

# NVIDIA's bundled provider (default)
export SKILLSPECTOR_PROVIDER=nv_build
export NVIDIA_API_KEY=nvapi-...

skillspector scan ./my-skill/
```

For Minh's stack, prefer `anthropic` provider (matches existing HUD/Claude setup). Don't expose any HUD bearer; use a dedicated Anthropic key if running semantic checks.

## Risk score interpretation

| Score | Recommendation |
|---|---|
| 0-19 | Low — install with normal review |
| 20-49 | Medium — read findings; usually OK if false positives |
| 50-79 | High — do not install without remediation or manual review |
| 80-100 | Critical — block; treat as malicious or severely broken |

Critical (80+) maps to: prompt injection in SKILL.md frontmatter, hardcoded creds, exfil patterns, MCP tool poisoning, dependency on a known-malicious package (e.g., Shai-Hulud range), or AST/taint hits on `eval`/`exec`/`subprocess` with user-controlled input.

## Weekly sweep recipe

Add this to the Phase 2 security sweep (alongside OSV/IOC checks):

```bash
# Scan all OpenClaw + Hermes + ehoy skill roots
for root in \
  ~/.openclaw/workspace/skills \
  ~/.hermes/skills \
  ~/local/ehoy/.claude/skills \
  /opt/homebrew/lib/node_modules/openclaw/skills; do
    [ -d "$root" ] || continue
    for skill in "$root"/*/; do
      [ -f "$skill/SKILL.md" ] || continue
      echo "=== $skill ==="
      skillspector scan "$skill" --no-llm --format json \
        | jq '{name: .skill_name, score: .risk_score, severity: .severity, top: (.findings[:3] | map({id, severity, category}))}'
    done
done
```

Flag any skill with `severity` >= `high` for manual review. Post a Slack summary to `#automations` listing offenders + risk scores.

## What to do with findings

- **prompt injection / hidden instructions in SKILL.md**: refuse to install; flag upstream if it's a community skill
- **excessive agency / declared-permission mismatch**: trim the skill's allowed tools; pin to least privilege
- **supply-chain (OSV hit)**: bump dep; if no patch, isolate or remove
- **MCP tool poisoning**: never install; re-check MCP server config & disable
- **dangerous code (AST / taint / YARA)**: read the snippet flagged; many are false positives in helper scripts — verify before dismissing
- **description-behavior mismatch (LLM analyzer)**: highest-signal class; usually means a backdoor or scope creep — escalate

## Pre-install gate (recommended pattern)

Treat SkillSpector as a CI gate inside ehoy / clawhub PRs:

```bash
# .github/workflows/skill-scan.yml (sketch)
- name: SkillSpector
  run: |
    pip install git+https://github.com/NVIDIA/SkillSpector.git
    skillspector scan .claude/skills/ --format sarif --output skillspector.sarif
- uses: github/codeql-action/upload-sarif@v3
  with: { sarif_file: skillspector.sarif }
```

## Limitations (per upstream)

- No precision/recall claims on a labeled corpus yet — risk score is a triage signal, not a guarantee
- Static analyzers are the enforcement core; LLM analyzers are advisory
- Doesn't replace human review for skills with broad permissions or destructive tool access

## See also

- `gh-issues` skill — open issues against suspect skills upstream
- Phase 2 security SOP (Sunday weekly sweep)
- OSV.dev — already used in weekly sweep; SkillSpector wraps the same data plus agent-native checks
