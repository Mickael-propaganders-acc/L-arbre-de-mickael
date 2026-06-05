#!/usr/bin/env bash
# Upload ranked.csv as a real Google Sheet into the HUD recruiting Drive folder.
# Uses gog with recruiting@hud.so account.
#
# Folder: https://drive.google.com/drive/u/1/folders/1DfIQzK7YM78tuJv2jyz02p91I081aQyg
#
# Title: "2026-05-26 Luma events rerank (v3.2) — Co-work Fridays SQCo + TGB Founder Spotlight"
set -euo pipefail

CSV="$HOME/local/ehoy-data/processed/hud/hiring/2026-05-26-luma-events/ranked.csv"
FOLDER_ID="1DfIQzK7YM78tuJv2jyz02p91I081aQyg"
TITLE="2026-05-26 Luma events rerank (v3.2) — Co-work Fridays SQCo + TGB Founder Spotlight"

[ -f "$CSV" ] || { echo "Missing $CSV"; exit 1; }

# Need GOG_KEYRING_PASSWORD; gog stores recruiting@hud.so under client=hud.so
# Folder lives in a Shared Drive (`0AEv1nodPVe_EUk9PVA`) that minh@hud.so has access to;
# recruiting@hud.so doesn't — so we use Minh's primary account instead.
exec op run --env-file="$HOME/.openclaw/.env.op" -- \
  gog --account minh@hud.so --client hud.so --json drive upload "$CSV" \
    --name "$TITLE" \
    --parent "$FOLDER_ID" \
    --convert-to sheet
