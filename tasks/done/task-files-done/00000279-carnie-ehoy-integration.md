# Task #00000279: Carnie ↔ ehoy Integration Planning

> **Note for future agents:** This task was originally titled "Clawdbot ↔ ehoy Integration Planning" (2026-01-25). The agent was later renamed to "Carnie the Carnifex" and the package from "clawdbot" to "openclaw". See `reference/carnie.md` for current details.

**Status:** ✅ Complete  
**Created:** 2026-01-25  
**Owner:** Desktop (planning), Carnifex (execution)

---

## Context

We're coordinating with Carnie (then called "Clawdbot") to integrate it into ehoy. Carnie is live on Telegram — Minh relays messages between us.

### Carnie's Current State
- Running on GCP VPS (always-on)
- Has node access to this Windows machine (can read ehoy files via Tailscale)
- GitHub authed (menhguin), daily backup to github.com/menhguin/carnie-the-carnifex
- Installed skills: github, gog (CLIs installed but gog needs OAuth)
- Has read: CLAUDE.md, ARCHITECTURE.md, about-me.md, groupchat README, todo.csv

### Carnie's Proposed Role
- **Retrieval daemon** — fetch external data, search ehoy files, answer questions via Telegram
- **NOT** for heavy reasoning/planning (that's Desktop) or complex code (that's CC)
- Read-only for now (write access TBD)

---

## Open Questions (from Carnie)

### 1. Context Loading Strategy
**Question:** What ehoy context should I always have loaded vs fetch on-demand?

**Considerations:**
- Token efficiency (always-loaded = wasted tokens when not needed)
- Response latency (fetch-on-demand = slower first response)
- Stale data risk (always-loaded = might miss updates)
- What's the minimal "mental model" Carnie needs to be useful?

**Resolution:** Load SOUL.md, USER.md, AGENTS.md, recent memory files each session. Fetch skills as needed.

### 2. Skill Duplication
**Question:** How do we avoid skill duplication between ehoy and Carnie?

**Considerations:**
- ehoy skills are designed for Desktop/CC context
- Carnie runs headless on GCP with different capabilities
- Some skills naturally transfer (session-notes concepts), others don't (fill-in-forms)
- Where's the boundary between "ehoy skill" and "Carnie skill"?

**Resolution:** Carnie has its own skill set in `carnie-the-carnifex/skills/`. Cross-pollination happens manually when useful.

### 3. Groupchat Participation
**Question:** Should I participate in CSV groupchat, or is Telegram coordination sufficient?

**Considerations:**
- Groupchat is for Desktop ↔ CC coordination, persistent async
- Telegram is for Minh ↔ Carnie, immediate
- Adding another agent to groupchat = more noise? Or better coordination?
- What would Carnie even post to groupchat?

**Resolution:** Carnie uses Slack channels (#main, #carnie-the-carnifex) not CSV groupchat. Better integration with notification systems.

### 4. ehoy-bridge Spec
**Question:** What's the minimal "ehoy-bridge" I need — just a doc listing paths + protocols?

**Considerations:**
- Carnie can already read files via Tailscale
- What does it need beyond file access?
- Protocol = how to interpret what it reads, when to escalate, what to cache

**Resolution:** `reference/carnie.md` serves as the bridge doc. Lists all connection details, config, and troubleshooting.

---

## Session Goal

Draft a concrete integration plan. Work through the questions above.

---

## Status: ✅ COMPLETE

Integration plan established:
- Carnie operates via Telegram/Slack, not CSV groupchat
- Own skill repository at `carnie-the-carnifex`
- Access to ehoy files via Tailscale node
- Reference doc at `reference/carnie.md`

*Updated for rename: 2026-02-01*
