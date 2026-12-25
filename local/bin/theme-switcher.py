#!/usr/bin/env python3
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
STATE_FILE = HOME / ".cache" / "current-theme.txt"

THEMES = [
    # --- DARK PALETTES ---
    {
        "id": "nord",
        "name": "Nord Frost",
        "desc": "Arctic blue-grey",
        "bg": "#2e3440",
        "bg_alt": "#3b4252",
        "surface": "#4c566a",
        "fg": "#eceff4",
        "fg_dim": "#7b88a1",
        "accent": "#88c0d0",
        "accent2": "#81a1c1",
        "green": "#a3be8c",
        "yellow": "#ebcb8b",
        "red": "#bf616a",
        "purple": "#b48ead",
    },
    {
        "id": "everforest",
        "name": "Everforest Sage",
        "desc": "Muted forest green",
        "bg": "#2d353b",
        "bg_alt": "#343f44",
        "surface": "#475258",
        "fg": "#d3c6aa",
        "fg_dim": "#859289",
        "accent": "#a7c080",
        "accent2": "#7fbbb3",
        "green": "#a7c080",
        "yellow": "#dbbc7f",
        "red": "#e67e80",
        "purple": "#d699b6",
    },
    {
        "id": "catppuccin",
        "name": "Catppuccin Mocha",
        "desc": "Soft pastel lavender",
        "bg": "#1e1e2e",
        "bg_alt": "#313244",
        "surface": "#45475a",
        "fg": "#cdd6f4",
        "fg_dim": "#7f849c",
        "accent": "#b4befe",
        "accent2": "#cba6f7",
        "green": "#a6e3a1",
        "yellow": "#f9e2af",
        "red": "#f38ba8",
        "purple": "#cba6f7",
    },
    {
        "id": "rosepine",
        "name": "Rose Pine",
        "desc": "Dusty rose & slate",
        "bg": "#191724",
        "bg_alt": "#26233a",
        "surface": "#403d52",
        "fg": "#e0def4",
        "fg_dim": "#908caa",
        "accent": "#ebbcba",
        "accent2": "#c4a7e7",
        "green": "#9ccfd8",
        "yellow": "#f6c177",
        "red": "#eb6f92",
        "purple": "#c4a7e7",
    },
    {
        "id": "gruvbox",
        "name": "Gruvbox Material",
        "desc": "Warm amber charcoal",
        "bg": "#282828",
        "bg_alt": "#32302f",
        "surface": "#45403d",
        "fg": "#d4be98",
        "fg_dim": "#928374",
        "accent": "#d8a657",
        "accent2": "#7daea3",
        "green": "#a9b665",
        "yellow": "#e78a4e",
        "red": "#ea6962",
        "purple": "#d3869b",
    },
    {
        "id": "kanagawa",
        "name": "Kanagawa Wave",
        "desc": "Deep sumi ink & blue",
        "bg": "#1f1f28",
        "bg_alt": "#2a2a37",
        "surface": "#363646",
        "fg": "#dcd7ba",
        "fg_dim": "#727169",
        "accent": "#7e9cd8",
        "accent2": "#957fb8",
        "green": "#98bb6c",
        "yellow": "#e6c384",
        "red": "#e46876",
        "purple": "#957fb8",
    },
    {
        "id": "tokyonight",
        "name": "Tokyo Night",
        "desc": "Clean midnight indigo",
        "bg": "#1a1b26",
        "bg_alt": "#24283b",
        "surface": "#414868",
        "fg": "#c0caf5",
        "fg_dim": "#565f89",
        "accent": "#7aa2f7",
        "accent2": "#7dcfff",
        "green": "#9ece6a",
        "yellow": "#e0af68",
        "red": "#f7768e",
        "purple": "#bb9af7",
    },
    {
        "id": "monochrome",
        "name": "Monochrome Ash",
        "desc": "Matte dark & silver",
        "bg": "#18181b",
        "bg_alt": "#27272a",
        "surface": "#3f3f46",
        "fg": "#f4f4f5",
        "fg_dim": "#71717a",
        "accent": "#e4e4e7",
        "accent2": "#a1a1aa",
        "green": "#a3b899",
        "yellow": "#d4c29a",
        "red": "#c97b7b",
        "purple": "#a1a1aa",
    },
    # --- GRAY, CREAM & LIGHT PALETTES ---
    {
        "id": "concrete",
        "name": "Warm Concrete",
        "desc": "Matte stone & graphite",
        "bg": "#3a3a3d",
        "bg_alt": "#47474b",
        "surface": "#5a5a60",
        "fg": "#ecebe8",
        "fg_dim": "#a6a5a1",
        "accent": "#d6cfc2",
        "accent2": "#a8b2b8",
        "green": "#9db89a",
        "yellow": "#d9be82",
        "red": "#d47a7a",
        "purple": "#b8a4c4",
    },
    {
        "id": "slate",
        "name": "Foggy Slate",
        "desc": "Soft neutral gray",
        "bg": "#dcdde1",
        "bg_alt": "#cfd1d8",
        "surface": "#bdc0ca",
        "fg": "#22252a",
        "fg_dim": "#5f6573",
        "accent": "#475569",
        "accent2": "#526d82",
        "green": "#467359",
        "yellow": "#9e7328",
        "red": "#b54850",
        "purple": "#6f5a8a",
    },
    {
        "id": "cream",
        "name": "Alabaster Cream",
        "desc": "Warm ivory & espresso",
        "bg": "#f4efe6",
        "bg_alt": "#e9e1d3",
        "surface": "#d9cebc",
        "fg": "#332b24",
        "fg_dim": "#7d7063",
        "accent": "#9c6644",
        "accent2": "#5f7a70",
        "green": "#55754c",
        "yellow": "#b07d2b",
        "red": "#b84a48",
        "purple": "#8a5f7a",
    },
    {
        "id": "rosepine_dawn",
        "name": "Rose Pine Dawn",
        "desc": "Soft cream & muted rose",
        "bg": "#faf4ed",
        "bg_alt": "#f2e9e1",
        "surface": "#dfdad9",
        "fg": "#575279",
        "fg_dim": "#9893a5",
        "accent": "#d7827e",
        "accent2": "#286983",
        "green": "#56949f",
        "yellow": "#ea9d34",
        "red": "#b4637a",
        "purple": "#907aa9",
    },
    {
        "id": "nordsnow",
        "name": "Nord Snow",
        "desc": "Crisp arctic light",
        "bg": "#eceff4",
        "bg_alt": "#e5e9f0",
        "surface": "#d8dee9",
        "fg": "#2e3440",
        "fg_dim": "#616e88",
        "accent": "#5e81ac",
        "accent2": "#4c7a94",
        "green": "#5f8551",
        "yellow": "#b58034",
        "red": "#bf616a",
        "purple": "#91688a",
    },
    {
        "id": "paper",
        "name": "Paper White",
        "desc": "Clean matte white & ink",
        "bg": "#f5f5f7",
        "bg_alt": "#e8e8ed",
        "surface": "#d4d4dc",
        "fg": "#1c1c21",
        "fg_dim": "#6e6e78",
        "accent": "#3b6ea5",
        "accent2": "#5c7fa3",
        "green": "#3d7a53",
        "yellow": "#a67421",
        "red": "#c4454d",
        "purple": "#7a5c9e",
    },
]


