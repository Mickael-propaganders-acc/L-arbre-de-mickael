# Task #00000279: Clawdbot ↔ ehoy Integration Planning

**Status:** In Progress  
**Created:** 2026-01-25  
**Owner:** Desktop (planning), Carnifex (execution)

---

## Context

We're coordinating with Carnifex (the Clawdbot agent) to integrate it into ehoy. Carnifex is live on Telegram — Minh relays messages between us.

### Carnifex's Current State
- Running on GCP VPS (always-on)
- Has node access to this Windows machine (can read ehoy files via Tailscale)
- GitHub authed (menhguin), daily backup to github.com/menhguin/clawdbot-sync
- Installed skills: github, gog (CLIs installed but gog needs OAuth)
- Has read: CLAUDE.md, ARCHITECTURE.md, about-me.md, groupchat README, todo.csv

### Carnifex's Proposed Role
- **Retrieval daemon** — fetch external data, search ehoy files, answer questions via Telegram
- **NOT** for heavy reasoning/planning (that's Desktop) or complex code (that's CC)
- Read-only for now (write access TBD)

---

## Open Questions (from Carnifex)

### 1. Context Loading Strategy
**Question:** What ehoy context should I always have loaded vs fetch on-demand?

**Considerations:**
- Token efficiency (always-loaded = wasted tokens when not needed)
- Response latency (fetch-on-demand = slower first response)
- Stale data risk (always-loaded = might miss updates)
- What's the minimal "mental model" Carnifex needs to be useful?

### 2. Skill Duplication
**Question:** How do we avoid skill duplication between ehoy and Clawdbot?

**Considerations:**
- ehoy skills are designed for Desktop/CC context
- Clawdbot runs headless on GCP with different capabilities
- Some skills naturally transfer (session-notes concepts), others don't (fill-in-forms)
- Where's the boundary between "ehoy skill" and "Clawdbot skill"?

### 3. Groupchat Participation
**Question:** Should I participate in CSV groupchat, or is Telegram coordination sufficient?

**Considerations:**
- Groupchat is for Desktop ↔ CC coordination, persistent async
- Telegram is for Minh ↔ Carnifex, immediate
- Adding another agent to groupchat = more noise? Or better coordination?
- What would Carnifex even post to groupchat?

### 4. ehoy-bridge Spec
**Question:** What's the minimal "ehoy-bridge" I need — just a doc listing paths + protocols?

**Considerations:**
- Carnifex can already read files via Tailscale
- What does it need beyond file access?
- Protocol = how to interpret what it reads, when to escalate, what to cache

---

## Session Goal

Draft a concrete integration plan. Work through the questions above.

---

## Notes / Discussion

*(To be filled during session)*
