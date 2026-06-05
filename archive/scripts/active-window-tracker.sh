# ARCHIVED 2026-03-14: Superseded by daily-usage-export.sh which reads knowledgeC.db /app/usage — OS-level focus events (every cmd-tab) vs this scripts 30s polling loop. More accurate, no daemon needed.
#!/bin/bash
# Lightweight active window tracker using AppleScript
# Logs active app + window title every 30 seconds
# Output: ~/local/ehoy-data/raw/active-windows/YYYY-MM-DD.csv

set -euo pipefail

OUTDIR="$HOME/local/ehoy-data/raw/active-windows"
mkdir -p "$OUTDIR"

while true; do
  DATE=$(date +%Y-%m-%d)
  TIME=$(date +"%Y-%m-%d %H:%M:%S")
  FILE="$OUTDIR/$DATE.csv"
  
  # Create header if new file
  if [ ! -f "$FILE" ]; then
    echo 'timestamp,app_name,window_title' > "$FILE"
  fi
  
  # Get active app and window title via AppleScript
  INFO=$(osascript -e '
    tell application "System Events"
      set frontApp to name of first application process whose frontmost is true
      set frontWindow to ""
      try
        tell (first application process whose frontmost is true)
          set frontWindow to name of front window
        end tell
      end try
      return frontApp & "|" & frontWindow
    end tell
  ' 2>/dev/null || echo "unknown|unknown")
  
  APP=$(echo "$INFO" | cut -d'|' -f1)
  WINDOW=$(echo "$INFO" | cut -d'|' -f2- | sed 's/"/""/g')
  
  echo "\"$TIME\",\"$APP\",\"$WINDOW\"" >> "$FILE"
  
  sleep 30
done
