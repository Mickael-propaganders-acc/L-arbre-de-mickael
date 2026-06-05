# Voice Memos (macOS) — Database Reference

*Last verified: 2026-04-28*

How to read and rename Voice Memos recordings on macOS via the underlying SQLite database. iOS recordings sync to the Mac via iCloud → all manipulation can be done on the Mac and propagates back. Verified on Behemoth (MacBook Pro).

> **[CUSTOM]** This file documents direct SQLite manipulation of an Apple-internal Core Data + CloudKit store. Apple does not officially support this. Use the documented procedures only when the Voice Memos UI doesn't expose what you need (bulk renames, metadata audits, etc.). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

---

## Where the data lives

```
~/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/
├── CloudRecordings.db              ← SQLite DB (Core Data + NSPersistentCloudKitContainer)
├── CloudRecordings.db-shm          ← shared-memory file
├── CloudRecordings.db-wal          ← write-ahead log (often large; readers may pin snapshots here)
├── YYYYMMDD HHMMSS-XXXXXXXX.qta    ← audio files, named by local-at-recording timestamp
└── YYYYMMDD HHMMSS-XXXXXXXX.waveform — waveform sidecar
```

**Filename timestamp.** The `YYYYMMDD HHMMSS` prefix in `.qta` filenames is the *local time at the device that made the recording*. This is the most stable timestamp source — independent of which device you query from. Prefer parsing this over the DB's `ZDATE` (which is UTC and gets converted to whatever timezone the querying device is currently set to).

**Sandboxed app container** (`~/Library/Containers/com.apple.VoiceMemos/`) is mostly empty for VoiceMemos.app — the recordings are in the *Group* Container above. The sandbox container only holds saved-state plist data.

---

## Database schema (key tables/columns)

### `ZCLOUDRECORDING` — one row per recording

| Column | Type | Purpose |
|---|---|---|
| `Z_PK` | INTEGER | Primary key |
| `ZDATE` | TIMESTAMP | Core Data timestamp (seconds since 2001-01-01 00:00:00 UTC). Convert: `datetime(ZDATE + 978307200, 'unixepoch')` |
| `ZDURATION` | FLOAT | Seconds |
| `ZPATH` | VARCHAR | Audio filename (e.g. `20260428 112302-8A0ECD77.qta`) |
| `ZUNIQUEID` | VARCHAR | UUID |
| `ZFOLDER` | INTEGER | FK to `ZFOLDER` (NULL = "All Recordings" root) |
| `ZCUSTOMLABEL` | VARCHAR | Default = UTC ISO timestamp (`2026-04-28T14:23:02Z`). Updated when user renames. |
| **`ZCUSTOMLABELFORSORTING`** | VARCHAR | **The actually-displayed name in the UI list**, despite the name suggesting sorting only. |
| `ZENCRYPTEDTITLE` | VARCHAR | Misleading name — values are plaintext. Mirror of the title; also user-editable. Not always primary display field. |

**The `ZCUSTOMLABELFORSORTING` gotcha.** The Voice Memos UI list reads this column for the displayed title — *not* `ZCUSTOMLABEL` or `ZENCRYPTEDTITLE`. If you only update the latter two, the DB looks "renamed" via SELECT but the UI shows old names. **Always update all three columns to the same value to ensure UI consistency across iOS versions.**

### CloudKit-related tables (prefix `ANSCK`)

`ANSCKRECORDMETADATA`, `ANSCKMIRROREDRELATIONSHIP`, `ANSCKEVENT`, etc. are managed by `NSPersistentCloudKitContainer`. They track sync state (record name, zone, pending-export flag, etc.) but **don't store the title text directly** — title lives in `ZCLOUDRECORDING`.

### Other tables (typically empty)

`ZRECORDING`, `ZFOLDER`, `ZDATABASEPROPERTY`, `ZMIGRATION` — empty in normal use.

---

## Renaming recordings programmatically

Full procedure for bulk rename. **Read every step before running** — there are several pitfalls.

### Step 1: Close all readers

The Mac runs a backend daemon `voicememod` that holds long-running SQLite snapshots in WAL mode. If you write while it has a snapshot pinned, your writes go to the WAL but the daemon serves stale data to the UI. Both `VoiceMemos.app` and `voicememod` must be stopped before writes (or at least before the WAL checkpoint).

```sh
osascript -e 'tell application "VoiceMemos" to quit'
sleep 2
pkill -TERM -f "voicememod"   # auto-respawned by launchd, fine
sleep 2
pgrep -lf "[Vv]oice ?[Mm]emos"   # should show nothing or only widget extensions
```

Note: `VoiceMemosSettingsWidgetExtension` and `RecordWidgetExtension` (notification-center widgets) are separate processes and don't need to be killed — they don't hold DB snapshots that block UI refresh.

### Step 2: Backup

```sh
DB="$HOME/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/CloudRecordings.db"
cp "$DB" "$DB.bak-$(date +%Y%m%d-%H%M%S)"
```

### Step 3: Apply UPDATE (all three columns)

```sql
BEGIN TRANSACTION;
UPDATE ZCLOUDRECORDING
SET ZCUSTOMLABEL           = '2026-04-27 17:55 Integrated Convention Center 2',
    ZCUSTOMLABELFORSORTING = '2026-04-27 17:55 Integrated Convention Center 2',
    ZENCRYPTEDTITLE        = '2026-04-27 17:55 Integrated Convention Center 2'
WHERE Z_PK = 14;
-- ... more UPDATEs
COMMIT;
```

