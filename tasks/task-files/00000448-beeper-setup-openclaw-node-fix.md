# Task #448: Beeper Setup + OpenClaw Node Fix

## Source

Created by: Carnie (OpenClaw)
Date: 2026-02-25
Related: #435 (Beeper setup)

## Slack Thread

Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1771963075476439
Channel: C08HLS8N831 | thread_ts: 1771963075.476439

## Prompt

Two related goals — both involve getting Minh's MacBook properly connected to the agent ecosystem.

### Part 1: Beeper Setup & Test

Beeper is a unified messaging app. Minh wants it set up on his MacBook (and eventually iPhone).

**What we know (from thread research):**
- Beeper Desktop has a local REST API on `localhost:23373`
- It has a built-in MCP server for Claude Code integration
- Supports iMessage natively on Mac (bridges through local macOS Messages framework)
- On-device connections = most private (no data through Beeper servers)
- SDKs available: TypeScript, Python, Go

**Tasks:**
1. Install Beeper Desktop on MacBook if not already installed
2. Set up with Minh's account (may need his input for auth)
3. Enable the MCP server — verify Claude Code can access it
4. Test: read a recent chat message via the API to confirm it works
5. Document the setup in a sensible location

### Part 2: OpenClaw Node + Tailscale Fix

Carnie (OpenClaw agent on GCP) needs to reach Minh's MacBook. The OpenClaw node `minh-macbook` was paired but keeps showing disconnected.

**What we know:**
- Node ID: `d1ef7275fd34c7f1b88b8839b31e9a7e65387eeab3222ac9faa5a4615f3b7951`
- LaunchAgent `ai.openclaw.node` is registered on macOS
- macOS notification confirmed registration, but node process fails to connect to gateway
- MacBook Tailscale IP: `100.87.135.53`
- Carnie's gateway is on GCP

**Tasks:**
1. Check `openclaw node status` on MacBook — what does it say?
2. Check LaunchAgent logs: `log show --predicate 'process == "openclaw"' --last 1h`
3. Check if Tailscale is running: `tailscale status`
4. Debug the connection — common issues: gateway URL mismatch, auth token expired, firewall
5. Get the node connected and verify Carnie can reach it
6. Ensure the node LaunchAgent is configured for always-on (restart on failure, load at login)
7. Document the setup in Carnie's workspace: update `TOOLS.md` with node connection details, Tailscale config, and troubleshooting notes

### Part 3: Documentation

Update `/Users/minh/local/ehoy/.claude/reference/` or relevant docs with:
- Beeper API access details (port, MCP config)
- OpenClaw node connection details
- Tailscale setup for MacBook ↔ GCP connectivity
- How to restart/troubleshoot if things break

## Verification

- [ ] Beeper Desktop installed and running on MacBook
- [ ] Beeper MCP server accessible from Claude Code
- [ ] Successfully read a chat message via Beeper API
- [ ] `openclaw node status` shows connected on MacBook
- [ ] Carnie can reach MacBook via node (test: `nodes run minh-macbook echo "hello"` or similar)
- [ ] LaunchAgent configured for always-on (survives reboot)
- [ ] Documentation updated

## Notes

- Part 2 may require Minh's input for auth tokens or gateway config
- Beeper auth will definitely need Minh (account credentials)
- If blocked on either part, continue the other — they're independent
- Post progress to the Slack thread above

## Progress

*(Agent fills this in during execution)*
