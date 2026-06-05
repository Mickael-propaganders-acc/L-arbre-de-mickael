# Tailscale Network

*Last verified: 2026-04-15*

All agents communicate over the same tailnet (`tailcc8211`).

> **[CUSTOM]** This file documents custom Tailscale Serve configuration for the Carnie gateway and macOS Firewall workarounds for Homebrew Node.js upgrades. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Tailscale Serve (Carnie Gateway)

*Configured 2026-04-14.* The Carnie gateway uses Tailscale Serve to expose itself to remote nodes, instead of binding directly to the Tailscale IP.

**Why:** Binding directly (`gateway.bind: "lan"` or `"tailnet"`) exposes the Node.js process to inbound network connections, which the macOS Application Firewall silently blocks when the Node.js binary path changes (e.g., after `brew upgrade node`). The firewall allows TCP SYN-ACK at the kernel level but drops application data — connections appear to establish but the TLS handshake hangs indefinitely. This is extremely hard to diagnose because `nc -z` succeeds but `curl` and WebSocket connections time out.

**How it works:**
1. Gateway binds to `loopback` only — no inbound network exposure, firewall irrelevant
2. Tailscale Serve terminates TLS and proxies `https://minhs-mac-mini.tailcc8211.ts.net` → `http://127.0.0.1:18789`
3. Remote nodes (Behemoth) connect via `wss://minhs-mac-mini.tailcc8211.ts.net:443`
4. Gateway TLS is disabled (`tls.enabled: false`) since Tailscale handles it

**Mac Mini config** (`~/.openclaw/openclaw.json`):
```json
{
  "gateway": {
    "bind": "loopback",
    "tailscale": { "mode": "serve" },
    "tls": { "enabled": false },
    "remote": { "url": "wss://minhs-mac-mini.tailcc8211.ts.net" }
  }
}
```

**Behemoth node config** (`~/.openclaw/node.json`):
```json
{
  "gateway": {
    "host": "minhs-mac-mini.tailcc8211.ts.net",
    "port": 443,
    "tls": true
  }
}
```

Behemoth's LaunchAgent must match: `openclaw node install --force --host minhs-mac-mini.tailcc8211.ts.net --port 443 --tls`

**Key gotcha:** `openclaw node restart` regenerates `node.json` from the LaunchAgent's `--host`/`--port` args. If the plist has stale values, `node.json` gets overwritten with the wrong host. Always use `openclaw node install --force --host ... --port ... --tls` to set the canonical source of truth, not manual edits to `node.json`.

## Hosts

| Host | Tailscale IP | Hostname | Role |
|------|-------------|----------|------|
| **Carnie Mac Mini** | `100.67.86.52` | `minhs-mac-mini` | **Carnie PRIMARY** |
| Carnie VPS | `100.108.250.64` | `carnie-gcp-vps` | Carnie cold fallback (e2-micro) |
| **Peter Mac Mini** | `100.108.83.55` | `peters-mac-mini` | **Peter PRIMARY** |
| Peter VPS | `100.82.177.30` | `peter-gcp-vps` | Peter cold fallback (e2-micro) |
| MacBook Pro | `100.87.135.53` | `minh-macbook-pro-behemoth` | Node host for Carnie |
| Minh's Laptop | `100.85.121.35` | `minhlaptop` | Windows, often offline |
| **Minh's iPhone** | `100.83.205.73` | `minh-iphone-17-pro-max-kraken` | iOS, enables HA remote location tracking via Tailscale |

## Quick Commands

```bash
tailscale status          # Check all nodes
tailscale ping <hostname> # Test connectivity
```

## Taildrop (peer-to-peer file transfer)

Tailscale's built-in file transfer between any two peers in the tailnet. Like AirDrop but works across networks (LAN, WAN, NAT-traversed via DERP relay if needed), end-to-end encrypted, scriptable from the CLI.

