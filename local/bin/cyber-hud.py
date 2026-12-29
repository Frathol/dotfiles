#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
STATE_FILE = HOME / ".cache" / "current-theme.txt"
DATA_FILE = HOME / ".config" / "cyber-hud" / "cheatsheet.md"

# Palettes matched to theme-switcher.py (tuned for dark translucent Kitty)
PALETTES = {
    "nord":       {"dim": "97;110;136",  "text": "216;222;233", "accent": "136;192;208", "accent2": "129;161;193", "yellow": "235;203;139", "red": "191;97;106"},
    "everforest": {"dim": "133;146;137", "text": "211;198;170", "accent": "167;192;128", "accent2": "127;187;179", "yellow": "219;188;127", "red": "230;126;128"},
    "catppuccin": {"dim": "127;132;156", "text": "205;214;244", "accent": "180;190;254", "accent2": "203;166;247", "yellow": "249;226;175", "red": "243;139;168"},
    "rosepine":   {"dim": "144;140;170", "text": "224;222;244", "accent": "235;188;186", "accent2": "196;167;231", "yellow": "246;193;119", "red": "235;111;146"},
    "gruvbox":    {"dim": "146;131;116", "text": "212;190;152", "accent": "216;166;87",  "accent2": "125;174;163", "yellow": "231;138;78",  "red": "234;105;98"},
    "kanagawa":   {"dim": "114;113;105", "text": "220;215;186", "accent": "126;156;216", "accent2": "149;127;184", "yellow": "230;195;132", "red": "228;104;118"},
    "tokyonight": {"dim": "86;95;137",   "text": "192;202;245", "accent": "122;162;247", "accent2": "125;207;255", "yellow": "224;175;104", "red": "247;118;142"},
    "monochrome": {"dim": "113;113;122", "text": "244;244;245", "accent": "228;228;231", "accent2": "161;161;170", "yellow": "212;194;154", "red": "201;123;123"},
    "concrete":   {"dim": "166;165;161", "text": "236;235;232", "accent": "214;207;194", "accent2": "168;178;184", "yellow": "217;190;130", "red": "212;122;122"},
    "slate":      {"dim": "148;155;168", "text": "220;221;225", "accent": "165;180;200", "accent2": "130;160;185", "yellow": "214;182;120", "red": "224;122;130"},
    "cream":      {"dim": "158;145;132", "text": "244;239;230", "accent": "214;168;132", "accent2": "143;179;166", "yellow": "224;184;110", "red": "224;122;118"},
    "rosepine_dawn": {"dim": "152;147;165", "text": "250;244;237", "accent": "215;130;126", "accent2": "144;188;204", "yellow": "234;157;52", "red": "212;118;142"},
    "nordsnow":   {"dim": "136;148;172", "text": "236;239;244", "accent": "143;188;187", "accent2": "129;161;193", "yellow": "235;203;139", "red": "214;116;124"},
    "paper":      {"dim": "142;142;152", "text": "245;245;247", "accent": "148;188;230", "accent2": "168;190;214", "yellow": "224;186;112", "red": "228;118;126"},
}

RESET = "\033[0m"
BOLD = "\033[1m"


def fg(rgb: str) -> str:
    return f"\033[38;2;{rgb}m"


def get_theme() -> tuple[str, dict]:
    tid = STATE_FILE.read_text().strip() if STATE_FILE.exists() else "nord"
    if tid not in PALETTES:
        tid = "nord"
    return tid, PALETTES[tid]


def parse_cheatsheet(path: Path) -> list[tuple[str, list[tuple[str, str]]]]:
    if not path.exists():
        return []
    sections: list[tuple[str, list[tuple[str, str]]]] = []
    cur_title = "GENERAL"
    cur_items: list[tuple[str, str]] = []

    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") and not line.startswith("## "):
            continue
        if line.startswith("## "):
            if cur_items:
                sections.append((cur_title, cur_items))
            cur_title = line[3:].strip()
            cur_items = []
        elif "::" in line:
            cmd, desc = line.split("::", 1)
            cur_items.append((cmd.strip(), desc.strip()))

    if cur_items:
        sections.append((cur_title, cur_items))
    return sections


