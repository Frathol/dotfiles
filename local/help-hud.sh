#!/usr/bin/env bash

# Nord Palette (Truecolor)
RESET='\033[0m'
BOLD='\033[1m'
DIM='\033[38;2;97;110;136m'
TEXT='\033[38;2;216;222;233m'
FROST='\033[38;2;136;192;208m'
BLUE='\033[38;2;129;161;193m'
YELLOW='\033[38;2;235;203;139m'
GREEN='\033[38;2;163;190;140m'
RED='\033[38;2;191;97;106m'
PURPLE='\033[38;2;180;142;173m'

section() {
  printf "\n  ${BOLD}${BLUE}▸ %s${RESET}\n" "$1"
  printf "  ${DIM}──────────────────────────────────────────────────────────────────────────────${RESET}\n"
}

row() {
  printf "  ${BOLD}${FROST}%-22s${RESET} ${TEXT}%s${RESET}\n" "$1" "$2"
}

warn_row() {
  printf "  ${BOLD}${RED}%-22s${RESET} ${TEXT}%s${RESET}\n" "$1" "$2"
}

render() {
  local title="HOW TO USE THIS LAPTOP :)"
  local sub="Yes, there is no Start Menu. Breathe."
  local width=76
  local plain="${title}  //  ${sub}"
  local pad_l=$(((width - ${#plain}) / 2))
  local pad_r=$((width - ${#plain} - pad_l))

  printf "\n"
  printf "  ${BOLD}${FROST}╭%s╮${RESET}\n" "$(printf '─%.0s' $(seq 1 $width))"
  printf "  ${BOLD}${FROST}│${RESET}%*s${BOLD}${TEXT}%s${RESET}  ${DIM}//${RESET}  ${YELLOW}%s${RESET}%*s${BOLD}${FROST}│${RESET}\n" \
    "$pad_l" "" "$title" "$sub" "$pad_r" ""
  printf "  ${BOLD}${FROST}╰%s╯${RESET}\n" "$(printf '─%.0s' $(seq 1 $width))"
  printf "  ${DIM}Note: \"Super\" is the Windows key. It runs Arch now. Make peace with it.${RESET}\n"

  section "BORROWING THIS LAPTOP? START HERE"
  row "Super + R" "App launcher. Type what you want, hit Enter."
  row "Ctrl + Super + F" "Firefox. Probably the only reason you borrowed this."
  row "Super + E" "File manager (Thunar). Safe graphical territory."
  row "Super + Q" "Terminal (Kitty). Enter at your own risk."
  row "Super + C" "Close active window. Stop looking for the tiny X."
  row "Super + L" "Lock screen. No, the password is not 1234."
  warn_row "Super + M" "Nuke the entire desktop session. Please don't."

  section "WINDOW GYMNASTICS (THEY TILE AUTOMATICALLY—DON'T PANIC)"
  row "Super + Arrows" "Move focus between windows."
  row "Super + F" "Fullscreen. Hides the chaos."
  row "Super + V" "Float / unfloat window (pretends to be Windows for a sec)."
  row "Super + J" "Flip split direction (horizontal <-> vertical)."
  row "Super + P" "Pseudo-tile. Centers the window like it's in a museum."
  row "Super + Left-Drag" "Drag any window anywhere."
  row "Super + Right-Drag" "Resize window with mouse like a civilized person."

  section "WORKSPACES & MONITORS (1–6 LAPTOP  |  7–10 HDMI)"
  row "Super + 1..9 / 0" "Teleport to workspace 1–10."
  row "Super + Shift + #" "Yeet current window to another workspace."
  row "Super + Scroll" "Glide through workspaces (or 3-finger horizontal swipe)."
  row "Super + S" "Open the secret 'magic' drawer (scratchpad)."
  row "Super + Shift + S" "Hide current window inside the 'magic' drawer."
  row "Super + Shift + ,/." "Fling window to the left or right monitor."

  section "SCREENSHOTS, CLIPBOARD & DISPLAY RESCUE"
  row "Super + Alt + S" "Snip area screenshot (auto-copied + saved to Pictures)."
  row "Super + Print" "Full screenshot (auto-copied + saved)."
  row "Super + Shift + V" "Clipboard history. Recover what you accidentally overwrote."
  row "Ctrl + Super + P" "Monitor layout GUI (nwg-displays)."
  row "Super + Alt + P" "Projector script. Instant presentation damage control."

  section "VIBES, MONITORING & SIDE QUESTS"
  row "Super + I" "System Monitor HUD (check why the fans are taking off)."
  row "Super + B" "Toggle top bar (Waybar). Peak minimalism."
  row "Super + W" "Wallpaper picker. Fresh paint, zero effort."
  row "Super + D" "Roll a dice. Outsource tough life decisions."
  row "Super + G" "Launch Scoundrel (urgent card-dungeon break)."
  row "Super + Alt + T" "Toggle this cheat sheet."

  printf "\n  ${DIM}Media & brightness keys work normally—even while the screen is locked.${RESET}\n"
  printf "  ${GREEN}Press [q] or [Super + Alt + T] to close${RESET}  ${DIM}|  Scroll / Arrow keys to navigate${RESET}\n\n"
}

render | less -R --mouse --wheel-lines=3 -P " [q] Close  |  Scroll / Arrows to read "
