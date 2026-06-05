# Tailscale Network

*Last verified: 2026-04-15*

All agents communicate over the same tailnet (`tailcc8211`).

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

## Troubleshooting

### Tailscale Serve breaks WebSocket upgrade (2026-03-29)

**Status:** resolved (2026-04-14)
**Symptom:** Node connections time out despite TCP being established
**Error:** Gateway never sees the WebSocket connection
**Affects:** Any host with Tailscale Serve enabled
**Mechanism:** Originally believed to be HTTP/2 vs WebSocket incompatibility. Actual root cause discovered 2026-04-14: the macOS Application Firewall had a stale Node.js allowlist entry (pointed to `/opt/homebrew/Cellar/node/25.6.1/bin/node` when the actual binary was `25.9.0_1`). The firewall silently dropped inbound application data while allowing TCP SYN-ACK — making it look like a protocol issue.
**Resolution:** Switched to Tailscale Serve (`gateway.bind: "loopback"`, `gateway.tailscale.mode: "serve"`). Gateway no longer accepts inbound network connections, bypassing the firewall entirely. WebSocket upgrade works correctly through Tailscale Serve as of tailscaled 1.94.2.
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

## Hostname Changes Log

- **2026-02-22:** Tailscale devices renamed: `carnie-the-carnifex` → `carnie-gcp-vps`, `peter-bot` → `peter-gcp-vps`, `macbook-pro-2` → `minh-macbook-pro`
- **2026-03-23:** MacBook Tailscale hostname changed: `minh-macbook-pro` → `minh-macbook-pro-behemoth` (to match local macOS hostname `Minh-Macbook-Pro-Behemoth`)
- **2026-04-05:** iPhone added to tailnet as `iphone182`, renamed to `minh-iphone-17-pro-max-kraken`. Enables HA Companion App to reach Mac Mini (`100.67.86.52:8123`) from outside home WiFi — the missing piece for reliable location tracking.
