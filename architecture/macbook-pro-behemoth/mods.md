# Behemoth Mods & Tweaks

*Last verified: 2026-05-30* (autostart trim, Steam removal, Chrome perf settings)

All `defaults write` settings transfer via Migration Assistant. Reversible by setting the opposite value or `defaults delete`.

> **[CUSTOM]** This file documents all custom MacBook tweaks (yabai stack, SIP, defaults write, terminal). See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Input

**[CUSTOM]** All input settings below are `defaults write` overrides — not default macOS behavior. Transfer via Migration Assistant.

| Mod | Command | Notes |
|-----|---------|-------|
| Tap to click | `com.apple.AppleMultitouchTrackpad Clicking -bool true` | Tap instead of press |
| Three-finger drag | `com.apple.AppleMultitouchTrackpad TrackpadThreeFingerDrag -bool true` | Drag windows/text without clicking |
| Turbo key repeat | `NSGlobalDomain KeyRepeat -int 2` + `InitialKeyRepeat -int 15` | Hold delete/arrows = instant |
| Faster trackpad | `NSGlobalDomain com.apple.trackpad.scaling -float 2.5` | 2.5x default, less wrist travel |

## UI Speed

**[CUSTOM]** All UI speed settings below are `defaults write` overrides — animations killed, transparency reduced, motion minimized for snappy feel.

| Mod | Command | Notes |
|-----|---------|-------|
| Kill window animations | `NSAutomaticWindowAnimationsEnabled -bool false` | No open/close anims |
| No launch bounce | `com.apple.dock launchanim -bool false` | No bouncing dock icons |
| Instant resize | `NSWindowResizeTime -float 0.001` | Sheet/save dialogs snap |
| Instant Mission Control | `com.apple.dock expose-animation-duration -float 0.1` | 0.1s vs default ~0.7s |
| Reduce transparency | `com.apple.universalaccess reduceTransparency -bool true` | Opaque dock/menu/sidebars, less GPU |
| Reduce motion | `com.apple.universalaccess reduceMotion -bool true` | Spaces slide, don't swoosh |
| Fast spring loading | `NSGlobalDomain com.apple.springing.delay -float 0.3` | Drag file over folder → faster open |

## Dock

**[CUSTOM]** Dock behavior overridden via `defaults write` — autohide, instant reveal, no space rearrangement, no reopen-on-restart.

| Mod | Command | Notes |
|-----|---------|-------|
| Autohide | `com.apple.dock autohide -bool true` | +70px screen space |
| No autohide delay | `com.apple.dock autohide-delay -float 0` | Instant reveal on hover |
| Fast autohide anim | `com.apple.dock autohide-time-modifier -float 0.3` | Quick slide |
| No space auto-rearrange | `com.apple.dock mru-spaces -bool false` | Spaces stay in your order |
| No reopen on restart | `com.apple.loginwindow TALLogoutSavesState -bool false` | Chrome keeps its own tabs |

### Dock Layout (right-to-left by usage, right-handed optimization)

`Apps · App Store · Settings · Calendar · WhatsApp · Telegram · Beeper · Claude · Spotify · Terminal · Cursor · Chrome · Slack · Tailscale`

### Login Items

Raycast, Beeper Desktop. (Google Drive removed 2026-05-30 — on-demand only. Beeper Desktop kept so its loopback API stays available for headless read-only agent access; see `google-chrome.md` and `cleanup-2026-05-30.md` in this folder.)

## Finder

**[CUSTOM]** Finder display overrides via `defaults write` — path bar, status bar, POSIX title bar paths, show all extensions.

| Mod | Command | Notes |
|-----|---------|-------|
| Path bar | `com.apple.finder ShowPathbar -bool true` | Full path at bottom |
| Status bar | `com.apple.finder ShowStatusBar -bool true` | Item count + disk space |
| POSIX title bar | `com.apple.finder _FXShowPosixPathInTitle -bool true` | Full path in window title |
| Show all extensions | `AppleShowAllExtensions -bool true` | No hidden `.txt`, `.pdf` |

## Terminal

