# Task #00000502: Rename MacBook Pro → Macbook-Pro-Hive-Fleet-Behemoth (Full Rename)

## Slack Thread

Thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1772961329907539
Channel: C0ABMV03NJF | thread_ts: 1772961329.907539

## Prompt

Rename this MacBook Pro fully — hostname, account short name, home directory — so the terminal shows `minh@Macbook-Pro-Hive-Fleet-Behemoth` instead of `minh1@MacBook-Pro-2`.

**Why the full name:** Need to identify it as a MacBook Pro by sight AND keep it unique on networks (macOS auto-renames duplicate "MacBook Pro" hostnames). Hive Fleet Behemoth = Tyranid naming convention for the ehoy ecosystem.

### Phase 1: Hostname Rename (safe, immediate)

```bash
sudo scutil --set ComputerName "Macbook-Pro-Hive-Fleet-Behemoth"
sudo scutil --set HostName "Macbook-Pro-Hive-Fleet-Behemoth"
sudo scutil --set LocalHostName "Macbook-Pro-Hive-Fleet-Behemoth"
sudo dscacheutil -flushcache
```

**Note:** ComputerName was already set to `Macbook-Pro-Hive-Fleet-Behemoth` via System Settings. HostName and LocalHostName still need setting (HostName returned "not set", LocalHostName still `MacBook-Pro-2`).

Verify hostname changes took effect before proceeding.

### Phase 2: Account Short Name Rename (minh1 → minh)

This is the real rename. Full macOS account short name change:

1. Create a temporary admin account (System Settings → Users & Groups → Add Account) — or via CLI:
   ```bash
   sudo dscl . -create /Users/tempadmin
   sudo dscl . -create /Users/tempadmin UserShell /bin/zsh
   sudo dscl . -create /Users/tempadmin RealName "Temp Admin"
   sudo dscl . -create /Users/tempadmin UniqueID 550
   sudo dscl . -create /Users/tempadmin PrimaryGroupID 20
   sudo dscl . -create /Users/tempadmin NFSHomeDirectory /Users/tempadmin
   sudo dscl . -passwd /Users/tempadmin <choose-password>
   sudo dscl . -append /Groups/admin GroupMembership tempadmin
   sudo createhomedir -c -u tempadmin
   ```
2. Log out of `minh1`, log into `tempadmin`
3. Rename home directory: `sudo mv /Users/minh1 /Users/minh`
4. Update account:
   ```bash
   sudo dscl . -change /Users/minh1 NFSHomeDirectory /Users/minh1 /Users/minh
   sudo dscl . -change /Users/minh1 RecordName minh1 minh
   ```
5. Log out of `tempadmin`, log into `minh`
6. Verify everything works, then delete tempadmin:
   ```bash
   sudo dscl . -delete /Users/tempadmin
   sudo rm -rf /Users/tempadmin
   ```

**⚠️ Risk notes:**
- Keychain may need re-auth (login keychain path changes)
- Any hardcoded `/Users/minh1` paths in configs, scripts, or apps will break
- Spotlight index may need rebuilding
- Homebrew paths should be fine (uses `/opt/homebrew/`)

**Minh's call:** He wants to rip off the bandaid now before adding more stuff. Do it.

**Do not proceed to Phase 3 until Phase 2 verification passes.**

### Phase 3: Post-Rename Verification (safest first, expand out)

Run checks in order from safest/most critical to least:

**Tier 1 — Core identity:**
```bash
whoami                            # → minh
echo $HOME                        # → /Users/minh
hostname                          # → Macbook-Pro-Hive-Fleet-Behemoth
scutil --get ComputerName         # → Macbook-Pro-Hive-Fleet-Behemoth
scutil --get HostName             # → Macbook-Pro-Hive-Fleet-Behemoth
scutil --get LocalHostName        # → Macbook-Pro-Hive-Fleet-Behemoth
ls /Users/                        # → minh exists, minh1 gone
```

**Tier 2 — Dev tools:**
```bash
ssh -T git@github.com             # → authenticates
brew doctor                       # → no warnings
git -C ~/local/ehoy status        # → repo intact
```

**Tier 3 — Network/services:**
```bash
tailscale status                  # → shows Macbook-Pro-Hive-Fleet-Behemoth
```
If Tailscale still shows old name:
```bash
sudo tailscale down && sudo tailscale up
```

**Tier 4 — Carnie verification (remote):**
Once Tiers 1-3 pass, Carnie will verify from GCP:
- Tailscale node discovery — can see and reach Macbook-Pro-Hive-Fleet-Behemoth
- Node invoke test — command lands
- File read via node — ehoy files accessible

**Read first:**
- `.claude/CLAUDE.md` — general principles

## Verification

- [ ] `whoami` returns `minh`
- [ ] `echo $HOME` returns `/Users/minh`
- [ ] `hostname` returns `Macbook-Pro-Hive-Fleet-Behemoth`
- [ ] `scutil --get ComputerName` returns `Macbook-Pro-Hive-Fleet-Behemoth`
- [ ] `scutil --get LocalHostName` returns `Macbook-Pro-Hive-Fleet-Behemoth`
- [ ] `ls /Users/minh` exists and contains expected files
- [ ] `ls /Users/minh1` does NOT exist
- [ ] `ssh -T git@github.com` authenticates
- [ ] `brew doctor` passes
- [ ] `git -C ~/local/ehoy status` works
- [ ] `tailscale status` shows `Macbook-Pro-Hive-Fleet-Behemoth`
- [ ] Carnie can reach Macbook-Pro-Hive-Fleet-Behemoth via Tailscale node invoke

## Progress

### 2026-03-08 01:35
**Created** by Carnie. Ready for Claude Code pickup on local MacBook.
