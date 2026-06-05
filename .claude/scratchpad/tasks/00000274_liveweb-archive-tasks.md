# Task #274: Archive LiveWeb Tasks (creator=Minh)

## Source

Chat: Current Desktop session
Date: 2026-01-23
Dylan's request: 5 tasks archived by today's standup (Jan 23 EOD)

---

## Prompt

Archive the first 5-10 LiveWeb tasks created by Minh using the automated workflow from `ARCHIVING.md`.

**Repo location:** `C:\Users\minh1\local\rfp-liveweb`

**Filter criterion:** creator = "minh" or "Minh" (case-insensitive)

### Workflow (from ARCHIVING.md)

For each task:

1. **Get trace ID** — Find tasks created by Minh from HUD platform or spreadsheet
2. **Extract ARCHIVE MISS URLs:**
   ```bash
   cd C:\Users\minh1\local\rfp-liveweb
   python scripts/pull_traces.py get-trace <trace_id> --logs 2>&1 | grep "ARCHIVE MISS" | grep -oE 'https://[^ ]+' | sort -u
   ```
3. **Filter noise** — Focus on main domain URLs, skip CDNs/tracking pixels
4. **Run browsertrix-crawler:**
   ```bash
   docker run --rm -v $(pwd)/crawls:/crawls/ webrecorder/browsertrix-crawler crawl \
     --url "<main_entry_url>" \
     --generateWACZ --collection <collection-name> \
     --scopeType page-spa --timeout 180 \
     --behaviors autoscroll,autoplay --behaviorTimeout 90 \
     --waitUntil load,networkidle2
   ```
5. **Copy .wacz to archives:**
   ```bash
   cp crawls/collections/<collection-name>/<collection-name>.wacz environment/archives/
   ```
6. **Collections auto-register** on build (no manual edit needed)

### Prerequisites

- `HUD_API_KEY` in environment (check `.env`)
- Docker running
- `hud` CLI installed

### Task Source

Find Minh's tasks via one of:
1. **HUD Platform API** — Use `hud:list_jobs` or `hud:get_evalset_tasks` to find tasks where creator matches
2. **Spreadsheet** — https://docs.google.com/spreadsheets/d/14upgVW7IKaYE_xF-_Zo6rDHDxdDxiaaZsu-YEe_uSf0/edit
3. **Local tasks.json** — Check `rfp-liveweb/tasks.json` for task definitions

### Collection Naming Convention

Use descriptive names matching the task domain:
- `minh-contractor-az-001`
- `minh-j1-visa-001`
- `minh-singapore-gov-001`

---

## Verification

- [ ] At least 5 `.wacz` files in `environment/archives/` for Minh's tasks
- [ ] Each .wacz verified with `ls -la environment/archives/*.wacz` showing reasonable file sizes (>100KB typically)
- [ ] `hud build` succeeds (collections auto-discovered)
- [ ] Re-running one task shows "ARCHIVE LOADED" instead of "ARCHIVE MISS" in logs
- [ ] Document which tasks were archived in Progress section

---

## Context Files

| File | Purpose |
|------|---------|
| `ARCHIVING.md` | Full archiving workflow guide |
| `EASY_ARCHIVE.md` | Manual browser extension method (fallback) |
| `scripts/pull_traces.py` | Script to extract trace data via HUD API |
| `environment/archives/` | Where .wacz files go |
| `environment/archive_first_addon.py` | Proxy that serves archives (auto-discovers collections) |

---

## Notes

- **Start simple:** Get one task archived end-to-end before batching
- **Check Docker:** Windows Docker Desktop must be running
- **Fallback:** If automated crawl fails, use EASY_ARCHIVE.md browser extension method
- **SPA sites need extra care:** Use `--scopeType page-spa` to capture API calls
- **After success:** This becomes a repeatable skill for future archiving

---

## Progress

### 2026-01-23 Session 1: Discovery & Workflow Mapping

**Step 1: Access Job IDs from CSV**

