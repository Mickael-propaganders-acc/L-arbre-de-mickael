# ARCHIVED 2026-03-14: Merged into daily-usage-export.sh which combines knowledgeC app usage + Chrome history into one launchd job.
#!/bin/bash
# Chrome History Daily Export
# Copies Chrome's History SQLite DB and exports recent browsing data to CSV
# Destination: ~/local/ehoy-data/raw/google-chrome/

set -euo pipefail

DATE=$(date +%Y-%m-%d)
OUTDIR="$HOME/local/ehoy-data/raw/google-chrome"
HISTORY_DB="$HOME/Library/Application Support/Google/Chrome/Default/History"
TMP_DB="/tmp/chrome-history-$DATE.sqlite"

mkdir -p "$OUTDIR/daily"

# Copy DB (Chrome locks it) 
cp "$HISTORY_DB" "$TMP_DB"

# Export today's visits with URLs and titles
sqlite3 "$TMP_DB" <<SQL > "$OUTDIR/daily/$DATE-visits.csv"
.headers on
.mode csv
SELECT 
  datetime(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') as visit_time,
  u.title,
  u.url,
  v.visit_duration/1000000 as duration_seconds,
  CASE v.transition & 0xFF
    WHEN 0 THEN 'link'
    WHEN 1 THEN 'typed'
    WHEN 2 THEN 'auto_bookmark'
    WHEN 3 THEN 'auto_subframe'
    WHEN 4 THEN 'manual_subframe'
    WHEN 5 THEN 'generated'
    WHEN 6 THEN 'auto_toplevel'
    WHEN 7 THEN 'form_submit'
    WHEN 8 THEN 'reload'
    WHEN 9 THEN 'keyword'
    WHEN 10 THEN 'keyword_generated'
    ELSE 'other'
  END as transition_type
FROM visits v
JOIN urls u ON v.url = u.id
WHERE date(v.visit_time/1000000-11644473600, 'unixepoch', 'localtime') = '$DATE'
ORDER BY v.visit_time DESC;
SQL

# Also export a full history snapshot weekly (Sundays only)
if [ $(date +%u) -eq 7 ]; then
  sqlite3 "$TMP_DB" <<SQL > "$OUTDIR/google-chrome-$DATE-snapshot.csv"
.headers on
.mode csv
SELECT 
  u.title,
  u.url,
  u.visit_count,
  datetime(u.last_visit_time/1000000-11644473600, 'unixepoch', 'localtime') as last_visit
FROM urls u
ORDER BY u.last_visit_time DESC;
SQL
fi

rm -f "$TMP_DB"

COUNT=$(wc -l < "$OUTDIR/daily/$DATE-visits.csv")
echo "Exported $((COUNT-1)) visits to $OUTDIR/daily/$DATE-visits.csv"
