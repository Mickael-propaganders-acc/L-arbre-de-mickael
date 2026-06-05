#!/usr/bin/env bash
# Apply all approved edits to Sumanth's offer letter doc.
# Run via: op run --env-file=$HOME/.openclaw/.env.op -- bash apply-edits.sh
set -euo pipefail
DOC=1UFvIREThGiSLmLTFkmyVLB2CqnjfSmzaPPNvSziDWr8
ACC=minh@hud.so
HERE=$(cd "$(dirname "$0")" && pwd)

run() {
  local label="$1"; shift
  echo "── $label ──"
  if "$@"; then
    echo "  ok"
  else
    echo "  FAIL ($?)"
    return 1
  fi
}

GOG=(gog docs find-replace "$DOC" --account "$ACC")

# OP1 — Registered office address
F1="Registered office: [SG REGISTERED OFFICE ADDRESS — CONFIRM WITH GAIL]"
R1="Registered office: 1 Lorong 5 Toa Payoh, #02-07, Gem Residences, Singapore 319458"
run "OP1 registered office" "${GOG[@]}" "$F1" "$R1"

# OP2 — Sumanth's address placeholder cleanup
F2="[SINGAPORE RESIDENTIAL ADDRESS — TO OBTAIN FROM CANDIDATE]"
R2="[CANDIDATE RESIDENTIAL ADDRESS — TO BE PROVIDED BY SUMANTH]"
run "OP2 sumanth address" "${GOG[@]}" "$F2" "$R2"

# OP3 — Delete §4 placeholder preamble (one big paragraph)
F3=$(cat "$HERE/op3-find.txt")
run "OP3 delete §4 preamble" "${GOG[@]}" "$F3" ""

# OP4 — Annual leave
F4="Annual leave: [TO CONFIRM — PROVISIONALLY 13] working days per calendar year (pro-rated in the year of joining and the year of departure)."
R4="Annual leave: 13 working days per calendar year (pro-rated in the year of joining and the year of departure)."
run "OP4 annual leave" "${GOG[@]}" "$F4" "$R4"

# OP5 — Medical (sick) leave: graduated statutory text
F5=$(cat "$HERE/op5-find.txt")
R5=$(cat "$HERE/op5-replace.txt")
run "OP5 medical leave (graduated)" "${GOG[@]}" "$F5" "$R5"

# OP6 — Public holidays
F6="Public holidays: Singapore gazetted public holidays."
R6="Public holidays: All Singapore gazetted public holidays."
run "OP6 public holidays" "${GOG[@]}" "$F6" "$R6"

# OP7 — Company-wide break (resolves Christmas additivity) + APPENDS bereavement/maternity/other-statutory lines
F7=$(cat "$HERE/op7-find.txt")
R7=$(cat "$HERE/op7-replace.txt")
run "OP7 christmas break + new leave lines" "${GOG[@]}" "$F7" "$R7"

# OP8 — Delete unpaid leave line
F8="Unpaid leave: [TO CONFIRM — DOES HUD ALLOW DISCRETIONARY UNPAID LEAVE? IF SO, ON WHAT TERMS?]"
run "OP8 delete unpaid leave" "${GOG[@]}" "$F8" ""

# OP9 — Probation phrase cleanup (no probation for senior hire)
F9="Following the satisfactory completion of any probationary period, either party may terminate"
R9="Either party may terminate"
run "OP9 remove probation reference" "${GOG[@]}" "$F9" "$R9"

# OP10 — Acceptance deadline mutual-agreement (per Jiarui)
F10="please countersign below and return a copy to us by [ACCEPTANCE DEADLINE]."
R10="please countersign below and return a copy to us by [ACCEPTANCE DEADLINE], or otherwise by mutual agreement."
run "OP10 acceptance mutual-agreement" "${GOG[@]}" "$F10" "$R10"

echo
echo "All single-line ops complete. DRAFT NOTES section removal handled separately."
