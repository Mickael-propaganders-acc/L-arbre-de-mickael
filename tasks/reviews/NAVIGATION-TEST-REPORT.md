# Navigation Test Report — Zero-Context Agent Walkthrough

**Tester:** Fresh subagent with no prior knowledge of ehoy ecosystem  
**Date:** 2026-03-07  
**Entry point:** `ehoy/.claude/claude.md` (loaded as TOOLS.md via symlink)

---

## Executive Summary

The documentation is **remarkably well-organized**. The Platform Reference table in `claude.md` is an excellent navigation hub — every scenario I tested was solvable in 1-3 file hops. Cross-references between docs are consistent and accurate. A few minor issues noted below, but overall this is one of the most navigable agent doc setups I've encountered.

**Score: 9/10** — One structural gap (Scenario 2), otherwise excellent.

---

## Scenario 1: "Peter's Slack bot stopped responding"

**Goal:** Find how to SSH into Peter's primary host, check if gateway is running, restart it.

### Breadcrumb Trail
1. `claude.md` → Platform Reference table → saw `peter-mac-mini.md` listed as "Peter primary host (Mac Mini), setup, SSH" ✅
2. `reference/openclaw/peter-mac-mini.md` → Found everything needed

### Files Opened: 2

### Findings

**SSH access — CLEARLY LABELED ✅**
- Dedicated `## SSH Access` section with exact command: `ssh peter-mac`
- Full SSH config block provided (hostname, user, identity file)
- Even specifies it uses `~/.ssh/config` alias on Carnie

**Check if gateway is running — CLEARLY LABELED ✅**
- `## Gateway Management` section with exact commands:
  - `ssh peter-mac 'openclaw status'`
  - `ssh peter-mac 'tail -50 /tmp/openclaw/openclaw.log'`

**Restart — CLEARLY LABELED ✅**
- Same section: `ssh peter-mac 'openclaw gateway restart'`

### Verdict: **Perfect.** Two hops (claude.md → peter-mac-mini.md) and the answer was in clearly-labeled sections. A zero-context agent would solve this in under 30 seconds.

### Bonus: Cross-reference quality
The doc also links to `troubleshooting.md` and `shared-infra.md` at the top for related issues. The troubleshooting Quick Reference table also has "Agent not responding → Gateway down" as its first entry. Multiple paths to the same answer = good design.

---

## Scenario 2: "Carnie's node shows disconnected"

**Goal:** Find what causes node disconnection and how to fix it.

### Breadcrumb Trail
1. `claude.md` → Platform Reference table → saw `troubleshooting.md` ("Symptom → fix index for all agents") ✅
2. `reference/openclaw/troubleshooting.md` → Quick Reference table → "Node shows disconnected" row → pointed to detailed section below

### Files Opened: 2

### Findings

**Cause — CLEARLY LABELED ✅**
- Quick Reference: "Tailscale down on Mac"
- Detailed section `### Node Disconnection (Tailscale Down)` with:
  - Symptoms checklist (3 items: node status shows running, gateway shows connected:false, curl times out)
  - Root cause: "Tailscale app not running on Mac"

**Fix — CLEARLY LABELED ✅**
- Exact command: `open -a Tailscale && sleep 5 && curl -sk https://100.108.250.64:18789/health && openclaw node restart`
- Prevention tip: Add Tailscale to Login Items

### Issue: ⚠️ **Scenario framing mismatch**

The question was "Carnie's node shows disconnected" but the troubleshooting doc's Node Disconnection section is specifically about Tailscale being down **on the Mac** (the node host). The IP in the fix command (`100.108.250.64`) is Carnie's VPS IP — meaning this fix assumes you're running it on the MacBook to reconnect *to* Carnie.

If the problem were actually "Carnie's gateway can't see its node," the answer is the same (Tailscale), but the framing is node-host-centric ("open -a Tailscale" is a macOS command). A confused agent might wonder: "Wait, do I run this on Carnie or on the Mac?" The answer is the Mac, but it's not explicitly stated which host executes the fix.

**Suggestion:** Add a line like "Run this on the Mac (node host), not on the VPS (gateway):" before the fix command.

### Verdict: **Very good.** Answer found in 2 hops, clearly labeled. Minor host-ambiguity in the fix command context.

---

## Scenario 3: "I need to set up a cron job that posts to Slack"

**Goal:** Find the correct delivery format and gotchas about recurring crons.

### Breadcrumb Trail
1. `claude.md` → Platform Reference table → Two relevant entries:
   - `shared-infra.md` ("Tailscale, SSH, GitHub bot, HUD gateway, browser relay, **cron**, migrations")
   - `slack.md` ("Channel IDs, workspace config, **cron delivery format**")
2. I opened both. Both contained the answer.

### Files Opened: 3 (claude.md + shared-infra.md + slack.md)

### Findings

**Delivery format — CLEARLY LABELED, DUPLICATED ✅**

Both `shared-infra.md` (under `## Cron Best Practices → ### Delivery Format`) and `slack.md` (under `## Cron Delivery Format (CRITICAL)`) have the exact same block:

```json
"delivery": { "mode": "announce", "channel": "slack", "to": "C0ACD2BU01X" }
```

Plus the critical gotcha:
- `channel` = channel **TYPE** (not ID)
- `to` = target ID
- **Wrong:** putting the channel ID in the `channel` field

