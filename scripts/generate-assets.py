#!/usr/bin/env python3
"""Generate cohesive monochrome dark-violet SVG pills for @gudkovWay profile README.

Colors are baked explicitly into every SVG (never `currentColor`) so GitHub's
<img> sanitizer renders them identically on GitHub Dark and GitHub Light themes.
"""
from __future__ import annotations

import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "assets" / "skills"
BUTTONS_DIR = ROOT / "assets" / "buttons"
HEADERS_DIR = ROOT / "assets" / "headers"
FETCH_PORTRAIT = ROOT / "assets" / "fetch-portrait.png"
FETCH_OUT = ROOT / "assets" / "fetch.svg"

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
DISPLAY_FONT = "'Lexend Giga','Space Grotesk','Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO_FONT = "ui-monospace,'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"

# HyDE-inspired wide-tracked uppercase animated section headers.
# Saturated cyberpunk lavender/orchid/peach/periwinkle stops maintain >=5.6:1 contrast
# on GitHub Dark (#0d1117) and >=3.0:1 (WCAG AA Large) on GitHub Light (#ffffff).
HEADERS = [
    {
        "file": "intro.svg",
        "slug": "intro",
        "title": "HEY, I'M IURII",
        "aria": "Hey, I'm Iurii",
        "width": 520,
        "letter_spacing": "4.4",
    },
    {
        "file": "beyond-code.svg",
        "slug": "beyond-code",
        "title": "WHEN I'M NOT SHIPPING CODE",
        "aria": "When I'm not shipping code",
        "width": 880,
        "letter_spacing": "4.0",
    },
]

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


def render_header(item: dict) -> str:
    slug = item["slug"]
    title = escape(item["title"])
    aria = escape(item["aria"])
    width = item["width"]
    letter_spacing = item["letter_spacing"]
    glint_w = 150
    glint_start = -glint_w - 16
    glint_end = width + 24
    period = 420
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="44" viewBox="0 0 {width} 44" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="text-{slug}" x1="-{period}" y1="0" x2="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="repeat">
      <stop offset="0%" stop-color="#9f75ee"/>
      <stop offset="25%" stop-color="#cb6ec2"/>
      <stop offset="50%" stop-color="#df7955"/>
      <stop offset="75%" stop-color="#5f88ee"/>
      <stop offset="100%" stop-color="#9f75ee"/>
      <animate attributeName="x1" from="-{period}" to="0" dur="7s" repeatCount="indefinite"/>
      <animate attributeName="x2" from="0" to="{period}" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="rule-base-{slug}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9f75ee" stop-opacity="0.62"/>
      <stop offset="45%" stop-color="#cb6ec2" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#7c869f" stop-opacity="0.14"/>
    </linearGradient>
    <linearGradient id="rule-glint-{slug}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9f75ee" stop-opacity="0"/>
      <stop offset="32%" stop-color="#caa6f7" stop-opacity="0.88"/>
      <stop offset="52%" stop-color="#faa178" stop-opacity="0.98"/>
      <stop offset="72%" stop-color="#89b4fa" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="#5f88ee" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="rule-clip-{slug}">
      <rect x="0" y="38" width="{width}" height="1.5" rx="0.75"/>
    </clipPath>
  </defs>
  <text x="0" y="27" fill="url(#text-{slug})" font-family="{DISPLAY_FONT}" font-size="21" font-weight="600" letter-spacing="{letter_spacing}">{title}</text>
  <rect x="0" y="38" width="{width}" height="1.5" rx="0.75" fill="url(#rule-base-{slug})"/>
  <g clip-path="url(#rule-clip-{slug})">
    <rect x="{glint_start}" y="38" width="{glint_w}" height="1.5" rx="0.75" fill="url(#rule-glint-{slug})">
      <animate attributeName="x" values="{glint_start};{glint_end};{glint_end}" keyTimes="0;0.66;1" calcMode="spline" keySplines="0.4 0 0.2 1;0 0 1 1" dur="5.2s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="0" y="37.75" width="28" height="2" rx="1" fill="#9f75ee">
    <animate attributeName="fill" values="#9f75ee;#cb6ec2;#df7955;#5f88ee;#9f75ee" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.65;1;0.65" dur="3.5s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


