> [!note] Migrated from carnie-the-carnifex workspace (2026-02-21). Original: workspace/scratchpad/tasks/

# Task #00000413: Comprehensive Mac Setup — Hack Session with Zac Saber

## Context

Minh is doing an informal hack session with Zac Saber (2026-02-20) setting up a bunch of tools on his MacBook. This task tracks installation, configuration, and documentation of all tools.

**Environment:** macOS 26.2, Apple Silicon, Homebrew available
**Default working location:** GitHub (this repo) — avoid local Mac files to prevent sync issues
**Node access:** `minh-macbook` via OpenClaw node (Tailscale)

## Tools to Set Up

### Phase 1: Low-Risk (won't break anything)
| # | Tool | Status | Notes |
|---|------|--------|-------|
| 1 | SketchyBar | ✅ INSTALLED | v2.23.0, service running, default config at `~/.config/sketchybar/` |
| 2 | Mimestream | ⬜ TODO | Native macOS email client — install via `brew install --cask mimestream` |
| 3 | Raycast | ⬜ TODO | Search/launcher replacement for Spotlight — `brew install --cask raycast` |
| 4 | Beeper | ⬜ TODO | Unified messaging — `brew install --cask beeper` |
| 5 | WisprFlow | ⬜ TODO | Voice input — check availability on Homebrew or download |

### Phase 2: Tiling WM (needs careful setup)
| # | Tool | Status | Notes |
|---|------|--------|-------|
| 6 | yabai | ⬜ TODO | Tiling WM — https://github.com/asmvik/yabai — needs SIP config for inject system partition |
| 7 | skhd | ⬜ TODO | Hotkey daemon, pairs with yabai — `brew install koekeishiya/formulae/skhd` |

### Phase 3: Infrastructure
| # | Tool | Status | Notes |
|---|------|--------|-------|
| 8 | Obsidian LiveSync | ⬜ TODO | CouchDB-based sync for Obsidian — requires CouchDB setup |
| 9 | Raspberry Pi / AutoPi | ⬜ TODO | Sync Pi, give it browser access |

### Phase 4: Ideas / Recs / Deferred
| # | Tool | Status | Notes |
|---|------|--------|-------|
| 10 | Mental energy graph | ⬜ TODO | Track energy throughout the day — research options |
| 11 | Robinhood Gold Card | ⬜ REC | Just a recommendation from Zac |
| 12 | TTS | ⬜ TODO | Use TTS more — already have ElevenLabs via `sag` |
| 13 | Copy'em | ⏰ DEFERRED (Feb 28) | Clipboard manager — Mac App Store ($14.99). Config later, copy Zac's setup |
| 14 | JankyBorders | ✅ INSTALLED | v1.8.4, Catppuccin lavender active border |

### Phase 5: To Consider
| # | Tool | Status | Notes |
|---|------|--------|-------|
| 15 | Omi | ⬜ CONSIDER | AI wearable/companion — evaluate |
| 16 | Noisebridge | ⬜ CONSIDER | SF hackerspace — check out in person |

### Reference
- **Zac's dotfiles:** https://github.com/zazer0/dotfiles/tree/cazerMac — DO NOT CLONE, read selectively for config reference only

## Verification

- [ ] All Phase 1 tools installed and launchable
- [ ] yabai + skhd installed with working config
- [ ] SketchyBar config customized beyond defaults
- [ ] Setup document written at `deep-research/mac-setup/2026-02-20-hack-session.md`

## Progress

### 2026-02-20 13:17
**Action:** Installed SketchyBar v2.23.0 via Homebrew
**Changes:** `brew install FelixKratz/formulae/sketchybar`, copied default config to `~/.config/sketchybar/`, started service
**Status:** Running as background service

### 2026-02-20 13:27
**Action:** Created task file, updated todo.csv with full tool list including Mimestream
**Changes:** `scratchpad/tasks/00000404_mac-setup-hack-session.md` created, `tasks/todo.csv` updated