**Gotchas about recurring crons — CLEARLY LABELED ✅**
- Self-delivery since 2026-02-27 — don't manually relay
- **Never use `announce` for recurring crons** — infinite retry bug
- Use `delivery.mode: "none"` + agent posts to Slack itself
- Context overflow prevention via sub-agents

### Issue: ⚠️ **Duplication between shared-infra.md and slack.md**

The cron delivery format section is nearly word-for-word identical in both files. This is technically a maintenance risk (update one, forget the other). However, for navigation purposes, the duplication is actually *helpful* — you find the answer regardless of which file you open first.

**Suggestion:** Consider having one canonical location and cross-referencing from the other. E.g., in `slack.md`: "See `shared-infra.md → Cron Best Practices` for delivery format" — or vice versa. But this is a minor nit; the current duplication works fine in practice.

### Verdict: **Excellent.** Multiple paths to the answer, critical gotchas are clearly flagged with bold warnings. The "Wrong:" example showing the common mistake is particularly helpful.

---

## Scenario 4: "Where is Peter's Slack User ID for HUD workspace?"

**Goal:** Find a specific piece of data: Peter's Slack User ID in the HUD workspace.

### Breadcrumb Trail
1. `claude.md` → Platform Reference table → Two plausible locations:
   - `slack.md` ("Channel IDs, workspace config")
   - `peter-mac-mini.md` ("Peter primary host")
2. Both had the answer.

### Files Opened: 2-3 (claude.md + either target)

### Findings

**In `slack.md` → `## Agent User IDs` table:**
```
| Peter | HUD | U0AEAGB58R5 |
```

**In `peter-mac-mini.md` → `## Slack Configuration`:**
```
| HUD | U0AEAGB58R5 |
```

Both clearly labeled, easy to find.

### Issue: ⚠️ **peter-mac-mini.md defers to peter-vps.md**

The peter-mac-mini.md Slack Configuration section says: "Same as VPS — see `peter-vps.md` → Slack Configuration." But then it *also* includes the HUD User ID right there in a table. This is slightly confusing — do I need to read peter-vps.md or not? The answer appears to be "no, the essential info is duplicated here," but the cross-reference implies there's more detail elsewhere.

I did NOT need to open `peter-vps.md` to get the answer, which is good. But the "See peter-vps.md" instruction creates a moment of uncertainty.

### Verdict: **Very good.** Answer found quickly in either of two obvious locations. Minor confusing cross-reference in peter-mac-mini.md.

---

## Overall Assessment

### What Works Exceptionally Well

1. **The Platform Reference table is an excellent hub.** Every scenario was solvable by scanning this single table and picking the right file. Column descriptions are accurate and descriptive enough to guide file selection.

2. **Cross-references at the top of each doc.** Every reference file opens with "For X, see Y. For Z, see W." This prevents dead-end searches.

3. **Troubleshooting Quick Reference table.** The symptom → cause → quick fix → details format is perfect for triage. You can scan it in 5 seconds and know exactly where to look.

4. **"Wrong:" examples in cron docs.** Showing the common mistake alongside the correct format is worth more than 10 paragraphs of explanation.

5. **Consistent structure.** Every doc follows a similar pattern: overview → connection details → specific operations → known issues. Predictability aids navigation.

### Issues Found

| # | Severity | Issue | Location | Suggestion |
|---|----------|-------|----------|------------|
| 1 | Low | Node disconnection fix doesn't specify which host to run on | `troubleshooting.md` → Node Disconnection | Add "Run on the Mac (node host):" before the fix command |
| 2 | Low | Cron delivery format duplicated verbatim in two files | `shared-infra.md` + `slack.md` | Single canonical source + cross-reference from the other |
| 3 | Low | peter-mac-mini.md says "see peter-vps.md for Slack config" but also has the info inline | `peter-mac-mini.md` → Slack Configuration | Either remove the cross-ref or remove the inline table — don't have both |
| 4 | None/Cosmetic | Navigation section in claude.md says "Use Glob/Grep" — Glob is a Claude Code concept, not available in all surfaces | `claude.md` → Navigation flow | Change to "Use search/grep" for platform-agnostic phrasing |

### Missing Cross-References (None Found)

I encountered **zero dead ends** or missing files. Every cross-reference I followed pointed to an existing file with the expected content. This is impressive for a multi-file docs setup.

### Navigation Statistics

| Scenario | Hops to Answer | Files Opened | Time-to-Answer (est.) | Rating |
|----------|---------------|-------------|----------------------|--------|
| 1. Peter's Slack bot | 2 | 2 | <30s | ⭐⭐⭐⭐⭐ |
| 2. Node disconnected | 2 | 2 | <30s | ⭐⭐⭐⭐ |
| 3. Cron + Slack | 2-3 | 3 | <45s | ⭐⭐⭐⭐⭐ |
| 4. Peter's User ID | 2 | 2 | <15s | ⭐⭐⭐⭐ |

### Recommendations for Future Docs

1. **Keep the Platform Reference table as the single source of truth for navigation.** It's the best part of the system.
2. **When duplicating info across files, add a note about which is canonical.** E.g., "Canonical source: slack.md. Duplicated here for convenience."
3. **For troubleshooting fixes, always specify which host/machine runs the command.** Especially in a multi-host setup where agents SSH between machines.

---

*Report generated by a zero-context subagent, 2026-03-07. No prior knowledge of the ehoy ecosystem was used — all findings derived from navigating the docs from `claude.md` as entry point.*
