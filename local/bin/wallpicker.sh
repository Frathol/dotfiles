#!/usr/bin/env bash
set -euo pipefail

# Toggle: kalau Wofi sedang terbuka, tutup saja
if pgrep -x wofi >/dev/null; then
  pkill -x wofi
  exit 0
fi

DIR="$HOME/Pictures/Wallpaper"
THUMB_DIR="$HOME/.cache/wallpicker-thumbs"
mkdir -p "$THUMB_DIR"

# Kumpulkan hanya file gambar (skip current_wallpaper.png & file video .mp4), urut natural
mapfile -t FILES < <(
  find "$DIR" -maxdepth 1 -type f \
    \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \) \
    ! -name 'current_wallpaper.png' \
    -printf '%f\n' | sort -V
)

if [[ ${#FILES[@]} -eq 0 ]]; then
  notify-send "Wallpaper Picker" "Tidak ada file gambar di $DIR"
  exit 1
fi

# Buat thumbnail 16:9 (di-cache supaya buka berikutnya instan)
MENU_INPUT=""
for file in "${FILES[@]}"; do
  src="$DIR/$file"
  hash=$(printf '%s' "$file" | md5sum | cut -d' ' -f1)
  thumb="$THUMB_DIR/${hash}.png"

  if [[ ! -f "$thumb" || "$src" -nt "$thumb" ]]; then
    if command -v ffmpeg >/dev/null 2>&1; then
      ffmpeg -loglevel error -y -i "$src" \
        -vf "scale=240:135:force_original_aspect_ratio=increase,crop=240:135" \
        -frames:v 1 "$thumb" 2>/dev/null || thumb="$src"
    elif command -v magick >/dev/null 2>&1; then
      magick "$src" -thumbnail 240x135^ -gravity center -extent 240x135 "$thumb" 2>/dev/null || thumb="$src"
    else
      thumb="$src"
    fi
  fi

  MENU_INPUT+="img:${thumb}:text:${file}"$'\n'
done

# Buka Wofi dalam mode grid visual di tengah layar
SELECTED=$(printf '%s' "$MENU_INPUT" | wofi \
  --dmenu \
  --allow-images \
  --insensitive \
  --prompt "Choose Wallpaper..." \
  --cache-file /dev/null \
  --width 940 \
  --height 620 \
  --define=location=center \
  --define=x=0 \
  --define=y=0 \
  --define=columns=2 \
  --define=image_size=180 \
  --define=hide_scroll=true) || exit 0

[[ -z "$SELECTED" ]] && exit 0

PILIHAN="${SELECTED#*:text:}"
FULL_PATH="$DIR/$PILIHAN"
[[ ! -f "$FULL_PATH" ]] && exit 1

# Update symlink untuk autostart saat boot berikutnya
ln -sf "$FULL_PATH" "$DIR/current_wallpaper.png"

# Pastikan hyprpaper aktif, lalu pasang dari path asli (anti bug cache symlink)
pgrep -x hyprpaper >/dev/null || { hyprpaper >/dev/null 2>&1 & disown; sleep 0.5; }

hyprctl hyprpaper preload "$FULL_PATH" >/dev/null 2>&1 || true
hyprctl hyprpaper wallpaper ",$FULL_PATH" >/dev/null 2>&1
hyprctl hyprpaper unload unused >/dev/null 2>&1 || true

notify-send "Wallpaper Updated" "$PILIHAN"
