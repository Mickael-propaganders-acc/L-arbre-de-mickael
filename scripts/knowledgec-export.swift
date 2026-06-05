#!/usr/bin/env swift
import Foundation
import SQLite3

// KnowledgeC Export Helper
// Grants: System Settings → Privacy & Security → Full Disk Access → this binary
//
// Modes:
//   knowledgec-export <date> <app-dir> <screen-dir>   — extract CSVs for one day
//   knowledgec-export --snapshot <out-path>           — sqlite online-backup of full DB
//
// History:
//   2026-03-29 — initial Swift binary (replaced raw sqlite3 + FDA-on-bash hack)
//   2026-05-23 — schema fix: use ZSTARTDATE/ZENDDATE + duration_seconds columns.
//   2026-05-23 — added --snapshot mode for durable retention beyond Apple's
//                ~30 day rolling window. Snapshot uses sqlite_backup_init/step/
//                finish via FDA-granted binary so it works while assistantd
//                has the source DB open.

let macEpoch: Int64 = 978307200
let home = FileManager.default.homeDirectoryForCurrentUser.path
let dbPath = "\(home)/Library/Application Support/Knowledge/knowledgeC.db"

func openSource() -> OpaquePointer? {
    var db: OpaquePointer?
    guard sqlite3_open_v2(dbPath, &db, SQLITE_OPEN_READONLY, nil) == SQLITE_OK else {
        fputs("ERROR: Cannot open knowledgeC.db: \(String(cString: sqlite3_errmsg(db)))\n", stderr)
        exit(2)
    }
    return db
}

// ---- snapshot mode --------------------------------------------------------

func runSnapshot(outPath: String) {
    let src = openSource()
    defer { sqlite3_close(src) }

    // Remove stale dest if it exists; sqlite3_open_v2 with CREATE will make a fresh one.
    if FileManager.default.fileExists(atPath: outPath) {
        try? FileManager.default.removeItem(atPath: outPath)
    }
    var dst: OpaquePointer?
    let flags = SQLITE_OPEN_READWRITE | SQLITE_OPEN_CREATE
    guard sqlite3_open_v2(outPath, &dst, flags, nil) == SQLITE_OK else {
        fputs("ERROR: Cannot create snapshot at \(outPath): \(String(cString: sqlite3_errmsg(dst)))\n", stderr)
        exit(3)
    }
    defer { sqlite3_close(dst) }

    guard let backup = sqlite3_backup_init(dst, "main", src, "main") else {
        fputs("ERROR: backup_init failed: \(String(cString: sqlite3_errmsg(dst)))\n", stderr)
        exit(4)
    }
    let stepRc = sqlite3_backup_step(backup, -1)
    let pageCount = sqlite3_backup_pagecount(backup)
    _ = sqlite3_backup_finish(backup)
    guard stepRc == SQLITE_DONE else {
        fputs("ERROR: backup_step rc=\(stepRc): \(String(cString: sqlite3_errmsg(dst)))\n", stderr)
        exit(5)
    }
    print("  → snapshot ok (\(pageCount) pages) → \(outPath)")
}

// ---- extract mode (original behaviour, schema-fixed 2026-05-23) -----------

func exportQuery(_ db: OpaquePointer?, _ sql: String, to path: String, header: String) {
    var stmt: OpaquePointer?
    guard sqlite3_prepare_v2(db, sql, -1, &stmt, nil) == SQLITE_OK else {
        fputs("ERROR: \(String(cString: sqlite3_errmsg(db)))\n", stderr)
        return
    }
    var lines = [header]
    while sqlite3_step(stmt) == SQLITE_ROW {
        let cols = (0..<sqlite3_column_count(stmt)).map { i -> String in
            if let text = sqlite3_column_text(stmt, i) {
                let s = String(cString: text)
                return s.contains(",") || s.contains("\"") ? "\"\(s.replacingOccurrences(of: "\"", with: "\"\""))\"" : "\"\(s)\""
            }
            return ""
        }
        lines.append(cols.joined(separator: ","))
    }
    sqlite3_finalize(stmt)
    do {
        try lines.joined(separator: "\n").write(toFile: path, atomically: true, encoding: .utf8)
        print("  → \(lines.count - 1) rows → \(path)")
    } catch {
        fputs("ERROR writing \(path): \(error)\n", stderr)
    }
}

func runExtract(date: String, appDir: String, screenDir: String) {
    let db = openSource()
    defer { sqlite3_close(db) }

    let appSQL = """
    SELECT
      datetime(ZOBJECT.ZSTARTDATE + \(macEpoch), 'unixepoch', 'localtime') as focus_start,
      datetime(ZOBJECT.ZENDDATE + \(macEpoch), 'unixepoch', 'localtime') as focus_end,
      CAST(ROUND(ZOBJECT.ZENDDATE - ZOBJECT.ZSTARTDATE) AS INTEGER) as duration_seconds,
      ZOBJECT.ZVALUESTRING as app_bundle_id,
      CASE ZOBJECT.ZSTREAMNAME
        WHEN '/app/usage' THEN 'focus'
        WHEN '/app/intents' THEN 'intent'
        ELSE ZOBJECT.ZSTREAMNAME
      END as event_type
    FROM ZOBJECT
    WHERE ZOBJECT.ZSTREAMNAME IN ('/app/usage', '/app/intents')
      AND date(ZOBJECT.ZSTARTDATE + \(macEpoch), 'unixepoch', 'localtime') = '\(date)'
    ORDER BY ZOBJECT.ZSTARTDATE;
    """
    exportQuery(db, appSQL,
                to: "\(appDir)/\(date)-apps.csv",
                header: "focus_start,focus_end,duration_seconds,app_bundle_id,event_type")

    let screenSQL = """
    SELECT
      datetime(ZOBJECT.ZSTARTDATE + \(macEpoch), 'unixepoch', 'localtime') as start_time,
      datetime(ZOBJECT.ZENDDATE + \(macEpoch), 'unixepoch', 'localtime') as end_time,
      CAST(ROUND(ZOBJECT.ZENDDATE - ZOBJECT.ZSTARTDATE) AS INTEGER) as duration_seconds,
      ZOBJECT.ZSTREAMNAME as stream,
      ZOBJECT.ZVALUEINTEGER as value
    FROM ZOBJECT
    WHERE ZOBJECT.ZSTREAMNAME IN ('/display/isBacklit', '/notification/usage')
      AND date(ZOBJECT.ZSTARTDATE + \(macEpoch), 'unixepoch', 'localtime') = '\(date)'
    ORDER BY ZOBJECT.ZSTARTDATE;
    """
    exportQuery(db, screenSQL,
                to: "\(screenDir)/\(date)-screen.csv",
                header: "start_time,end_time,duration_seconds,stream,value")
}

// ---- dispatch -------------------------------------------------------------

let args = CommandLine.arguments
if args.count == 3 && args[1] == "--snapshot" {
    runSnapshot(outPath: args[2])
} else if args.count == 4 {
    runExtract(date: args[1], appDir: args[2], screenDir: args[3])
} else {
    fputs("""
    Usage:
      knowledgec-export YYYY-MM-DD <app-dir> <screen-dir>    — extract CSVs
      knowledgec-export --snapshot <out-path>                — full-DB online backup
    """, stderr)
    exit(1)
}
