# gogcli - Google Suite CLI

**Source:** [github.com/steipete/gogcli](https://github.com/steipete/gogcli)  
**Install:** `go install github.com/steipete/gogcli/cmd/gog@latest`

---

## Auth

```powershell
gog auth login                         # Personal account
gog auth login --account minh@hud.so   # Work account
gog auth list                          # List accounts
```

**"invalid_grant" error** → Token expired, run `gog auth login`

---

## Gmail

```powershell
gog gmail search "<query>" --max N --json
gog gmail thread <thread_id> --json
```

**Query syntax** (standard Gmail operators):
- `newer_than:1d`, `newer_than:7d`, `newer_than:30d`
- `from:<email>`, `to:<email>`
- `subject:<text>`
- `is:unread`, `is:starred`
- `has:attachment`
- `after:2026/01/01`, `before:2026/02/01`

---

## Drive

```powershell
gog drive ls --max N --json
gog drive ls "My Drive/HUD" --json
gog drive search "<query>" --max N --json
gog drive download <file_id> -o ./output.pdf
```

---

## Calendar

```powershell
gog calendar events --max N --json
gog calendar events --days 7 --json
gog calendar calendars --json
```

---

## Contacts

```powershell
gog contacts list --max N --json
gog contacts search "<name>" --json
```

---

## Common Flags

| Flag | Effect |
|------|--------|
| `--json` | JSON output (use for parsing) |
| `--max N` | Limit results |
| `--account EMAIL` | Use specific account |
