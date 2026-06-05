#!/usr/bin/env bash
# Scrape Luma event guest lists via the authenticated
# api.luma.com/event/get-guest-list endpoint. See scripts/luma/README.md
# for gotchas (lu.ma vs luma.com cookie domain, etc.).
#
# Usage:
#   scrape-guests.sh [--node NODE] [--out DIR] <evt-id> [evt-id ...]
#
# - With no --out and one event: writes raw JSON for that event to stdout.
# - With --out DIR: writes <DIR>/<evt-id>.json for each event.
# - --node NODE: drive the openclaw browser running on a remote OpenClaw
#   node over Tailscale instead of the local one.
#
# Requirements: the openclaw browser must already be running on the chosen
# node (`openclaw browser start [--node NODE]`) and logged into Luma in
# that profile (open https://luma.com/signin once).

set -euo pipefail

node=""
out=""
events=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --node) node="$2"; shift 2 ;;
    --out)  out="$2";  shift 2 ;;
    -h|--help)
      sed -n '2,18p' "$0" >&2
      exit 0 ;;
    --) shift; while [[ $# -gt 0 ]]; do events+=("$1"); shift; done ;;
    -*) echo "Unknown flag: $1" >&2; exit 2 ;;
    *)  events+=("$1"); shift ;;
  esac
done

if [[ ${#events[@]} -eq 0 ]]; then
  echo "Usage: $0 [--node NODE] [--out DIR] <evt-id> [evt-id ...]" >&2
  exit 2
fi

# Resolve CDP HTTP endpoint. The openclaw browser plugin pins CDP to 18800.
cdp_host="127.0.0.1"
if [[ -n "$node" ]]; then
  cdp_host="$node"  # tailscale magicdns hostname
fi
cdp_base="http://${cdp_host}:18800"

# Find an existing luma.com tab; if none, ask the browser to open one.
target=$(curl -sS "${cdp_base}/json" \
  | python3 -c '
import json,sys
tabs=json.load(sys.stdin)
for t in tabs:
  if t.get("type")=="page" and "luma.com" in (t.get("url") or ""):
    print(t.get("webSocketDebuggerUrl",""), t.get("id",""))
    sys.exit(0)
' || true)

if [[ -z "$target" ]]; then
  # Open a new tab pointed at luma.com (cookies will be sent because same origin).
  # Use the openclaw CLI when available so the tab is tracked.
  if command -v openclaw >/dev/null; then
    if [[ -n "$node" ]]; then
      openclaw browser open --node "$node" https://luma.com/home >/dev/null
    else
      openclaw browser open https://luma.com/home >/dev/null
    fi
    sleep 1
  fi
  target=$(curl -sS "${cdp_base}/json" \
    | python3 -c '
import json,sys
tabs=json.load(sys.stdin)
for t in tabs:
  if t.get("type")=="page" and "luma.com" in (t.get("url") or ""):
    print(t.get("webSocketDebuggerUrl",""), t.get("id",""))
    sys.exit(0)
')
fi

if [[ -z "$target" ]]; then
  echo "Could not find or open a luma.com tab on ${cdp_base}." >&2
  echo "Start the browser and sign in: openclaw browser start ${node:+--node $node}" >&2
  exit 1
fi

read -r ws_url _tab_id <<< "$target"

if [[ -n "$out" ]]; then
  mkdir -p "$out"
fi

# Pull each event by driving Fetch from inside the tab over CDP.
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
node_script="${script_dir}/_cdp-fetch.js"

# Ensure the small Node helper exists alongside this script.
if [[ ! -f "$node_script" ]]; then
  echo "Missing helper: $node_script" >&2
  exit 1
fi

# Lazy-install ws in a side dir if not already present.
helper_dir="${HOME}/.openclaw/cache/luma-scrape"
mkdir -p "$helper_dir"
if [[ ! -d "$helper_dir/node_modules/ws" ]]; then
  (cd "$helper_dir" && npm install ws --silent --no-fund --no-audit) >/dev/null
fi

for evt in "${events[@]}"; do
  json=$(NODE_PATH="$helper_dir/node_modules" node "$node_script" "$ws_url" "$evt")
  if [[ -n "$out" ]]; then
    printf '%s' "$json" > "${out%/}/${evt}.json"
    count=$(printf '%s' "$json" | python3 -c 'import json,sys; print(len(json.load(sys.stdin).get("entries",[])))')
    echo "${evt}: ${count} guests -> ${out%/}/${evt}.json" >&2
  else
    printf '%s\n' "$json"
  fi
done
