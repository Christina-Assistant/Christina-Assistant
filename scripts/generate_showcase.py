#!/usr/bin/env python3
"""Generate the custom SVG showcase used by the profile README.

- assets/tech-galaxy.svg : animated orbital map of the tech stack
- assets/terminal.svg    : animated terminal window (`cat stack.json`)
"""

from math import cos, radians, sin
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "'Segoe UI', 'Helvetica Neue', Arial, 'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', sans-serif"
MONO = "Consolas, 'Cascadia Code', 'JetBrains Mono', 'SFMono-Regular', Menlo, monospace"


def est_width(text: str, size: float) -> float:
    return sum(size * (1.0 if ord(ch) > 0x2E80 else 0.58) for ch in text)


# --------------------------------------------------------------------------- #
# 1. tech galaxy
# --------------------------------------------------------------------------- #

CX, CY = 500, 295
RINGS = [
    # rx, ry, duration (s), points (x,y) for a tiny decorative satellite, stroke
    {"rx": 130, "ry": 50, "dur": 16, "stroke": "#38bdf8", "dot": "#7dd3fc"},
    {"rx": 235, "ry": 92, "dur": 24, "stroke": "#a78bfa", "dot": "#c4b5fd"},
    {"rx": 340, "ry": 134, "dur": 34, "stroke": "#f472b6", "dot": "#f9a8d4"},
]

PLANETS = [
    # name, color, ring index, start offset (fraction of orbit), direction (+1 / -1)
    ("Flutter", "#54C5F8", 0, 0.00, 1),
    ("Go", "#00ADD8", 0, 0.25, 1),
    ("Dart", "#2563EB", 0, 0.50, 1),
    ("Rust", "#F97316", 0, 0.75, 1),
    ("Python", "#FACC15", 1, 0.00, -1),
    ("TypeScript", "#6366F1", 1, 0.20, -1),
    ("React", "#22D3EE", 1, 0.40, -1),
    ("Redis", "#EF4444", 1, 0.60, -1),
    ("MySQL", "#F29111", 1, 0.80, -1),
    ("Docker", "#2496ED", 2, 0.00, 1),
    ("Linux", "#FCC624", 2, 0.25, 1),
    ("MinIO", "#EC4899", 2, 0.50, 1),
    ("WebSocket", "#10B981", 2, 0.75, 1),
]


def ellipse_path(cx: float, cy: float, rx: float, ry: float, direction: int) -> str:
    sweep = 1 if direction > 0 else 0
    return (
        f"M {cx + rx} {cy} "
        f"A {rx} {ry} 0 1 {sweep} {cx - rx} {cy} "
        f"A {rx} {ry} 0 1 {sweep} {cx + rx} {cy}"
    )