- **Font:** Hack Nerd Font Mono, 11pt (was SF Mono Terminal 13pt)
- **Profile:** Clear Dark (default profile)
- **Prompt:** Oh My Posh — `lambdageneration` theme
- **Blinking cursor:** on (manual toggle in Terminal Settings → Profiles → Cursor)
- **Night Shift:** Custom schedule, 10 PM – 8 AM (manual in System Settings → Displays)
- **Display:** "More Space" scaled resolution (manual in System Settings → Displays)

### .zshrc

```bash
export PATH="/opt/homebrew/bin:/opt/homebrew/opt/node@22/bin:$PATH"
eval "$(/opt/homebrew/bin/brew shellenv)"
autoload -Uz compinit && compinit
source "/Users/minh/.openclaw/completions/openclaw.zsh"
export IBKR_PORT=4001
eval "$(oh-my-posh init zsh --config /opt/homebrew/opt/oh-my-posh/themes/lambdageneration.omp.json)"
```

## Tiling & Bar (from Zac hack session, 2026-02-20)

**[CUSTOM]** Full custom tiling WM stack — yabai + skhd + JankyBorders + SketchyBar. Replaces macOS default window management entirely. All configs are custom dotfiles. Requires partial SIP disable + sudoers entry for yabai scripting addition.

All installed via Homebrew, running as services:

- **yabai** — BSP tiling, 8px gaps, sketchybar integration. Config: `~/.config/yabai/yabairc`
- **skhd** — vim-style shortcuts (alt+hjkl focus, shift+alt swap, ctrl+alt resize). Config: `~/.skhdrc`
- **JankyBorders** — Catppuccin Mocha lavender active border. Config: `~/.config/borders/bordersrc`. **Settings as of 2026-05-30:** `hidpi=off` (was `on` until 2026-05-30) — baseline RSS dropped from ~100 MB to ~40 MB; bright-lavender (`0xffb4befe`) active color masks the pixelation difference visually. **Known upstream leak** (PR #191 open as of 2026-05-30) — ~10 MB/hour growth from unreleased CGContext on window resize. Restart with `brew services restart borders` if RSS climbs above ~400 MB. Repo notifications subscribed for the merge.
- **SketchyBar** — top bar with spaces, app icons, clock. Config: `~/.config/sketchybar/`

### SIP Configuration (done 2026-04-04)

**[CUSTOM]** SIP partially disabled (`--without fs --without debug --without nvram`) for yabai scripting addition. Significant security tradeoff — enables space management and cross-display window moves.

Partially disabled SIP for yabai scripting addition (space management, window moves across displays).

```
# Recovery Mode:
csrutil enable --without fs --without debug --without nvram

# Then after reboot, NVRAM boot arg for Apple Silicon:
sudo nvram boot-args=-arm64e_preview_abi
# Reboot again

# [CUSTOM] Passwordless sudo for yabai SA auto-load (hash-pinned to specific binary):
echo "$(whoami) ALL=(root) NOPASSWD: sha256:$(shasum -a 256 $(which yabai) | cut -d' ' -f1) $(which yabai) --load-sa" | sudo tee /private/etc/sudoers.d/yabai
```

Scripting addition lines uncommented in `~/.yabairc`. Auto-loads on every yabai restart via the dock_did_restart signal + sudoers entry.

*Note:* The sudoers sha256 hash breaks on yabai updates (new binary = new hash). Re-run the `echo ... | sudo tee` command after `brew upgrade yabai`.

## Shortcuts Quick Reference

| Shortcut | Action |
|----------|--------|
| `⌥⌘C` | Copy file path to clipboard |
| `⌘⇧G` | Go to Folder (Finder) |
| `⌘⇧.` | Toggle hidden files |
| `Space` | Quick Look (preview any file) |
| `` ⌘` `` | Cycle windows of same app |
| `⌘⇧5` | Screenshot/recording tool |
| `⌘⇧V` | Raycast clipboard history (3 months, free) |

## Clipboard

Raycast clipboard history (free, 3 months retention). Copy 'Em installed but disabled — redundant.

## Completed Manual Settings (2026-04-04)

- [x] Night Shift: Custom 10 PM – 8 AM
- [x] "More Space" display resolution
- [x] SIP partial disable for yabai
- [x] Blinking cursor in Terminal
- [x] Hack Nerd Font Mono set in Terminal → Profiles → Clear Dark
