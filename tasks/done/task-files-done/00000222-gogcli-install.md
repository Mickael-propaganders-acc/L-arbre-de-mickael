# Task #00000222: Install gogcli for Google Suite CLI access

## Prompt

Install gogcli (github.com/steipete/gogcli) as ehoy's Google Suite CLI retrieval layer.

**Read first:**
- `.claude/CLAUDE.md`
- `secrets/` — existing OAuth credentials

**Context:** We already have Google Cloud Console OAuth credentials at `secrets/client_secret_*.json` with Gmail/Drive/Calendar APIs enabled (from 2026-01-06 setup). gogcli can likely use these.

**Steps:**

1. Install Go
```powershell
winget install GoLang.Go
```
Close and reopen terminal. Verify: `go version`

2. Clone and build to `ehoy-data/toolkit/gogcli/`
```powershell
cd C:\Users\minh1\local\ehoy-data\toolkit
git clone https://github.com/menhguin/gogcli
cd gogcli
go build -o gog.exe ./cmd/gog
```

3. OAuth setup — check gogcli README for how to use existing credentials. Either:
   - Copy/symlink `secrets/client_secret_*.json` to where gogcli expects
   - Set environment variable
   - Pass `--credentials` flag
   
Then run `.\gog.exe auth add` (will open browser for OAuth).

4. Verify with test queries (see Verification section)

## Verification

- [x] `Test-Path "C:\Users\minh1\local\ehoy-data\toolkit\gogcli\gog.exe"` returns True
- [x] `C:\Users\minh1\local\ehoy-data\toolkit\gogcli\gog.exe gmail search "newer_than:7d" --max 2 --json` returns JSON with email data
- [x] `C:\Users\minh1\local\ehoy-data\toolkit\gogcli\gog.exe drive ls --max 2 --json` returns JSON with file data (Note: `drive search` requires a query, use `drive ls` for listing)

## Progress

### 2026-01-12 14:44
**Session:** 35ced59d-159c-458c-8b93-3e831a528576
**Task:** #00000222 gogcli-install
**Started:** Reading context, checking prerequisites...

### 2026-01-12 15:05
**Step 1 completed:** Go 1.25.5 installed via winget
**Proceeding to:** Clone and build gogcli

### 2026-01-12 15:26
**Step 2 completed:** gogcli cloned and built (gog.exe 27MB)
**Step 3 completed:** OAuth credentials configured from secrets/client_secret_*.json
**Proceeding to:** Run OAuth browser flow

### 2026-01-12 15:34
**Step 4 completed:** OAuth browser flow successful
**Account authorized:** minh1228@gmail.com (services: calendar,contacts,docs,drive,gmail,people,sheets,tasks)

**Verification:**
✅ `Test-Path "C:\Users\minh1\local\ehoy-data\tools\gogcli\gog.exe"` — True
✅ `gog.exe gmail search "newer_than:7d" --max 2 --json` — returns JSON with email data
✅ `gog.exe drive ls --max 2 --json` — returns JSON with file data (Drive folders listed)

**Done.** Awaiting Minh confirmation to archive.

### 2026-01-12 16:02
**Folder rename:** Moved from `ehoy-data/tools/gogcli` to `ehoy-data/toolkit/gogcli`
**Source:** Recloned from menhguin/gogcli fork (cleaner than fighting with file locks)
**Updated:** Task file references to new path
**Re-verified:** Gmail and Drive queries working with new path

### 2026-01-12 16:08
**Confirmed complete by Minh.**
**Created:** `ehoy-data/README.md` with gogcli usage instructions and folder structure
**Archiving task.**