def tech_galaxy() -> str:
    orbits = []
    for i, ring in enumerate(RINGS):
        path = ellipse_path(CX, CY, ring["rx"], ring["ry"], 1)
        orbits.append(
            f'    <path id="orbit-{i}" d="{path}" fill="none" stroke="{ring["stroke"]}" '
            f'stroke-opacity="0.32" stroke-width="1.4" stroke-dasharray="5 9">\n'
            f'      <animate attributeName="stroke-dashoffset" from="0" to="-140" dur="{8 + i * 3}s" repeatCount="indefinite"/>\n'
            f"    </path>"
        )

    # a few static sparks drifting on each orbit for depth
    sparks = []
    for i, ring in enumerate(RINGS):
        for angle, r in ((35, 1.6), (140, 1.2), (255, 1.8), (315, 1.1)):
            a = radians(angle)
            x = CX + ring["rx"] * cos(a)
            y = CY + ring["ry"] * sin(a)
            sparks.append(
                f'    <circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ring["dot"]}" opacity="0.55">'
                f'<animate attributeName="opacity" values="0.2;0.85;0.2" dur="{2.8 + r}s" repeatCount="indefinite"/>'
                f"</circle>"
            )

    nodes = []
    for name, color, ring_idx, offset, direction in PLANETS:
        ring = RINGS[ring_idx]
        path = ellipse_path(CX, CY, ring["rx"], ring["ry"], direction)
        dur = ring["dur"]
        begin = f"-{offset * dur:.2f}s"
        pill_w = round(22 + est_width(name, 13) * 1.05, 1)
        nodes.append(
            f'''    <g>
      <animateMotion dur="{dur}s" begin="{begin}" repeatCount="indefinite" path="{path}"/>
      <circle r="13" fill="{color}" opacity="0.22"/>
      <circle r="7" fill="{color}"/>
      <circle r="2.4" fill="#ffffff" opacity="0.9"/>
      <rect x="15" y="-13" width="{pill_w}" height="26" rx="13" fill="#0b1026" fill-opacity="0.9" stroke="{color}" stroke-opacity="0.55" stroke-width="1"/>
      <text x="{15 + pill_w / 2:.1f}" y="4.5" font-size="13" font-weight="600" fill="#e2e8f0" text-anchor="middle" font-family="{SANS}">{escape(name)}</text>
    </g>'''
        )
    nodes_svg = "\n".join(nodes)
    orbits_svg = "\n".join(orbits)
    sparks_svg = "\n".join(sparks)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="520" viewBox="0 0 1000 520" role="img" aria-label="Tech arsenal orbit map">
  <title>Tech arsenal — orbiting stack</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#050816"/>
      <stop offset="0.55" stop-color="#0a1030"/>
      <stop offset="1" stop-color="#060818"/>
    </linearGradient>
    <linearGradient id="core" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#22d3ee"/>
      <stop offset="0.5" stop-color="#818cf8"/>
      <stop offset="1" stop-color="#f472b6"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#67e8f9"/>
      <stop offset="1" stop-color="#c084fc"/>
    </linearGradient>
    <pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 44 0 L 0 0 0 44" fill="none" stroke="#93c5fd" stroke-opacity="0.07" stroke-width="1"/>
    </pattern>
    <radialGradient id="gridFade" cx="0.5" cy="0.55" r="0.7">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="gridMask"><rect width="1000" height="520" fill="url(#gridFade)"/></mask>
    <radialGradient id="vignette" cx="0.5" cy="0.55" r="0.75">
      <stop offset="0.5" stop-color="#000000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.65"/>
    </radialGradient>
    <radialGradient id="coreGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#818cf8" stop-opacity="0.55"/>
      <stop offset="0.55" stop-color="#22d3ee" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <filter id="blob" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="70"/>
    </filter>
    <filter id="softGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>

  <rect width="1000" height="520" fill="url(#bg)"/>
  <rect width="1000" height="520" fill="url(#grid)" mask="url(#gridMask)"/>
  <g filter="url(#blob)">
    <circle cx="140" cy="110" r="130" fill="#0891b2" opacity="0.42">
      <animate attributeName="cx" values="140;210;140" dur="16s" repeatCount="indefinite"/>
    </circle>
    <circle cx="870" cy="120" r="150" fill="#7c3aed" opacity="0.45">
      <animate attributeName="cx" values="870;800;870" dur="19s" repeatCount="indefinite"/>
    </circle>
    <circle cx="540" cy="520" r="150" fill="#db2777" opacity="0.28">
      <animate attributeName="cx" values="540;620;540" dur="21s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- header -->
  <g font-family="{SANS}">
    <text x="36" y="52" font-size="22" font-weight="800" letter-spacing="4" fill="url(#titleGrad)">TECH ARSENAL</text>
    <text x="36" y="76" font-size="13" fill="#94a3b8">技术星图 · 每个节点都在真实项目里跑过</text>
    <text x="964" y="52" font-size="12" letter-spacing="3" fill="#64748b" text-anchor="end" font-family="{MONO}">v2026.12</text>
  </g>

  <!-- corner brackets -->
  <g stroke="#22d3ee" stroke-opacity="0.45" stroke-width="2" fill="none">
    <path d="M22 52 V22 H52"/>
    <path d="M978 52 V22 H948"/>
    <path d="M22 468 V498 H52"/>
    <path d="M978 468 V498 H948"/>
  </g>

  <!-- orbits -->
{orbits_svg}
{sparks_svg}

  <!-- core -->
  <g>
    <circle cx="{CX}" cy="{CY}" r="120" fill="url(#coreGlow)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{CX}" cy="{CY}" r="48" fill="none" stroke="#38bdf8" stroke-width="1.5" opacity="0.5">
      <animate attributeName="r" values="48;92" dur="3.2s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.55;0" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{CX}" cy="{CY}" r="48" fill="none" stroke="#a78bfa" stroke-width="1.5" opacity="0.5">
      <animate attributeName="r" values="48;92" dur="3.2s" begin="1.6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.55;0" dur="3.2s" begin="1.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{CX}" cy="{CY}" r="48" fill="#818cf8" opacity="0.5" filter="url(#softGlow)"/>
    <circle cx="{CX}" cy="{CY}" r="42" fill="url(#core)" stroke="#e0f2fe" stroke-opacity="0.35" stroke-width="1.5"/>
    <text x="{CX}" y="{CY + 11}" font-size="30" font-weight="800" fill="#ffffff" text-anchor="middle" font-family="{SANS}">CA</text>
  </g>

  <!-- planets -->
  <g>
{nodes_svg}
  </g>

  <!-- footer legend -->
  <g font-family="{MONO}" font-size="11.5" fill="#64748b" letter-spacing="1.5">
    <text x="36" y="486">INNER · LANGUAGES</text>
    <text x="500" y="486" text-anchor="middle">MIDDLE · APPS &amp; DATA</text>
    <text x="964" y="486" text-anchor="end">OUTER · INFRA &amp; PROTOCOL</text>
  </g>

  <rect width="1000" height="520" fill="url(#vignette)" pointer-events="none"/>
