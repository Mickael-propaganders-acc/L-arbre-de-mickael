#!/usr/bin/env swift
import Foundation
import SQLite3

// KnowledgeC Export Helper
// Grants: System Settings → Privacy & Security → Full Disk Access → this binary
// Usage: knowledgec-export <date> <output-dir-app> <output-dir-screen>

guard CommandLine.arguments.count == 4 else {
    fputs("Usage: knowledgec-export YYYY-MM-DD /path/to/app-usage/daily /path/to/screen-state/daily\n", stderr)
    exit(1)
}

let date = CommandLine.arguments[1]
let appDir = CommandLine.arguments[2]
let screenDir = CommandLine.arguments[3]

let home = FileManager.default.homeDirectoryForCurrentUser.path
let dbPath = "\(home)/Library/Application Support/Knowledge/knowledgeC.db"
let macEpoch: Int64 = 978307200

var db: OpaquePointer?
guard sqlite3_open_v2(dbPath, &db, SQLITE_OPEN_READONLY, nil) == SQLITE_OK else {
    fputs("ERROR: Cannot open knowledgeC.db: \(String(cString: sqlite3_errmsg(db)))\n", stderr)
    exit(2)
}

func exportQuery(_ sql: String, to path: String, header: String) {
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

// 1. App usage
let appSQL = """
SELECT 
  datetime(ZOBJECT.ZCREATIONDATE + \(macEpoch), 'unixepoch', 'localtime') as focus_start,
  ZOBJECT.ZVALUESTRING as app_bundle_id,
  CASE ZOBJECT.ZSTREAMNAME
    WHEN '/app/usage' THEN 'focus'
    WHEN '/app/intents' THEN 'intent'
    ELSE ZOBJECT.ZSTREAMNAME
  END as event_type
FROM ZOBJECT
WHERE ZOBJECT.ZSTREAMNAME IN ('/app/usage', '/app/intents')
  AND date(ZOBJECT.ZCREATIONDATE + \(macEpoch), 'unixepoch', 'localtime') = '\(date)'
ORDER BY ZOBJECT.ZCREATIONDATE;
"""
exportQuery(appSQL, to: "\(appDir)/\(date)-apps.csv", header: "focus_start,app_bundle_id,event_type")

// 2. Screen state
let screenSQL = """
SELECT 
  datetime(ZOBJECT.ZCREATIONDATE + \(macEpoch), 'unixepoch', 'localtime') as time,
  ZOBJECT.ZSTREAMNAME as stream,
  ZOBJECT.ZVALUEINTEGER as value
FROM ZOBJECT
WHERE ZOBJECT.ZSTREAMNAME IN ('/display/isBacklit', '/notification/usage')
  AND date(ZOBJECT.ZCREATIONDATE + \(macEpoch), 'unixepoch', 'localtime') = '\(date)'
ORDER BY ZOBJECT.ZCREATIONDATE;
"""
exportQuery(screenSQL, to: "\(screenDir)/\(date)-screen.csv", header: "time,stream,value")

sqlite3_close(db)