FETCH_SOFTWARE = [
    (
        "os",
        "CachyOS",
        "fill",
        '<path d="M12 3 4.2 19.5h4.3L12 11.8l3.5 7.7h4.3L12 3Z"/>',
    ),
    (
        "kernel",
        "7.3.9-2-cachyos",
        "stroke",
        '<circle cx="12" cy="12" r="3.4" stroke-width="1.8"/>'
        '<path d="M12 2.8v2.6M12 18.6v2.6M2.8 12h2.6M18.6 12h2.6M5.5 5.5l1.9 1.9M16.6 16.6l1.9 1.9M18.5 5.5l-1.9 1.9M7.4 16.6l-1.9 1.9" stroke-width="1.8" stroke-linecap="round"/>',
    ),
    (
        "wm",
        "Hyprland",
        "stroke",
        '<rect x="3.5" y="4" width="7.2" height="7" rx="1.4" stroke-width="1.8"/>'
        '<rect x="13.3" y="4" width="7.2" height="16" rx="1.4" stroke-width="1.8"/>'
        '<rect x="3.5" y="13" width="7.2" height="7" rx="1.4" stroke-width="1.8"/>',
    ),
    (
        "fetch",
        "pixfetch",
        "stroke",
        '<rect x="3" y="4.5" width="18" height="15" rx="2.5" stroke-width="1.8"/>'
        '<circle cx="8.5" cy="10" r="1.5" stroke-width="1.6"/>'
        '<path d="m4.5 17 4.5-4.2 3.2 3 2.8-2.6 4.5 3.8" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    (
        "term",
        "tern",
        "stroke",
        '<rect x="3" y="4.5" width="18" height="15" rx="2.5" stroke-width="1.8"/>'
        '<path d="m7.5 9.5 3 2.5-3 2.5M12.5 14.5h4" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    (
        "pkgs",
        "1703 (pacman)",
        "stroke",
        '<path d="m12 3 8 4.2v9.6L12 21l-8-4.2V7.2L12 3Z" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M12 12v9M12 12 4 7.2M12 12l8-4.8" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
]

FETCH_HARDWARE = [
    (
        "cpu",
        "AMD Ryzen 7 9800X3D",
        "stroke",
        '<rect x="6.5" y="6.5" width="11" height="11" rx="2" stroke-width="1.8"/>'
        '<rect x="10" y="10" width="4" height="4" rx="0.6" stroke-width="1.6"/>'
        '<path d="M9.5 3v3.5M14.5 3v3.5M9.5 17.5V21M14.5 17.5V21M3 9.5h3.5M3 14.5h3.5M17.5 9.5H21M17.5 14.5H21" stroke-width="1.7" stroke-linecap="round"/>',
    ),
    (
        "gpu",
        "GeForce RTX 5080",
        "stroke",
        '<rect x="3" y="6" width="18" height="12" rx="2" stroke-width="1.8"/>'
        '<circle cx="9.2" cy="12" r="2.7" stroke-width="1.7"/>'
        '<circle cx="16.2" cy="12" r="2.1" stroke-width="1.7"/>'
        '<path d="M6.5 18v2.2M10.5 18v2.2" stroke-width="1.7" stroke-linecap="round"/>',
    ),
    (
        "igpu",
        "Radeon 610M",
        "stroke",
        '<rect x="4" y="5.5" width="16" height="13" rx="2" stroke-width="1.8"/>'
        '<path d="M8.5 12h7M12 8.5v7" stroke-width="1.8" stroke-linecap="round"/>',
    ),
]

FETCH_BARS = [
    (
        "mem",
        40,
        "stroke",
        '<rect x="3" y="7" width="18" height="9" rx="1.6" stroke-width="1.8"/>'
        '<path d="M7.5 10.5v2.5M12 10.5v2.5M16.5 10.5v2.5M6 16v3M10 16v3M14 16v3M18 16v3" stroke-width="1.7" stroke-linecap="round"/>',
    ),
    (
        "disk",
        48,
        "stroke",
        '<rect x="4" y="4" width="16" height="16" rx="2.5" stroke-width="1.8"/>'
        '<path d="M4.5 14.5h15" stroke-width="1.7"/>'
        '<circle cx="16" cy="17.2" r="0.9" fill="#7aa2f7" stroke="none"/>',
    ),
]

FETCH_PALETTE = [
    ("#f38ba8", 411, "0.00s"),
    ("#a6da95", 439, "0.16s"),
    ("#eed49f", 467, "0.32s"),
    ("#8aadf4", 495, "0.48s"),
    ("#c6a0f6", 523, "0.64s"),
    ("#7dc4df", 551, "0.80s"),
]


def _render_fetch_icon(x: int, baseline_y: int, mode: str, paths: str) -> str:
    scale = 16.0 / 24.0
    top_y = baseline_y - 13.5
    if mode == "fill":
        attr = 'fill="#7aa2f7"'
    else:
        attr = 'fill="none" stroke="#7aa2f7"'
    return f'    <g transform="translate({x} {top_y:.1f}) scale({scale:.6f})" {attr}>{paths}</g>'


def _slanted_segment(x: float, y: float, w: float = 10.0, h: float = 8.0, skew: float = 2.0) -> str:
    pts = f"{x + skew:.1f},{y:.1f} {x + w + skew:.1f},{y:.1f} {x + w:.1f},{y + h:.1f} {x:.1f},{y + h:.1f}"
    return pts


def render_fetch() -> str:
    portrait_b64 = base64.b64encode(FETCH_PORTRAIT.read_bytes()).decode("ascii")
    rows_svg: list[str] = []
    extra_defs: list[str] = []

    sw_ys = [108, 135, 162, 189, 216, 243]
    for (label, value, mode, paths), y in zip(FETCH_SOFTWARE, sw_ys):
        rows_svg.append(_render_fetch_icon(404, y, mode, paths))
        rows_svg.append(
            f'    <text x="428" y="{y}" fill="#93c5fd" font-family="{MONO_FONT}" font-size="17" font-weight="600">{escape(label)}</text>'
        )
        rows_svg.append(
            f'    <text x="512" y="{y}" fill="#e6edf3" font-family="{MONO_FONT}" font-size="17" font-weight="400">{escape(value)}</text>'
        )

    hw_ys = [291, 318, 345]
    for (label, value, mode, paths), y in zip(FETCH_HARDWARE, hw_ys):
        rows_svg.append(_render_fetch_icon(404, y, mode, paths))
        rows_svg.append(
            f'    <text x="428" y="{y}" fill="#93c5fd" font-family="{MONO_FONT}" font-size="17" font-weight="600">{escape(label)}</text>'
        )
        rows_svg.append(
            f'    <text x="512" y="{y}" fill="#e6edf3" font-family="{MONO_FONT}" font-size="17" font-weight="400">{escape(value)}</text>'
        )

    bar_ys = [372, 399]
    for (label, pct, mode, paths), y in zip(FETCH_BARS, bar_ys):
        rows_svg.append(_render_fetch_icon(404, y, mode, paths))
        rows_svg.append(
            f'    <text x="428" y="{y}" fill="#93c5fd" font-family="{MONO_FONT}" font-size="17" font-weight="600">{escape(label)}</text>'
        )
        bar_y = y - 10.0
        for i in range(10):
            seg_x = 512.0 + i * 13.0
            seg_lo = i * 10
            seg_hi = (i + 1) * 10
            pts = _slanted_segment(seg_x, bar_y)
            if pct >= seg_hi:
                rows_svg.append(f'    <polygon points="{pts}" fill="#8aadf4"/>')
            elif pct <= seg_lo:
                rows_svg.append(f'    <polygon points="{pts}" fill="#343b52"/>')
            else:
                frac = (pct - seg_lo) / 10.0
                clip_id = f"bar-part-{label}-{i}"
                extra_defs.append(
                    f'    <clipPath id="{clip_id}"><rect x="{seg_x:.1f}" y="{bar_y:.1f}" width="{(10.0 + 2.0) * frac:.2f}" height="8.0"/></clipPath>'
                )
                rows_svg.append(f'    <polygon points="{pts}" fill="#343b52"/>')
                rows_svg.append(f'    <polygon points="{pts}" fill="#8aadf4" clip-path="url(#{clip_id})"/>')
        rows_svg.append(
            f'    <text x="652" y="{y}" fill="#e6edf3" font-family="{MONO_FONT}" font-size="17" font-weight="400">{pct}%</text>'
        )

    dots_svg = [
        f'  <circle cx="{cx}" cy="441" r="7" fill="{color}">'
        f'<animate attributeName="r" values="7;8.2;7;7" keyTimes="0;0.055;0.11;1" begin="{begin}" dur="7s" repeatCount="indefinite"/>'
        f"</circle>"
        for color, cx, begin in FETCH_PALETTE
    ]

    extra_defs_block = ("\n" + "\n".join(extra_defs)) if extra_defs else ""
    rows_block = "\n".join(rows_svg)
    dots_block = "\n".join(dots_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="496" viewBox="0 0 800 496" role="img" aria-label="pixfetch system card — CachyOS, Hyprland, Tern, AMD Ryzen 7 9800X3D, GeForce RTX 5080, Radeon 610M">
  <defs>
    <linearGradient id="fetch-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1b1f2d"/>
      <stop offset="100%" stop-color="#161925"/>
    </linearGradient>
    <linearGradient id="fetch-top-glint" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#9f75ee" stop-opacity="0"/>
      <stop offset="28%" stop-color="#9f75ee" stop-opacity="0.48"/>
      <stop offset="52%" stop-color="#cb6ec2" stop-opacity="0.55"/>
      <stop offset="76%" stop-color="#df7955" stop-opacity="0.50"/>
      <stop offset="100%" stop-color="#df7955" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="card-clip">
      <rect x="0.75" y="0.75" width="798.5" height="494.5" rx="16"/>
    </clipPath>
    <clipPath id="top-edge-clip">
      <rect x="16" y="0" width="768" height="2"/>
    </clipPath>
    <clipPath id="portrait-clip">
      <rect x="32" y="32" width="340" height="432" rx="10"/>
    </clipPath>{extra_defs_block}
  </defs>

  <g clip-path="url(#card-clip)">
    <rect x="0" y="0" width="800" height="496" fill="url(#fetch-bg)"/>
  </g>
  <rect x="0.75" y="0.75" width="798.5" height="494.5" rx="16" fill="none" stroke="#2f3549" stroke-width="1.5"/>

  <g clip-path="url(#top-edge-clip)">
    <rect x="-140" y="0" width="140" height="1.5" fill="url(#fetch-top-glint)">
      <animate attributeName="x" values="-140;800;800" keyTimes="0;0.333;1" calcMode="spline" keySplines="0.4 0 0.2 1;0 0 1 1" dur="9s" repeatCount="indefinite"/>
    </rect>
  </g>

  <g clip-path="url(#portrait-clip)">
    <image href="data:image/png;base64,{portrait_b64}" x="32" y="32" width="340" height="432" preserveAspectRatio="xMidYMid slice"/>
  </g>
  <rect x="32.5" y="32.5" width="339" height="431" rx="10" fill="none" stroke="#41465b" stroke-width="1"/>

  <text x="404" y="60" fill="#b4ceff" font-family="{MONO_FONT}" font-size="20" font-weight="700">q@owl</text>
  <rect x="474" y="44" width="9" height="18" rx="1.5" fill="#b49af5" opacity="0.8">
    <animate attributeName="opacity" values="0.28;0.85;0.28" dur="2.8s" repeatCount="indefinite"/>
  </rect>

  <line x1="404" y1="78" x2="768" y2="78" stroke="#3a4056" stroke-width="1"/>
  <line x1="404" y1="262" x2="768" y2="262" stroke="#3a4056" stroke-width="1"/>

  <g>
{rows_block}
  </g>

{dots_block}
</svg>
"""


def main() -> None:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    BUTTONS_DIR.mkdir(parents=True, exist_ok=True)
    HEADERS_DIR.mkdir(parents=True, exist_ok=True)
    for item in SKILLS:
        (SKILLS_DIR / item["file"]).write_text(render_skill(item), encoding="utf-8")
    for item in BUTTONS:
        (BUTTONS_DIR / item["file"]).write_text(render_button(item), encoding="utf-8")
    for item in HEADERS:
        (HEADERS_DIR / item["file"]).write_text(render_header(item), encoding="utf-8")
    if FETCH_PORTRAIT.exists():
        FETCH_OUT.write_text(render_fetch(), encoding="utf-8")
    print(f"Generated {len(SKILLS)} skill pills, {len(BUTTONS)} CTA buttons, {len(HEADERS)} animated headers, and fetch.svg.")


if __name__ == "__main__":
    main()
