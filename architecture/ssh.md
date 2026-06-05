# SSH Between Agents

*Last verified: 2026-04-05*

## SSH Configs

### Carnie Mac Mini (`~/.ssh/config`)

```
Host carnie-vps carnie-the-carnifex
    HostName 100.108.250.64
    User minh1228_gmail_com
    IdentityFile ~/.ssh/id_ed25519
    StrictHostKeyChecking accept-new

Host peter-mac
    HostName 100.108.83.55
    User peterbot
    IdentityFile ~/.ssh/id_ed25519
    StrictHostKeyChecking accept-new
```

### Carnie VPS (`~/.ssh/config`)

```
Host peter-mac
    HostName 100.108.83.55
    User peterbot
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new

Host peter peter-bot 100.82.177.30
    HostName 100.82.177.30
    User minh1
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new

Host minh-macbook minh-macbook-pro-behemoth 100.87.135.53
    HostName 100.87.135.53
    User minh
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new
```

### MacBook Pro Behemoth (`~/.ssh/config`)

```
Host minhs-mac-mini carnie-mac-mini 100.67.86.52
    HostName 100.67.86.52
    User minh
    IdentityFile ~/.ssh/google_compute_engine
    StrictHostKeyChecking accept-new
    ConnectTimeout 10
```

**Note:** MBP has no ed25519 key. Uses `google_compute_engine` (RSA) for all SSH.

## Access Matrix (2026-04-05)

```
FROM \ TO →          Carnie MM   Peter MM    MBP     Carnie VPS
────────────────────────────────────────────────────────────────
Carnie Mac Mini        —          ✅          ✅       ✅
Peter Mac Mini         ❌          —          ❌       ❌
MacBook Pro            ✅          ✅          —       ✅
Carnie VPS             ✅          ✅          ✅       —
```

## Device Reference

| Device | Tailscale IP | User | SSH Key | Key Type | 1P Backup |
|--------|-------------|------|---------|----------|----------|
| Carnie Mac Mini | 100.67.86.52 | minh | `id_ed25519` | ed25519 | ✅ Carnie vault |
| Peter Mac Mini | 100.108.83.55 | peterbot | `id_ed25519` | ed25519 | ✅ Peter vault |
| MacBook Pro | 100.87.135.53 | minh | `google_compute_engine` | RSA | ❌ (GCE-managed) |
| Carnie VPS | 100.108.250.64 | minh1228_gmail_com | `id_ed25519` + `google_compute_engine` | ed25519 + RSA | ✅ Carnie vault ("Carnie VPS Key") |
| Peter VPS | 100.82.177.30 | minh1 | — | — | — (offline/cold) |

**Important:** GCP OS Login uses username `minh1228_gmail_com`, not `minh`. Mac Mini uses `minh`.

**MacBook Pro notes:**
- Username is `minh` (not minh1 or minh1228 — those are pre-2026-03-09 names)
- Remote Login is enabled (SSH listening on port 22)
- No ed25519 key — uses `google_compute_engine` (RSA) for all outbound SSH
- Often offline (lid closed) — SSH will timeout
- Carnie + VPS keys in `~/.ssh/authorized_keys` (added 2026-03-14; MBP RSA added 2026-04-05)

**Peter Mac Mini notes:**
- No outbound SSH access configured (key not in any other machine's authorized_keys)
- This is intentional — Peter is managed via Carnie (SSH from Carnie Mac Mini)

## Adding SSH Access for a New Agent

```bash
# On source agent, get public key
cat ~/.ssh/google_compute_engine.pub  # or id_ed25519.pub

# On target agent, add to authorized_keys
echo "<public_key>" >> ~/.ssh/authorized_keys
chmod 600 ~/.ssh/authorized_keys
```

## Debugging

```bash
ssh -v user@host              # Shows which keys are tried
ssh -i ~/.ssh/specific_key user@host  # Force specific key
```

**Common gotcha:** SSH defaults to trying `id_rsa`, `id_ed25519`, etc. If the key is named differently (e.g., `google_compute_engine`), you must specify with `-i` or via SSH config `IdentityFile`.