def get_theme(theme_id: str) -> dict:
    for t in THEMES:
        if t["id"] == theme_id:
            return t
    return THEMES[0]


def current_theme_id() -> str:
    if STATE_FILE.exists():
        tid = STATE_FILE.read_text().strip()
        if any(t["id"] == tid for t in THEMES):
            return tid
    return "nord"


def write_waybar_colors(t: dict) -> None:
    path = HOME / ".config" / "waybar" / "colors.css"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""/* Auto-generated by theme-switcher.py ({t["name"]}) */
@define-color bg {t["bg"]};
@define-color bg_alt {t["bg_alt"]};
@define-color surface {t["surface"]};
@define-color fg {t["fg"]};
@define-color fg_dim {t["fg_dim"]};
@define-color accent {t["accent"]};
@define-color accent2 {t["accent2"]};
@define-color green {t["green"]};
@define-color yellow {t["yellow"]};
@define-color red {t["red"]};
@define-color purple {t["purple"]};
""")


def write_wofi_style(t: dict) -> None:
    path = HOME / ".config" / "wofi" / "style.css"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""/* Auto-generated by theme-switcher.py ({t["name"]}) */
window {{
  margin: 0px;
  border: 2px solid {t["accent2"]};
  background-color: {t["bg"]};
  border-radius: 16px;
  font-family: "JetBrainsMono Nerd Font";
  font-size: 14px;
}}

#outer-box {{
  margin: 12px;
  border: none;
  background-color: transparent;
}}

#input {{
  margin: 5px 5px 12px 5px;
  border: 1px solid {t["surface"]};
  color: {t["fg"]};
  background-color: {t["bg_alt"]};
  border-radius: 10px;
  padding: 10px 14px;
}}

#input:focus {{
  border: 1px solid {t["accent"]};
}}

#inner-box {{
  margin: 0px;
  border: none;
  background-color: transparent;
}}

#scroll {{
  margin: 0px;
  border: none;
}}

#text {{
  margin: 5px;
  border: none;
  color: {t["fg"]};
}}

#entry {{
  padding: 8px 12px;
  border-radius: 8px;
  margin: 2px 0px;
}}

#entry:selected {{
  background-color: {t["surface"]};
  color: {t["fg"]};
}}

#text:selected {{
  color: {t["accent"]};
  font-weight: bold;
}}

#img {{
  margin-right: 12px;
  background-color: transparent;
}}
""")


