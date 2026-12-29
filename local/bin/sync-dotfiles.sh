#!/usr/bin/env bash
set -euo pipefail

REPO="$HOME/Personal/dotfiles"

# Daftar folder & file dari ~/.config yang mau disinkronkan
CONFIG_DIRS=(
  fastfetch
  hypr
  cyber-hud
  kitty
  mako
  nvim
  waybar
  wofi
  VirtualBox
)
CONFIG_FILES=(
  starship.toml
)

RSYNC_OPTS=(
  -av --delete
  --exclude='.git'
  --exclude='*.bak'
  --exclude='*.log*'
  --exclude='*-prev'
  --exclude='__pycache__'
)

if [[ ! -d "$REPO/.git" ]]; then
  echo "Error: Repo git tidak ditemukan di $REPO"
  exit 1
fi

echo "==> Menyinkronkan ~/.config ..."
mkdir -p "$REPO/config"
for dir in "${CONFIG_DIRS[@]}"; do
  if [[ -d "$HOME/.config/$dir" ]]; then
    mkdir -p "$REPO/config/$dir"
    rsync "${RSYNC_OPTS[@]}" "$HOME/.config/$dir/" "$REPO/config/$dir/"
  fi
done

for file in "${CONFIG_FILES[@]}"; do
  if [[ -f "$HOME/.config/$file" ]]; then
    cp -f "$HOME/.config/$file" "$REPO/config/$file"
  fi
done

echo "==> Menyinkronkan ~/.local/bin ..."
if [[ -d "$HOME/.local/bin" ]]; then
  mkdir -p "$REPO/local/bin"
  rsync "${RSYNC_OPTS[@]}" "$HOME/.local/bin/" "$REPO/local/bin/"
fi

echo "==> Menyinkronkan /etc/ly ..."
if [[ -r /etc/ly ]]; then
  mkdir -p "$REPO/etc/ly"
  rsync -av --exclude='.git' /etc/ly/ "$REPO/etc/ly/" 2>/dev/null || true
fi

cd "$REPO"
echo
echo "==> Perubahan di repo dotfiles:"
git status -s

if [[ -z "$(git status --porcelain)" ]]; then
  echo "Sudah up-to-date, tidak ada perubahan untuk di-push."
  exit 0
fi

# Pakai argumen pertama sebagai pesan commit, atau minta input interaktif
if [[ $# -gt 0 ]]; then
  COMMIT_MSG="$*"
else
  DEFAULT_MSG="sync: update dotfiles ($(date '+%Y-%m-%d %H:%M'))"
  read -rp "Pesan commit [Enter = \"$DEFAULT_MSG\"]: " COMMIT_MSG
  COMMIT_MSG="${COMMIT_MSG:-$DEFAULT_MSG}"
fi

read -rp "Lanjut git add, commit, dan push? [Y/n]: " CONFIRM
CONFIRM="${CONFIRM:-Y}"

if [[ "$CONFIRM" =~ ^[Yy]$ ]]; then
  git add -A
  git commit -m "$COMMIT_MSG"
  git push
  echo "Done! Dotfiles berhasil di-push."
else
  echo "Dibatalkan. File sudah ter-copy ke $REPO, belum di-commit."
fi
