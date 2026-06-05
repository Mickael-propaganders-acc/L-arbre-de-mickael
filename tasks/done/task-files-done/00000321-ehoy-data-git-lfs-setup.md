# Task #00000321: Set up ehoy-data repo with Git LFS

## Context

ehoy-data contains ~10GB of exports, media, and large files. Need to set up Git LFS tracking and push to GitHub repo `menhguin/ehoy-data` (already created, private).

## Prompt

Set up ehoy-data folder as a Git repository with Git LFS for large file tracking.

**Location:** `~/local/ehoy-data` (or find it — may be in a different location)

**Steps:**

### Phase 1: Discovery & Planning
1. Find the ehoy-data folder location
2. Inventory file types and sizes: `find . -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn`
3. Identify which extensions/folders need LFS tracking (anything >1MB typical, or media/export folders)
4. Report findings before proceeding

**Do not proceed to Phase 2 until you've reported the inventory and I confirm the LFS patterns.**

### Phase 2: Git + LFS Setup
1. Install Git LFS if not present: `git lfs install`
2. Initialize git: `git init`
3. Create `.gitattributes` with LFS tracking patterns (based on Phase 1 findings)
4. Create sensible `.gitignore` (temp files, caches, etc.)
5. Add remote: `git remote add origin https://github.com/menhguin/ehoy-data.git`

### Phase 3: Initial Commit & Push
1. Stage all files: `git add .`
2. Initial commit: `git commit -m "Initial commit with LFS tracking"`
3. Push: `git push -u origin main`
4. Verify LFS files uploaded: `git lfs ls-files`

**Note:** Initial push may take a while (10GB+). If it times out or fails, report the error.

## Verification

- [ ] `git remote -v` shows `origin` pointing to `https://github.com/menhguin/ehoy-data.git`
- [ ] `.gitattributes` exists with LFS tracking patterns
- [ ] `git lfs ls-files` shows tracked large files
- [ ] `git log --oneline -1` shows successful commit
- [ ] GitHub repo shows files (may need to check web UI)

## Progress

### 2026-02-08 05:19 (Session 364fe604)
**Problem:** Phase 1 incomplete — had file counts but no sizes per extension.
**Solution:** Wrote temp script to inventory sizes. Results below.
**Changes:** None (temp script created and removed)

**Full inventory:**

| Extension | Count | Size MB | Size GB |
|-----------|-------|---------|---------|
| .zip | 1 | 6,363 | 6.21 |
| .mp4 | 5,760 | 3,240 | 3.16 |
| .jpg | 15,674 | 2,168 | 2.12 |
| .png | 10,114 | 1,040 | 1.02 |
| .json | 3,809 | 499 | 0.49 |
| .js | 124 | 403 | 0.39 |
| .html | 2 | 302 | 0.30 |
| .csv | 44 | 16 | 0.02 |
| .pdf | 74 | 12 | 0.01 |
| .svg | 3,079 | 7 | 0.01 |
| .md | 35 | 0.2 | — |
| Other | ~18 | <1 | — |
| **Total** | **38,735** | — | **13.72** |

**Awaiting Minh's confirmation on LFS patterns before Phase 2.**

### 2026-02-08 05:25 (Session 364fe604)
**Problem:** Phase 2+3 — set up Git + LFS and make initial commit.
**Solution:**
- `git init` + `git lfs install` in ehoy-data
- Created `.gitattributes` — LFS for: .zip, .mp4, .jpg, .png, .gif, .pdf, .ico, .ttf, .eot, .woff, .json, .js, .html, .session
- Created `.gitignore` — OS files, temp, pycache, editor files
- Added remote: `origin` → `https://github.com/menhguin/ehoy-data.git`
- Renamed branch `master` → `main`
- Staged all 38,735 files and committed (d8fcf52)
- Push to GitHub in progress (13 GB LFS upload, running in background)
**Changes:** ehoy-data/.gitattributes, .gitignore, .git/ (new repo)

### 2026-02-08 06:40 (Session 364fe604)
**Problem:** Push to GitHub taking a long time (13 GB LFS). No progress output visible.
**Solution:** Two pushes running concurrently (CLI + VSCode publish). Both still active after ~60 min.
Minh going to sleep. Processes will continue in background.

**State when next session picks up:**
- Commit: d8fcf52 on `main` branch
- Two `git push` processes running (PIDs 9872/33184 from CLI, 31788/23956 from VSCode)
- Check if succeeded: `git -C ~/local/ehoy-data log --oneline -1 origin/main`
- If failed, re-push: `git -C ~/local/ehoy-data push -u origin main`
- Then run verification checks from task spec
### 2026-02-08 05:19 (Session 364fe604)
**Problem:** Phase 1 incomplete — had file counts but no sizes per extension.
**Solution:** Wrote temp script to inventory sizes. Results below.
**Changes:** None (temp script created and removed)

**Full inventory:**

| Extension | Count | Size MB | Size GB |
|-----------|-------|---------|---------|
| .zip | 1 | 6,363 | 6.21 |
| .mp4 | 5,760 | 3,240 | 3.16 |
| .jpg | 15,674 | 2,168 | 2.12 |
| .png | 10,114 | 1,040 | 1.02 |
| .json | 3,809 | 499 | 0.49 |
| .js | 124 | 403 | 0.39 |
| .html | 2 | 302 | 0.30 |
| .csv | 44 | 16 | 0.02 |
| .pdf | 74 | 12 | 0.01 |
| .svg | 3,079 | 7 | 0.01 |
| .md | 35 | 0.2 | — |
| Other | ~18 | <1 | — |
| **Total** | **38,735** | — | **13.72** |

**Awaiting Minh's confirmation on LFS patterns before Phase 2.**

### 2026-02-08 05:25 (Session 364fe604)
**Problem:** Phase 2+3 — set up Git + LFS and make initial commit.
**Solution:**
- `git init` + `git lfs install` in ehoy-data
- Created `.gitattributes` — LFS for: .zip, .mp4, .jpg, .png, .gif, .pdf, .ico, .ttf, .eot, .woff, .json, .js, .html, .session
- Created `.gitignore` — OS files, temp, pycache, editor files
- Added remote: `origin` → `https://github.com/menhguin/ehoy-data.git`
- Renamed branch `master` → `main`
- Staged all 38,735 files and committed (d8fcf52)
- Push to GitHub in progress (13 GB LFS upload, running in background)
**Changes:** ehoy-data/.gitattributes, .gitignore, .git/ (new repo)

### 2026-02-08 06:40 (Session 364fe604)
**Problem:** Push to GitHub taking a long time (13 GB LFS). No progress output visible.
**Solution:** Two pushes running concurrently (CLI + VSCode publish). Both still active after ~60 min.
Minh going to sleep. Processes will continue in background.

**State when next session picks up:**
- Commit: d8fcf52 on `main` branch
- Two `git push` processes running (PIDs 9872/33184 from CLI, 31788/23956 from VSCode)
- Check if succeeded: `git -C ~/local/ehoy-data log --oneline -1 origin/main`
- If failed, re-push: `git -C ~/local/ehoy-data push -u origin main`
- Then run verification checks from task spec

