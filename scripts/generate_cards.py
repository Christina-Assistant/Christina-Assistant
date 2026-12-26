#!/usr/bin/env python3
"""Generate the project cards (assets/project-*.svg) used by the profile README."""

from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

PROJECTS = [
    {
        "file": "project-link.svg",
        "num": "01",
        "title": "PawLink · Link",
        "badge": "FLAGSHIP",
        "subtitle": "同城社交 × 宠物社区 App",
        "desc": "Go/Gin API · Flutter client · Rust photo pipeline — realtime chat, maps and media uploads.",
        "chips": ["Go · Gin", "Flutter", "Rust", "MySQL", "MinIO", "WebSocket"],
        "repo": "Christina-Assistant/Link",
        "monogram": "L",
        "a1": "#22d3ee",
        "a2": "#3b82f6",
    },
    {
        "file": "project-vesper.svg",
        "num": "02",
        "title": "Vesper",
        "badge": "AI RUNTIME",
        "subtitle": "自研 AI 推理运行时与训练流水线",
        "desc": "Rust/Candle runtime speaking OpenAI & Anthropic protocols, with LoRA training, RAG and tool calling.",
        "chips": ["Rust · Candle", "Axum", "Python", "PyTorch · LoRA", "MySQL"],
        "repo": "Christina-Assistant/Vesper",
        "monogram": "V",
        "a1": "#8b5cf6",
        "a2": "#ec4899",
    },
    {
        "file": "project-timer.svg",
        "num": "03",
        "title": "Multi-person Timer",
        "badge": "GO × FLUTTER",
        "subtitle": "多人同步专注计时器",
        "desc": "Server-authoritative shared focus timer — leaving is visible, and it costs.",
        "chips": ["Go", "Flutter", "WebSocket", "Server Time"],
        "repo": "Christina-Assistant/Multi-person-timer",
        "monogram": "T",
        "a1": "#10b981",
        "a2": "#06b6d4",
    },
    {
        "file": "project-tauri-chat.svg",
        "num": "04",
        "title": "Tauri Chat",
        "badge": "DESKTOP",
        "subtitle": "微信式桌面聊天应用原型",
        "desc": "WeChat-style desktop chat prototype — Tauri 2 (Rust) + React + Vite + MySQL.",
        "chips": ["Tauri 2", "Rust", "React", "Vite", "MySQL"],
        "repo": "Christina-Assistant/Tauri-Chat",
        "monogram": "C",
        "a1": "#f59e0b",
        "a2": "#ef4444",
    },
    {
        "file": "project-app-factory.svg",
        "num": "05",
        "title": "App Factory",
        "badge": "DEV TOOL",
        "subtitle": "本地应用工作台",
        "desc": "Local workspace for managing app projects, UI references and implementation workflows.",
        "chips": ["Rust · Axum", "React", "TypeScript", "Vite", "S3 · MinIO"],
        "repo": "Christina-Assistant/app-factory",
        "monogram": "AF",
        "a1": "#6366f1",
        "a2": "#0ea5e9",
    },
    {
        "file": "project-blog.svg",
        "num": "06",
        "title": "Nebula Blog",
        "badge": "BLOG",
        "subtitle": "个人博客系统",
        "desc": "Go/Gin blog backend with MySQL, Redis and MinIO-backed media storage.",
        "chips": ["Go · Gin", "MySQL", "Redis", "MinIO"],
        "repo": "Christina-Assistant/blog",
        "monogram": "B",
        "a1": "#f43f5e",
        "a2": "#a855f7",
    },
]

FONT = "'Segoe UI', 'Helvetica Neue', Arial, 'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', sans-serif"


def est_width(text: str, size: float) -> float:
    """Rough rendered text width in px (CJK = 1em, Latin ~0.58em)."""
    w = 0.0
    for ch in text:
        w += size * (1.0 if ord(ch) > 0x2E80 else 0.58)
    return w


