#!/usr/bin/env python3
"""Generate cohesive monochrome dark-violet SVG pills for @gudkovWay profile README.

Colors are baked explicitly into every SVG (never `currentColor`) so GitHub's
<img> sanitizer renders them identically on GitHub Dark and GitHub Light themes.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "assets" / "skills"
BUTTONS_DIR = ROOT / "assets" / "buttons"

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# Clean 24x24 geometric / monochrome icons matching Lucy silver-lilac + rainy slate palette
SKILLS = [
    {
        "file": "typescript.svg",
        "label": "TypeScript",
        "color": "#a5b4fc",
        "paths": (
            '<rect x="3" y="3" width="18" height="18" rx="3" stroke-width="1.8"/>'
            '<path d="M7.5 10.5h5M10 10.5v6.5M14.5 15.8c.5.7 1.3 1.1 2.2 1.1 1.2 0 2-.6 2-1.5 0-1-.8-1.3-2-1.6-1.1-.3-1.9-.6-1.9-1.5 0-.9.8-1.5 1.9-1.5.8 0 1.5.3 2 .9" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "file": "vue.svg",
        "label": "Vue",
        "color": "#c4b5fd",
        "paths": (
            '<path d="M2.5 4.5h4.2L12 13.8l5.3-9.3h4.2L12 20.5 2.5 4.5Z" stroke-width="1.75" stroke-linejoin="round"/>'
            '<path d="M7.5 4.5 12 12.2l4.5-7.7" stroke-width="1.6" stroke-linejoin="round"/>'
        ),
    },
    {
        "file": "nuxt.svg",
        "label": "Nuxt",
        "color": "#a78bfa",
        "paths": (
            '<path d="M2.5 18.5 9.5 6.2 14.5 15M11.8 18.5 16 11l5.5 7.5H2.5Z" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "file": "python.svg",
        "label": "Python",
        "color": "#93c5fd",
        "paths": (
            '<path d="M12 3.2c-3.4 0-3.2 1.5-3.2 1.5v1.8h3.4v.8H7.4S4.5 7 4.5 10.6s2.5 3.4 2.5 3.4h1.5v-1.7s-.1-2.3 2.3-2.3h3.6s2.1 0 2.1-2V5.3s.3-2.1-4.5-2.1Z" stroke-width="1.5" stroke-linejoin="round"/>'
            '<path d="M12 20.8c3.4 0 3.2-1.5 3.2-1.5v-1.8h-3.4v-.8h4.8s2.9.3 2.9-3.3-2.5-3.4-2.5-3.4h-1.5v1.7s.1 2.3-2.3 2.3H9.6s-2.1 0-2.1 2v2.7s-.3 2.1 4.5 2.1Z" stroke-width="1.5" stroke-linejoin="round"/>'
        ),
    },
    {
        "file": "postgresql.svg",
        "label": "PostgreSQL",
        "color": "#b4c6fc",
        "paths": (
            '<ellipse cx="12" cy="6.2" rx="7.2" ry="2.8" stroke-width="1.7"/>'
            '<path d="M4.8 6.2v11.6c0 1.55 3.22 2.8 7.2 2.8s7.2-1.25 7.2-2.8V6.2" stroke-width="1.7"/>'
            '<path d="M4.8 12c0 1.55 3.22 2.8 7.2 2.8s7.2-1.25 7.2-2.8" stroke-width="1.6"/>'
        ),
    },
    {
        "file": "rust.svg",
        "label": "Rust",
        "color": "#cbd5e1",
        "paths": (
            '<circle cx="12" cy="12" r="4.5" stroke-width="1.8"/>'
            '<path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M18.5 5.5l-1.7 1.7M7.2 16.8l-1.7 1.7" stroke-width="1.8" stroke-linecap="round"/>'
        ),
    },
    {
        "file": "linux.svg",
        "label": "Linux",
        "color": "#93c5fd",
        "paths": (
            '<rect x="3" y="4.5" width="18" height="15" rx="2.5" stroke-width="1.8"/>'
            '<path d="m7.5 9.5 3 2.5-3 2.5M12.5 14.5h4" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
]

BUTTONS = [
    {
        "file": "telegram.svg",
        "label": "Telegram",
        "bg": "#4c3d7a",
        "border": "#6f5cb0",
        "fg": "#f5f3ff",
        "icon_color": "#f5f3ff",
        "mode": "fill",
        "paths": (
            '<path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/>'
        ),
    },
    {
        "file": "workstation.svg",
        "label": "Workstation",
        "bg": "#151821",
        "border": "#363b52",
        "fg": "#e6edf3",
        "icon_color": "#c4b5fd",
        "mode": "stroke",
        "paths": (
            '<rect x="3" y="4.5" width="18" height="15" rx="2.5" stroke-width="1.8"/>'
            '<path d="m7.5 9.5 3 2.5-3 2.5M12.5 14.5h4" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
    {
        "file": "repositories.svg",
        "label": "Repositories",
        "bg": "#151821",
        "border": "#363b52",
        "fg": "#e6edf3",
        "icon_color": "#94a3b8",
        "mode": "stroke",
        "paths": (
            '<path d="m12 3 9 4.5-9 4.5-9-4.5L12 3Z" stroke-width="1.8" stroke-linejoin="round"/>'
            '<path d="m3 12 9 4.5 9-4.5M3 16.5 12 21l9-4.5" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        ),
    },
]


def render_skill(item: dict) -> str:
    label = item["label"]
    width = max(72, int(round(len(label) * 7.1 + 38)))
    scale = 15.0 / 24.0
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="30" '
        f'viewBox="0 0 {width} 30" role="img" aria-label="{escape(label)}">'
        f'<rect x=".5" y=".5" width="{width - 1}" height="29" rx="8" fill="#151821" stroke="#2f3549"/>'
        f'<g transform="translate(9 7.5) scale({scale:.6f})" fill="none" stroke="{item["color"]}">'
        f'{item["paths"]}</g>'
        f'<text x="30" y="19.2" fill="#e6edf3" font-family="{FONT}" '
        f'font-size="12" font-weight="600">{escape(label)}</text>'
        f"</svg>\n"
    )


def render_button(item: dict) -> str:
    label = item["label"]
    width = max(84, int(round(len(label) * 6.9 + 40)))
    scale = 15.0 / 24.0
    if item["mode"] == "fill":
        icon_attr = f'fill="{item["icon_color"]}"'
    else:
        icon_attr = f'fill="none" stroke="{item["icon_color"]}"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="28" '
        f'viewBox="0 0 {width} 28" role="img" aria-label="{escape(label)}">'
        f'<rect x=".5" y=".5" width="{width - 1}" height="27" rx="7" '
        f'fill="{item["bg"]}" stroke="{item["border"]}"/>'
        f'<g transform="translate(9 6.5) scale({scale:.6f})" {icon_attr}>'
        f'{item["paths"]}</g>'
        f'<text x="30" y="18.2" fill="{item["fg"]}" font-family="{FONT}" '
        f'font-size="11.5" font-weight="600">{escape(label)}</text>'
        f"</svg>\n"
    )


def main() -> None:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    BUTTONS_DIR.mkdir(parents=True, exist_ok=True)
    for item in SKILLS:
        (SKILLS_DIR / item["file"]).write_text(render_skill(item), encoding="utf-8")
    for item in BUTTONS:
        (BUTTONS_DIR / item["file"]).write_text(render_button(item), encoding="utf-8")
    print(f"Generated {len(SKILLS)} skill pills and {len(BUTTONS)} CTA buttons.")


if __name__ == "__main__":
    main()
