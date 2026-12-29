#!/usr/bin/env bash

# Dynamic Palette (follows active theme from theme-switcher.py)
THEME=$(cat "$HOME/.cache/current-theme.txt" 2>/dev/null || echo "nord")

RESET='\033[0m'
BOLD='\033[1m'

case "$THEME" in
  everforest)
    DIM='\033[38;2;133;146;137m'
    TEXT='\033[38;2;211;198;170m'
    FROST='\033[38;2;167;192;128m'
    BLUE='\033[38;2;127;187;179m'
    YELLOW='\033[38;2;219;188;127m'
    GREEN='\033[38;2;167;192;128m'
    RED='\033[38;2;230;126;128m'
    ;;
  catppuccin)
    DIM='\033[38;2;127;132;156m'
    TEXT='\033[38;2;205;214;244m'
    FROST='\033[38;2;180;190;254m'
    BLUE='\033[38;2;203;166;247m'
    YELLOW='\033[38;2;249;226;175m'
    GREEN='\033[38;2;166;227;161m'
    RED='\033[38;2;243;139;168m'
    ;;
  rosepine)
    DIM='\033[38;2;144;140;170m'
    TEXT='\033[38;2;224;222;244m'
    FROST='\033[38;2;235;188;186m'
    BLUE='\033[38;2;196;167;231m'
    YELLOW='\033[38;2;246;193;119m'
    GREEN='\033[38;2;156;207;216m'
    RED='\033[38;2;235;111;146m'
    ;;
  gruvbox)
    DIM='\033[38;2;146;131;116m'
    TEXT='\033[38;2;212;190;152m'
    FROST='\033[38;2;216;166;87m'
    BLUE='\033[38;2;125;174;163m'
    YELLOW='\033[38;2;231;138;78m'
    GREEN='\033[38;2;169;182;101m'
    RED='\033[38;2;234;105;98m'
    ;;
  kanagawa)
    DIM='\033[38;2;114;113;105m'
    TEXT='\033[38;2;220;215;186m'
    FROST='\033[38;2;126;156;216m'
    BLUE='\033[38;2;149;127;184m'
    YELLOW='\033[38;2;230;195;132m'
    GREEN='\033[38;2;152;187;108m'
    RED='\033[38;2;228;104;118m'
    ;;
  tokyonight)
    DIM='\033[38;2;86;95;137m'
    TEXT='\033[38;2;192;202;245m'
    FROST='\033[38;2;122;162;247m'
    BLUE='\033[38;2;125;207;255m'
    YELLOW='\033[38;2;224;175;104m'
    GREEN='\033[38;2;158;206;106m'
    RED='\033[38;2;247;118;142m'
    ;;
  monochrome)
    DIM='\033[38;2;113;113;122m'
    TEXT='\033[38;2;244;244;245m'
    FROST='\033[38;2;228;228;231m'
    BLUE='\033[38;2;161;161;170m'
    YELLOW='\033[38;2;212;194;154m'
    GREEN='\033[38;2;163;184;153m'
    RED='\033[38;2;201;123;123m'
    ;;
  concrete)
    DIM='\033[38;2;166;165;161m'
    TEXT='\033[38;2;236;235;232m'
    FROST='\033[38;2;214;207;194m'
    BLUE='\033[38;2;168;178;184m'
    YELLOW='\033[38;2;217;190;130m'
    GREEN='\033[38;2;157;184;154m'
    RED='\033[38;2;212;122;122m'
    ;;
  slate)
    DIM='\033[38;2;148;155;168m'
    TEXT='\033[38;2;220;221;225m'
    FROST='\033[38;2;165;180;200m'
    BLUE='\033[38;2;130;160;185m'
    YELLOW='\033[38;2;214;182;120m'
    GREEN='\033[38;2;138;186;156m'
    RED='\033[38;2;224;122;130m'
    ;;
  cream)
    DIM='\033[38;2;158;145;132m'
    TEXT='\033[38;2;244;239;230m'
    FROST='\033[38;2;214;168;132m'
    BLUE='\033[38;2;143;179;166m'
    YELLOW='\033[38;2;224;184;110m'
    GREEN='\033[38;2;152;186;138m'
    RED='\033[38;2;224;122;118m'
    ;;
  rosepine_dawn)
    DIM='\033[38;2;152;147;165m'
    TEXT='\033[38;2;250;244;237m'
    FROST='\033[38;2;215;130;126m'
    BLUE='\033[38;2;144;188;204m'
    YELLOW='\033[38;2;234;157;52m'
    GREEN='\033[38;2;134;189;196m'
    RED='\033[38;2;212;118;142m'
    ;;
  nordsnow)
    DIM='\033[38;2;136;148;172m'
    TEXT='\033[38;2;236;239;244m'
    FROST='\033[38;2;143;188;187m'
    BLUE='\033[38;2;129;161;193m'
    YELLOW='\033[38;2;235;203;139m'
    GREEN='\033[38;2;163;190;140m'
    RED='\033[38;2;214;116;124m'
    ;;
  paper)
    DIM='\033[38;2;142;142;152m'
    TEXT='\033[38;2;245;245;247m'
    FROST='\033[38;2;148;188;230m'
    BLUE='\033[38;2;168;190;214m'
    YELLOW='\033[38;2;224;186;112m'
    GREEN='\033[38;2;132;194;154m'
    RED='\033[38;2;228;118;126m'
    ;;
  *)
    # Nord Frost (Default)
    DIM='\033[38;2;97;110;136m'
    TEXT='\033[38;2;216;222;233m'
    FROST='\033[38;2;136;192;208m'
    BLUE='\033[38;2;129;161;193m'
    YELLOW='\033[38;2;235;203;139m'
    GREEN='\033[38;2;163;190;140m'
    RED='\033[38;2;191;97;106m'
    ;;
esac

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
  row "Super + T" "Theme switcher. Repaint the setup (or click 󰏘 on bar)."
  row "Super + I" "System Monitor HUD (check why the fans are taking off)."
  row "Super + B" "Toggle top bar (Waybar). Peak minimalism."
  row "Super + W" "Wallpaper picker. Fresh paint, zero effort."
  row "Super + D" "Roll a dice. Outsource tough life decisions."
  row "Super + G" "Launch Scoundrel (urgent card-dungeon break)."
  row "Super + Alt + C" "Cybersec CLI cheatsheet HUD (press / to search)."
  row "Super + Alt + T" "Toggle this cheat sheet."

  printf "\n  ${DIM}Media & brightness keys work normally—even while the screen is locked.${RESET}\n"
  row "Super + Alt + C" "Cybersec CLI cheatsheet HUD (press / to search)."
  printf "  ${GREEN}Press [q] or [Super + Alt + T] to close${RESET}  ${DIM}|  Scroll / Arrow keys to navigate${RESET}\n\n"
}

render | LESSUTFCHARDEF="E000-F8FF:p,F0000-FFFFD:p,100000-10FFFD:p" less -R --mouse --wheel-lines=3 -P " [q] Close  |  Scroll / Arrows to read "