def card(p: dict) -> str:
    a1, a2 = p["a1"], p["a2"]
    badge = p["badge"]
    badge_w = round(28 + est_width(badge, 12) * 1.12, 1)
    badge_x = round(960 - badge_w, 1)

    chips = []
    x = 142.0
    for chip in p["chips"]:
        w = round(24 + est_width(chip, 12.5) * 1.08, 1)
        chips.append(
            f'    <rect x="{x:.1f}" y="160" width="{w:.1f}" height="28" rx="9" fill="{a1}" fill-opacity="0.12" stroke="{a2}" stroke-opacity="0.45" stroke-width="1"/>\n'
            f'    <text x="{x + w / 2:.1f}" y="178.5" font-size="12.5" font-weight="600" fill="#e2e8f0" text-anchor="middle">{escape(chip)}</text>'
        )
        x += w + 9

    chips_svg = "\n".join(chips)
    mono_size = 28 if len(p["monogram"]) == 1 else 24

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="200" viewBox="0 0 1000 200" role="img" aria-label="{escape(p['title'])} — {escape(p['subtitle'])}">
  <title>{escape(p['title'])} — {escape(p['subtitle'])}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1026"/>
      <stop offset="1" stop-color="#060916"/>
    </linearGradient>
    <linearGradient id="border" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{a1}" stop-opacity="0.85"/>
      <stop offset="0.55" stop-color="{a2}" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#334155" stop-opacity="0.5"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{a1}"/>
      <stop offset="1" stop-color="{a2}"/>
    </linearGradient>
    <linearGradient id="num" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{a1}"/>
      <stop offset="1" stop-color="{a2}" stop-opacity="0.55"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{a2}" stop-opacity="0.28"/>
      <stop offset="1" stop-color="{a2}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="1" y="1" width="998" height="198" rx="20" fill="url(#bg)" stroke="url(#border)" stroke-width="1.5"/>
  <circle cx="900" cy="40" r="190" fill="url(#glow)">
    <animate attributeName="opacity" values="0.55;1;0.55" dur="6s" repeatCount="indefinite"/>
  </circle>

  <g font-family="{FONT}">
    <!-- index + divider -->
    <text x="42" y="124" font-size="58" font-weight="800" fill="url(#num)">{p['num']}</text>
    <line x1="122" y1="42" x2="122" y2="158" stroke="#1e293b" stroke-width="1.5"/>

    <!-- badge -->
    <rect x="{badge_x}" y="24" width="{badge_w}" height="26" rx="13" fill="{a1}" fill-opacity="0.14" stroke="{a1}" stroke-opacity="0.55" stroke-width="1"/>
    <text x="{badge_x + badge_w / 2:.1f}" y="41.5" font-size="12" font-weight="700" letter-spacing="1.5" fill="{a1}" text-anchor="middle">{escape(badge)}</text>

    <!-- monogram -->
    <rect x="884" y="64" width="76" height="76" rx="20" fill="url(#accent)" opacity="0.92"/>
    <text x="922" y="{64 + 38 + mono_size * 0.35:.1f}" font-size="{mono_size}" font-weight="800" fill="#ffffff" text-anchor="middle">{escape(p['monogram'])}</text>

    <!-- copy -->
    <text x="142" y="80" font-size="32" font-weight="800" fill="#f8fafc">{escape(p['title'])}</text>
    <text x="142" y="112" font-size="17" font-weight="500" fill="#94a3b8">{escape(p['subtitle'])}</text>
    <text x="142" y="144" font-size="14.5" fill="#cbd5e1">{escape(p['desc'])}</text>

    <!-- chips -->
{chips_svg}

    <!-- repo path -->
    <text x="960" y="180" font-size="12" fill="#64748b" text-anchor="end" font-family="Consolas, 'Cascadia Code', monospace">github.com/{escape(p['repo'])}</text>
  </g>
</svg>
'''


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PROJECTS:
        path = OUT / p["file"]
        path.write_text(card(p), encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
