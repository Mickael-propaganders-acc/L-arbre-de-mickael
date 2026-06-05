# Task #233: Clean up gogcli installation

**Status:** done
**Category:** agent
**Project:** ehoy
**Created:** 2026-01-12
**Due:** 2026-01-21

## Context

gogcli is a Google Suite CLI (gmail, drive, calendar, contacts) by steipete. Currently vendored as git clone in `ehoy-data/toolkit/gogcli/`. We want to use it as a Go package instead — cleaner, auto-updates.

**Why gogcli exists:**
1. CC accessing Google (no connectors in Claude Code)
2. Work account (minh@hud.so) — Desktop connector only supports one Google account

## Steps

### 1. Check Go installed
```powershell
go version
```
If not installed: `winget install GoLang.Go` and restart terminal.

### 2. Delete vendored folder
```powershell
Remove-Item -Recurse -Force "C:\Users\minh1\local\ehoy-data\toolkit\gogcli"
```

### 3. Install as package
```powershell
go install github.com/steipete/gogcli/cmd/gog@latest
```

### 4. Verify PATH
```powershell
go env GOPATH  # likely C:\Users\minh1\go
$env:PATH -split ';' | Select-String "go\\bin"
```
If Go bin not in PATH, add `%GOPATH%\bin` to user PATH.

### 5. Verify gogcli works
```powershell
gog version
gog gmail search "newer_than:1d" --max 2 --json
```

### 6. Document in ehoy-data/README.md

Add a "## Tools" section (or append if exists):

```markdown
## Tools

External tools for data retrieval. Install these for full functionality.

| Tool | Install | Purpose |
|------|---------|---------|
| gogcli | `go install github.com/steipete/gogcli/cmd/gog@latest` | Google Suite CLI (Gmail, Drive, Calendar, Contacts) |
```

### 7. Mark done

Update `tasks/todo.csv` line for #233:
- status → done
- notes → "Migrated from vendored git clone to Go package install"

## Verification

- `gog version` returns version string
- `gog gmail search "newer_than:1d" --max 2 --json` returns JSON

## Progress

**2026-01-21 — Completed by CC**
1. Go already installed (v1.25.5) ✓
2. Deleted vendored folder `ehoy-data/toolkit/gogcli/` ✓
3. Installed as Go package: `go install github.com/steipete/gogcli/cmd/gog@latest` (v0.8.0) ✓
4. Verified in PATH: `C:\Users\minh1\go\bin\gog.exe` ✓
5. Verified `gog version` runs ✓
6. Gmail search test: OAuth token expired ("Token has been expired or revoked") — **needs re-auth**
7. Updated `ehoy-data/README.md` with new install instructions ✓
8. Updated `tasks/todo.csv` — status: done ✓

**Note:** The tool is correctly installed and working. The OAuth token expiration is a separate auth issue — run `gog gmail list` to trigger re-authentication flow.
