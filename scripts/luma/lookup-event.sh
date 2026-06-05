#!/usr/bin/env bash
# Resolve a Luma event slug to its event_api_id (evt-XXXX) using the
# unauthenticated public endpoint. See scripts/luma/README.md.
#
# Usage: ./lookup-event.sh <slug-or-url>
#   e.g. ./lookup-event.sh qatufzkn
#        ./lookup-event.sh https://luma.com/qatufzkn

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <luma-slug-or-url>" >&2
  exit 2
fi

raw="$1"
# Strip protocol, host, querystring -> last path segment
slug="${raw##*/}"
slug="${slug%%\?*}"

if [[ -z "$slug" ]]; then
  echo "Could not parse slug from: $raw" >&2
  exit 2
fi

resp=$(curl -sS "https://api.lu.ma/url?url=${slug}")
api_id=$(printf '%s' "$resp" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("data",{}).get("api_id",""))')

if [[ -z "$api_id" ]]; then
  echo "No event found for slug '$slug'. Raw response:" >&2
  printf '%s\n' "$resp" >&2
  exit 1
fi

printf '%s\n' "$api_id"