Source CSV: `C:\Users\minh1\local\ehoy\Obsidian Vault\Projects\work\job\hud\liveweb\LiveWeb Pilot - Overview.csv`

PowerShell to extract unique job IDs:
```powershell
$csv = Import-Csv -Path '<csv_path>'
$minh_tasks = $csv | Where-Object { $_.Creator -eq 'Minh' -or $_.Creator -eq 'minh' }
$job_ids = $minh_tasks | ForEach-Object {
    if ($_.'Results Link' -match 'jobs/([a-f0-9-]+)') { $matches[1] }
} | Sort-Object -Unique
```

**9 unique job IDs found:**
1. `de5be809-e3b0-4790-bfd3-583bcad48922` — tenstorrent-risc-v
2. `03061a54-b7af-4c90-86dd-cc49bc7c9a42` — pltr-options-2026
3. `edf028f9-5239-46b1-bfd4-fcac2d3c0cdd` — singapore gov tasks (8 tasks)
4. `cbe0450f-f913-4818-bda7-490b2fbd171c` — medicare tasks
5. `b913174d-7efd-476a-a3ae-642cfb9017b7` — buried-lede various
6. `a183a475-67ad-45ff-920e-15bfa6bffc5b` — az/nv contractor tasks
7. `cfb299df-f324-4da5-9317-46a0e82ec116` — nv contractor tasks
8. `7a419eb6-d6d3-466d-8fb0-92af9261b75f` — nv contractor tasks batch 2
9. `f9608466-e41b-4c7f-ad1a-fb35d39a96a9` — J-1 visa tasks (13 tasks)

**Step 2: Access URLs given Job ID**

Use HUD MCP tools:
```
hud:get_job_traces(job_id) → list of trace_ids with task info
hud:get_trace(trace_id, include_trajectory=true) → extract URLs from navigation
```

**DISCOVERY:** Traces ran with `pywb proxy disabled` = no ARCHIVE MISS markers.
Extract URLs from trajectory instead (navigate actions contain URLs visited).

**Step 3: Archive URLs**

```bash
cd C:\Users\minh1\local\rfp-liveweb
docker run --rm -v ${PWD}/crawls:/crawls/ webrecorder/browsertrix-crawler crawl \
  --url "<entry_url>" \
  --generateWACZ --collection minh-<domain>-001 \
  --scopeType page-spa --timeout 180 \
  --behaviors autoscroll,autoplay --behaviorTimeout 90 \
  --waitUntil load,networkidle2

cp crawls/collections/minh-<domain>-001/*.wacz environment/archives/
```

**Step 4: Verify**

1. `hud build` — auto-discovers new collection
2. Re-run task with `--gateway` flag
3. Check logs for `ARCHIVE LOADED`

---

### Attempting: Palantir Options Task (simplest test case)

**Job ID:** `03061a54-b7af-4c90-86dd-cc49bc7c9a42`
**Task prompt:** "Find the quote for PLTR $100 call option expiring December 18, 2026 (symbol PLTR261218C00100000). What are the last sale price, bid, ask, and open interest?"
**10 traces, all reward=0.75**

**Trace analyzed:** `4ef679ea-b87e-45a4-be1b-b83eaf0c51c2`

**URLs to archive (from logs):**
- `https://duckduckgo.com/` — entry point (agent searches from here)

**Why this is simplest:** Single URL, small page, quick test of full pipeline.

**Archive command:**
```bash
cd C:\Users\minh1\local\rfp-liveweb
docker run --rm -v ${PWD}/crawls:/crawls/ webrecorder/browsertrix-crawler crawl \
  --url "https://duckduckgo.com/" \
  --generateWACZ --collection minh-pltr-001 \
  --scopeType page --timeout 60 \
  --behaviors autoscroll --behaviorTimeout 30 \
  --waitUntil load
```

**Then:**
```bash
cp crawls/collections/minh-pltr-001/*.wacz environment/archives/
hud build
hud push
```

**Status:** Ready to execute