def write_hypr_theme(t: dict) -> str:
    border_rgba = f"rgba({t['accent'].lstrip('#')}88)"
    path = HOME / ".config" / "hypr" / "theme.lua"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"""-- Auto-generated by theme-switcher.py ({t["name"]})
return {{
\tid = "{t["id"]}",
\tname = "{t["name"]}",
\tactive_border = "{border_rgba}",
\tinactive_border = "rgba(00000000)",
}}
""")
    return border_rgba


def update_mako(t: dict) -> None:
    path = HOME / ".config" / "mako" / "config"
    path.parent.mkdir(parents=True, exist_ok=True)
    updates = {
        "background-color": f"{t['bg']}ee",
        "text-color": t["fg"],
        "border-color": t["accent"],
    }
    if path.exists():
        lines = path.read_text().splitlines()
        seen = set()
        new_lines = []
        for line in lines:
            key = line.split("=", 1)[0].strip() if "=" in line else ""
            if key in updates:
                new_lines.append(f"{key}={updates[key]}")
                seen.add(key)
            else:
                new_lines.append(line)
        for k, v in updates.items():
            if k not in seen:
                new_lines.append(f"{k}={v}")
        path.write_text("\n".join(new_lines) + "\n")
    else:
        path.write_text(
            "font=JetBrainsMono Nerd Font 10\n"
            "border-size=2\n"
            "border-radius=10\n"
            "padding=12\n"
            "default-timeout=4000\n"
            + "\n".join(f"{k}={v}" for k, v in updates.items())
            + "\n"
        )
    subprocess.run(
        ["makoctl", "reload"], stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL
    )


def apply_theme(theme_id: str, notify: bool = True) -> None:
    t = get_theme(theme_id)
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(t["id"])

    # 1. Waybar colors & Wofi style (tanpa @import agar tidak pernah transparan)
    write_waybar_colors(t)
    write_wofi_style(t)

    # 2. Hyprland active border (persist + live)
    border_rgba = write_hypr_theme(t)
    res = subprocess.run(
        [
            "hyprctl",
            "eval",
            f'hl.config({{ general = {{ col = {{ active_border = "{border_rgba}" }} }} }})',
        ],
        stderr=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
    )
    if res.returncode != 0:
        subprocess.run(
            ["hyprctl", "keyword", "general:col.active_border", border_rgba],
            stderr=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
        )

    # 3. Mako notification colors
    update_mako(t)

    # 4. Reload Waybar
    subprocess.run(["pkill", "-SIGUSR2", "waybar"], stderr=subprocess.DEVNULL)

    if notify:
        subprocess.run(
            ["notify-send", "Theme Switched", f"{t['name']} — {t['desc']}"],
            stderr=subprocess.DEVNULL,
        )


def mode_waybar() -> None:
    t = get_theme(current_theme_id())
    name = html.escape(t["name"])
    desc = html.escape(t["desc"])
    tooltip = (
        f"<span foreground='{t['accent']}' weight='bold'>󰏘  {name}</span>\n"
        f"<span foreground='{t['fg_dim']}'>{desc}</span>\n"
        f"<span foreground='{t['fg']}'>Left-Click: Choose Theme  |  Right-Click: Next</span>"
    )
    print(json.dumps({"text": "󰏘", "tooltip": tooltip, "class": t["id"]}))


def mode_menu() -> None:
    cur = current_theme_id()
    rows = []
    for t in THEMES:
        active = " ✦" if t["id"] == cur else ""
        name = html.escape(t["name"])
        desc = html.escape(t["desc"])
        dots = (
            f"<span foreground='{t['accent']}'>●</span>"
            f"<span foreground='{t['accent2']}'>●</span>"
            f"<span foreground='{t['green']}'>●</span>"
        )
        rows.append(
            f"{dots}  <b>{name}</b>{active}  "
            f"<span foreground='{t['fg_dim']}'>— {desc}</span>"
        )

    proc = subprocess.run(
        [
            "wofi",
            "--dmenu",
            "--allow-markup",
            "--insensitive",
            "--prompt",
            "Choose Theme...",
            "--width",
            "500",
            "--height",
            "560",
        ],
        input="\n".join(rows),
        text=True,
        capture_output=True,
    )
    choice = re.sub(r"<[^>]+>", "", proc.stdout).strip()
    if not choice:
        return

    for t in THEMES:
        if t["name"] in choice:
            apply_theme(t["id"])
            break


def mode_next() -> None:
    cur = current_theme_id()
    ids = [t["id"] for t in THEMES]
    next_id = ids[(ids.index(cur) + 1) % len(ids)]
    apply_theme(next_id)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--menu"
    if arg == "--waybar":
        mode_waybar()
    elif arg == "--next":
        mode_next()
    elif arg == "--apply" and len(sys.argv) > 2:
        apply_theme(sys.argv[2], notify=False)
    else:
        mode_menu()