def style_cmd(cmd: str, c: dict) -> str:
    parts = cmd.split(" ", 2)
    if parts[0] == "sudo" and len(parts) >= 2:
        rest = f" {parts[2]}" if len(parts) == 3 else ""
        return f"{fg(c['yellow'])}sudo{RESET} {BOLD}{fg(c['accent'])}{parts[1]}{RESET}{fg(c['text'])}{rest}{RESET}"
    first = parts[0]
    rest = cmd[len(first):]
    return f"{BOLD}{fg(c['accent'])}{first}{RESET}{fg(c['text'])}{rest}{RESET}"


def render(sections: list, tid: str, c: dict, query: str | None = None) -> str:
    rule = "─" * 88
    out: list[str] = []

    if not query:
        title = "CYBERSEC CLI REFERENCE"
        badge = f"theme: {tid}"
        gap = max(2, 88 - len(title) - len(badge))
        out.append("")
        out.append(f"  {BOLD}{fg(c['text'])}{title}{RESET}{' ' * gap}{fg(c['dim'])}{badge}{RESET}")
        out.append(f"  {fg(c['dim'])}{rule}{RESET}")
        out.append(
            f"  {fg(c['accent'])}/{RESET} {fg(c['dim'])}search   "
            f"{fg(c['accent'])}n/N{RESET} {fg(c['dim'])}next/prev   "
            f"{fg(c['accent'])}q{RESET} {fg(c['dim'])}close   "
            f"{fg(c['dim'])}│   edit:{RESET} {fg(c['accent2'])}cs-edit{RESET}"
        )

    q = query.lower() if query else None
    matched_any = False

    for title, items in sections:
        if q:
            if q in title.lower():
                filtered = items
            else:
                filtered = [(cmd, desc) for cmd, desc in items if q in cmd.lower() or q in desc.lower()]
        else:
            filtered = items

        if not filtered:
            continue

        matched_any = True
        out.append("")
        out.append(f"  {BOLD}{fg(c['accent2'])}{title}{RESET}")
        out.append(f"  {fg(c['dim'])}{rule}{RESET}")

        for cmd, desc in filtered:
            out.append(f"  {fg(c['dim'])}›{RESET} {style_cmd(cmd, c)}")
            out.append(f"    {fg(c['dim'])}{desc}{RESET}")

    if not matched_any:
        out.append(f"\n  {fg(c['red'])}No matching entries for '{query}'.{RESET}")

    if not query:
        out.append("")
        out.append(f"  {fg(c['dim'])}{rule}{RESET}")
        out.append(f"  {fg(c['dim'])}Source: ~/.config/cyber-hud/cheatsheet.md   │   Toggle: Super + Alt + C{RESET}\n")
    else:
        out.append("")

    return "\n".join(out)


def main() -> None:
    tid, palette = get_theme()
    sections = parse_cheatsheet(DATA_FILE)
    query = " ".join(sys.argv[1:]).strip() or None
    output = render(sections, tid, palette, query=query)

    # Search mode: print directly to terminal
    if query or not sys.stdout.isatty():
        print(output)
        return

    # HUD mode: open in interactive scrollable pager with / search
    env = os.environ.copy()
    env["LESSUTFCHARDEF"] = "E000-F8FF:p,F0000-FFFFD:p,100000-10FFFD:p"
    try:
        proc = subprocess.Popen(
            [
                "less", "-R", "-i", "--mouse", "--wheel-lines=3",
                "-P", " [/] Search  [n/N] Next  [q] Close ",
            ],
            stdin=subprocess.PIPE,
            env=env,
        )
        proc.communicate(output.encode("utf-8"))
    except (BrokenPipeError, KeyboardInterrupt):
        pass


if __name__ == "__main__":
    main()