</svg>
'''


# --------------------------------------------------------------------------- #
# 2. terminal window
# --------------------------------------------------------------------------- #

TERMINAL_LINES = [
    # (segments: [(text, color)], blank after?)
    [("$ ", "#34d399"), ("whoami", "#f8fafc")],
    [("→ christina-assistant  ", "#7dd3fc"), ("// 独立全栈开发者 · 把想法做成能跑的产品", "#94a3b8")],
    [],
    [("$ ", "#34d399"), ("cat stack.json", "#f8fafc")],
    [("{", "#64748b")],
    [
        ('  "languages"', "#7dd3fc"),
        (": [", "#64748b"),
        ('"Dart"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Go"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Rust"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Python"', "#fbbf24"),
        (", ", "#64748b"),
        ('"TypeScript"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Java"', "#fbbf24"),
        ("],", "#64748b"),
    ],
    [
        ('  "backend"  ', "#7dd3fc"),
        (": [", "#64748b"),
        ('"Gin"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Axum"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Candle"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Tauri 2"', "#fbbf24"),
        (", ", "#64748b"),
        ('"GORM"', "#fbbf24"),
        ("],", "#64748b"),
    ],
    [
        ('  "data"     ', "#7dd3fc"),
        (": [", "#64748b"),
        ('"MySQL"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Redis"', "#fbbf24"),
        (", ", "#64748b"),
        ('"MinIO"', "#fbbf24"),
        (", ", "#64748b"),
        ('"WebSocket"', "#fbbf24"),
        ("],", "#64748b"),
    ],
    [
        ('  "ai"       ', "#7dd3fc"),
        (": [", "#64748b"),
        ('"PyTorch"', "#fbbf24"),
        (", ", "#64748b"),
        ('"LoRA"', "#fbbf24"),
        (", ", "#64748b"),
        ('"RAG"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Tool Calling"', "#fbbf24"),
        ("],", "#64748b"),
    ],
    [
        ('  "shipping" ', "#7dd3fc"),
        (": [", "#64748b"),
        ('"Docker"', "#fbbf24"),
        (", ", "#64748b"),
        ('"Linux"', "#fbbf24"),
        (", ", "#64748b"),
        ('"GitHub Actions"', "#fbbf24"),
        (", ", "#64748b"),
        ('"真机验证"', "#fbbf24"),
        ("]", "#64748b"),
    ],
    [("}", "#64748b")],
    [],
    [("$ ", "#34d399")],
]


def terminal() -> str:
    width, height = 1000, 430
    left, top = 32, 86
    line_h = 25.5
    total_cycle = 15.0
    step_delay = 0.42

    lines_svg = []
    for i, segments in enumerate(TERMINAL_LINES):
        y = top + i * line_h
        begin = f"{i * step_delay:.2f}s"
        spans = "".join(
            f'<tspan fill="{color}">{escape(text)}</tspan>' for text, color in segments
        )
        lines_svg.append(
            f'    <text x="{left}" y="{y:.1f}" opacity="0" xml:space="preserve">'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.02;0.93;0.97;1" '
            f'dur="{total_cycle}s" begin="{begin}" repeatCount="indefinite"/>{spans}</text>'
        )

    # blinking cursor after the final prompt
    last_y = top + (len(TERMINAL_LINES) - 1) * line_h
    cur_begin = f"{(len(TERMINAL_LINES) - 1) * step_delay:.2f}s"
    lines_svg.append(
        f'    <g opacity="0">'
        f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.02;0.93;0.97;1" dur="{total_cycle}s" begin="{cur_begin}" repeatCount="indefinite"/>'
        f'<rect x="{left + 18}" y="{last_y - 15:.1f}" width="9" height="18" rx="1.5" fill="#34d399">'
        f'<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.45;0.5;0.95;1" dur="1.1s" repeatCount="indefinite"/>'
        f"</rect></g>"
    )
    lines_joined = "\n".join(lines_svg)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Terminal — cat stack.json">
  <title>christina@dev — zsh — cat stack.json</title>
  <defs>
    <linearGradient id="win" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1026"/>
      <stop offset="1" stop-color="#060916"/>
    </linearGradient>
    <linearGradient id="border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#22d3ee" stop-opacity="0.8"/>
      <stop offset="0.5" stop-color="#818cf8" stop-opacity="0.4"/>
      <stop offset="1" stop-color="#f472b6" stop-opacity="0.55"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#22d3ee" stop-opacity="0.18"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="winClip"><rect x="1.5" y="1.5" width="{width - 3}" height="{height - 3}" rx="18.5"/></clipPath>
  </defs>

  <rect x="1.5" y="1.5" width="{width - 3}" height="{height - 3}" rx="18.5" fill="url(#win)"/>
  <g clip-path="url(#winClip)">
    <circle cx="920" cy="10" r="180" fill="url(#glow)"/>
    <rect x="0" y="0" width="{width}" height="42" fill="#ffffff" fill-opacity="0.035"/>
    <line x1="0" y1="42" x2="{width}" y2="42" stroke="#1e293b" stroke-width="1"/>
  </g>
  <rect x="1.5" y="1.5" width="{width - 3}" height="{height - 3}" rx="18.5" fill="none" stroke="url(#border)" stroke-width="1.5"/>

  <!-- title bar -->
  <g>
    <circle cx="28" cy="21" r="6" fill="#ff5f57"/>
    <circle cx="48" cy="21" r="6" fill="#febc2e"/>
    <circle cx="68" cy="21" r="6" fill="#28c840"/>
    <text x="{width / 2}" y="26" font-size="13" fill="#64748b" text-anchor="middle" font-family="{MONO}">christina@dev — ~/stack — zsh</text>
    <text x="{width - 26}" y="26" font-size="11.5" fill="#334155" text-anchor="end" font-family="{MONO}">80×24</text>
  </g>

  <!-- terminal text -->
  <g font-family="{MONO}" font-size="15.5" xml:space="preserve">
{lines_joined}
  </g>
</svg>
'''


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, content in (("tech-galaxy.svg", tech_galaxy()), ("terminal.svg", terminal())):
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()