### Step 4: Checkpoint WAL

After UPDATE, your changes are in the WAL file (`*.db-wal`). With no active readers, force them into the main DB:

```sh
sqlite3 "$DB" "PRAGMA wal_checkpoint(TRUNCATE);"
# Should return "0|0|0" (0 frames blocked, 0 frames checkpointed because all merged immediately)
# Verify: db-wal should be 0 bytes after this
```

### Step 5: Relaunch

```sh
open -a "VoiceMemos"   # NOTE: app name has no space ("VoiceMemos", not "Voice Memos")
```

The daemon `voicememod` will respawn automatically when the app needs it. Both will read the freshly-checkpointed DB and the UI will show the new names.

### Verify

```sh
sqlite3 "$DB" 'SELECT Z_PK, ZCUSTOMLABELFORSORTING FROM ZCLOUDRECORDING ORDER BY ZDATE DESC;'
```

---

## Gotchas

### 1. App name "VoiceMemos" not "Voice Memos"

```sh
open -a "Voice Memos"     # ❌ "Unable to find application named 'Voice Memos'"
open -a "VoiceMemos"      # ✅ works
osascript -e 'tell application "VoiceMemos" to quit'   # ✅ also works
```

The display name in Finder/Dock has a space, but the `.app` bundle name doesn't.

### 2. Apostrophe escaping when SSH'ing UPDATEs

If you wrap a remote shell command in single quotes and try to escape SQLite apostrophes inside, the outer single-quoted shell string collapses `''` to nothing (it's bash's quote-cancel construct, not a literal `'`). Symptom: `Rua Garcia d'Ávila` becomes `Rua Garcia dÁvila` (apostrophe vanishes silently).

Two workarounds:
- Use a bash heredoc with single-quoted delimiter (`<<'OUTER'`) to suppress all variable expansion AND quote-cancellation, then within that, use SQLite's `''` escaping inside SQL strings.
- Or use bash's `'\''` pattern: `Rua Garcia d'\''Ávila` (close-quote, literal-quote, open-quote).

Recommended pattern:
```sh
ssh host bash <<'OUTER'
sqlite3 "$DB" <<'SQL'
UPDATE ZCLOUDRECORDING SET ZCUSTOMLABELFORSORTING = '2026-04-26 19:57 Rua Garcia d''Ávila' WHERE Z_PK = 8;
SQL
OUTER
```

### 3. WAL pinned by long-running daemon snapshots

Symptom: SELECT on the DB shows your updated values, but the UI shows old values, and `*.db-wal` is large (multi-MB). The `voicememod` daemon holds a transactional snapshot from before your write.

Fix: always kill `voicememod` (it'll auto-respawn) and run `PRAGMA wal_checkpoint(TRUNCATE)` after UPDATEs and before relaunching the app. See Step 4 above.

### 4. iCloud sync & Core Data tracking

Direct SQLite manipulation bypasses Core Data's CloudKit change-tracking layer (`ANSCKEVENT` / pending-export bookkeeping). Consequences:

- **Mac → iPhone sync may not propagate automatically.** The Mac DB has the new values, but CloudKit doesn't know to push them.
- **iPhone-side stale state may overwrite your Mac changes** if the phone subsequently syncs.

Mitigations:
- After bulk rename, **manually rename one item via the Mac UI** (any item — just rename + save). This forces Core Data to flush proper sync metadata for *that* record, which can opportunistically nudge other records.
- Or accept Mac-only rename and re-do on iPhone if needed.
- Worst case: restore from `.bak-*` backup and rename via UI.

### 5. `ZDATE` timezone vs filename timestamp

- `ZDATE` is stored UTC, converted to the *querying device's current timezone* via `datetime(ZDATE + 978307200, 'unixepoch', 'localtime')`.
- Filenames (`YYYYMMDD HHMMSS-XXXXXXXX.qta`) embed the local time at the *recording device* at recording time.
- If you've moved timezones since the recording, these will differ. Use the filename timestamp as the source of truth for "when was this recorded" purposes.

---

## Quick read-only queries

```sh
DB="$HOME/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/CloudRecordings.db"

# All recordings, newest first, in current local tz
sqlite3 "$DB" <<SQL
.headers on
.mode column
SELECT Z_PK,
       datetime(ZDATE + 978307200, 'unixepoch', 'localtime') AS recorded_at,
       printf('%d:%02d', CAST(ZDURATION/60 AS INTEGER), CAST(ZDURATION%60 AS INTEGER)) AS dur,
       ZCUSTOMLABELFORSORTING AS title
FROM ZCLOUDRECORDING ORDER BY ZDATE DESC;
SQL

# Recording time from filename (independent of tz drift)
sqlite3 "$DB" "SELECT substr(ZPATH,1,15), ZCUSTOMLABELFORSORTING FROM ZCLOUDRECORDING ORDER BY ZPATH DESC;"
```

---

## Related

- **Pocket AI** is the alternative voice-recording platform we use for meetings. See `pocket-ai-custom` skill + `architecture/pocket.md` for that stack. Voice Memos is the iOS-native fallback for ad-hoc recordings.
- For uploading Voice Memos to Pocket post-hoc: Pocket's `POST /public/recordings/upload-url` accepts a `recording_at` timestamp at upload time, so the chronology is preserved. Pocket has *no* PATCH/PUT endpoint for editing existing recording metadata — get it right at upload time.