**Enabled by default** at the tailnet level (verified 2026-05-30 — `https://tailscale.com/cap/file-sharing` cap present on `minh-macbook-pro-behemoth`'s capability list, no admin-console flip required). Available on every peer running a current Tailscale client (1.x+).

### Send a file

```bash
tailscale file cp ~/snapshot.png carnie-mac-mini:    # trailing colon = inbox of that peer
tailscale file cp big.tar.gz minh-iphone-17-pro-max-kraken:
```

### Receive

Files land in the peer's Tailscale inbox. To move them out:

```bash
tailscale file get ~/Downloads/                       # move all to ~/Downloads
tailscale file get --wait ~/Downloads/                # block until a file arrives (great for cron consumers)
tailscale file get --conflict=rename ~/Downloads/     # auto-rename instead of skip on collision
```

On macOS the Tailscale menubar app shows pending Taildrop files visually; on iOS the Tailscale app integrates with the system Share Sheet ("Share → Tailscale → pick device"). Linux peers use only the CLI.

### Why it's useful for the agent fleet

- Agent on Carnie generates a screenshot/PDF/log → `tailscale file cp` to behemoth's inbox → cron on behemoth runs `tailscale file get` and moves into the appropriate ehoy-data subdir. No scp keys, no Dropbox round-trip, no inotify gymnastics.
- iPhone-captured photo → Share Sheet → behemoth's inbox → manual or automated ingestion. Bypasses iCloud Photos for one-off transfers.
- Faster than AirDrop on big files (uses wired LAN when available, picks direct path).

Does not work for *streaming* / live data — it's whole-file transfer only. For continuous sync use `rsync` or `syncthing` over Tailscale (see the Decision Matrix below).


## Troubleshooting

### Tailscale Serve breaks WebSocket upgrade (2026-03-29)

**Status:** resolved (2026-04-14)
**Symptom:** Node connections time out despite TCP being established.
**Error:** Gateway never sees the WebSocket connection.
**Affects:** Any host with Tailscale Serve enabled.

**Mechanism:** Originally believed to be HTTP/2 vs WebSocket incompatibility. Actual root cause discovered 2026-04-14: the macOS Application Firewall had a stale Node.js allowlist entry (pointed to `/opt/homebrew/Cellar/node/25.6.1/bin/node` when the actual binary was `25.9.0_1`). The firewall silently dropped inbound application data while allowing TCP SYN-ACK — making it look like a protocol issue.

**Workaround:** Switched to Tailscale Serve (`gateway.bind: "loopback"`, `gateway.tailscale.mode: "serve"`). Gateway no longer accepts inbound network connections, bypassing the firewall entirely. WebSocket upgrade works correctly through Tailscale Serve as of tailscaled 1.94.2.

**Lesson:** When `nc -z` succeeds but `curl`/WebSocket connections hang, check macOS Application Firewall (`/usr/libexec/ApplicationFirewall/socketfilterfw --listapps`) for stale binary paths. Homebrew upgrades change the Cellar path, invalidating firewall rules.

### macOS Firewall + Homebrew Node.js (2026-04-14)

**Status:** resolved (mitigated by Tailscale Serve; underlying cause still exists)
**Symptom:** Remote nodes connect via TCP but TLS handshake hangs; gateway never receives data
**Error:** `SSL connection timeout` (curl), `node host gateway connect failed` (OpenClaw node)
**Affects:** Any macOS host where Node.js was upgraded via Homebrew while the Application Firewall is enabled

**Mechanism:** macOS Application Firewall allowlists binaries by *absolute path*. Homebrew installs each version to a versioned Cellar path (`/opt/homebrew/Cellar/node/25.9.0_1/bin/node`). When `brew upgrade node` installs a new version, the old Cellar path becomes stale. The firewall allows TCP SYN-ACK (kernel-level) but silently drops application data to the new binary. This produces a uniquely confusing failure: `nc -z` succeeds, connections show ESTABLISHED in `netstat`, but no data ever reaches the application. Localhost connections bypass this check.

**Workaround (if not using Tailscale Serve):**
```bash
# After every brew upgrade node:
NODE_PATH=$(readlink -f /opt/homebrew/opt/node/bin/node)
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add "$NODE_PATH"
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --unblockapp "$NODE_PATH"
```

**Permanent fix:** Use Tailscale Serve (see above) — gateway stays on loopback, firewall is irrelevant.

**Obsolescence signal:** If macOS changes the firewall to track symlinks or Homebrew stops using versioned Cellar paths, this entry is obsolete. Test: upgrade Node via Homebrew, check if the firewall auto-updates the allowlist entry.

## Controlling Another Machine (Agent Remote Edit)

*Added 2026-05-29 after the Mickaël session.*

When carnie needs to read/edit/refactor files on someone else's machine, two paths exist. They have very different ergonomics — pick deliberately, don't default to the "proper" one.

### Decision matrix

| Goal | Use | Why |
|------|-----|-----|
| Long-lived agent surface on their box (their own carnie, persistent) | **OpenClaw node pairing** | Designed for this; gives `nodes` tool access, plugin scope, identity |
| One-off cleanup / audit / refactor on their box | **SSH over Tailscale** | Boring, reliable, zero pairing/caps handshake; works in minutes not hours |
| File sync only | `rsync` or `syncthing` over Tailscale | Don't dress up file transfer as a network problem |
| Pair-programming style live edit | Cursor Remote-SSH or VS Code Live Share | Human-in-loop, not agent path |

**Heuristic:** if the work fits in one session and the remote human is around, *just SSH*. Node pairing pays for itself only when you want a persistent agent presence.

### Why we ended up on SSH for Mickaël (2026-05-29)

Tried OpenClaw node pairing first (the "proper" path). Spent several hours on what looked like a clean pairing but a broken capability registration:

- WebSocket connected (HTTP 101), gateway events flowed both directions ✅
- Mickaël's node registered with `caps: []` instead of `caps: ["system"]` ❌
- Falsified hypotheses: 5.27 regression (downgraded to 5.18, same), Codex plugin (disabled, same), stale config (moved aside, same)
- Open suspects: Node.js 25.9 on his box (OpenClaw recommends node 22 LTS), or corrupted npm install tree from version-hopping
- **Resolution:** abandoned node pairing, fell back to SSH over Tailscale. Audit completed inside an hour.

**Lesson:** node pairing has subtle client-side failure modes around `caps` registration that are hard to debug remotely. If `nodes status` shows the host as paired+online but `caps: []`, don't chase it on a deadline — switch to SSH. File a repro upstream when you have time.

### SSH over Tailscale recipe

Assuming both machines are on the tailnet and the remote has Tailscale SSH enabled (or a normal `~/.ssh/authorized_keys`):

```bash
# From carnie's host
ssh <user>@<their-tailscale-hostname>
# e.g. ssh mickaelcoulibaly000@macbook-pro-de-mickael13
```

For agent-driven SSH (carnie running commands on their box), wrap each call with a manifest scope to avoid scope creep:

- Maintain a `~/CARNIE_AUDIT.md` (or similar) on the target machine listing exactly which paths are in scope
- Never `rm` outside the manifest, even if it looks safe
- Default to read-only / `mv` to `.OLD-<timestamp>` for one cycle before any hard delete
- Get explicit owner go-ahead before destructive ops, even when the remote user has pre-approved

### When to revisit node pairing

- Their box gets stable (LTS Node, clean npm tree, fresh OpenClaw install)
- You want recurring/scheduled work on their machine, not a one-shot
- The `caps: []` regression class is understood / fixed upstream

Until then, SSH is the boring correct answer for ad-hoc multi-machine control.

## Hostname Changes Log

- **2026-02-22:** Tailscale devices renamed: `carnie-the-carnifex` → `carnie-gcp-vps`, `peter-bot` → `peter-gcp-vps`, `macbook-pro-2` → `minh-macbook-pro`
- **2026-03-23:** MacBook Tailscale hostname changed: `minh-macbook-pro` → `minh-macbook-pro-behemoth` (to match local macOS hostname `Minh-Macbook-Pro-Behemoth`)
- **2026-04-05:** iPhone added to tailnet as `iphone182`, renamed to `minh-iphone-17-pro-max-kraken`. Enables HA Companion App to reach Mac Mini (`100.67.86.52:8123`) from outside home WiFi — the missing piece for reliable location tracking.
