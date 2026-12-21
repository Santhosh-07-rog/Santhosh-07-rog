"""Generate sleek dark-engineering SVG assets for Santhosh-07-rog's GitHub profile.

Pure Python standard library — zero external dependencies.
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = "-apple-system, 'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

# Sleek Dark Engineering palette
BG_OUTER = "#090e1a"
BG_CARD = "#0d1424"
BG_PANEL = "#111b2e"
BORDER = "#1e2d45"
BORDER_BRIGHT = "#2b4263"
TEXT_PRIMARY = "#f1f5f9"
TEXT_BODY = "#cbd5e1"
TEXT_MUTED = "#94a3b8"
TEXT_DIM = "#64748b"
CYAN = "#22d3ee"
SKY = "#38bdf8"
INDIGO = "#818cf8"
EMERALD = "#10b981"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def pill(
    x: float,
    y: float,
    label: str,
    *,
    bg: str = "#111f36",
    border: str = "#22344f",
    color: str = TEXT_BODY,
    font_size: int = 11,
    height: int = 24,
    pad_x: int = 10,
    mono: bool = True,
    dot_color: str | None = None,
) -> tuple[str, float]:
    """Return SVG markup for a pill badge and its total rendered width."""
    char_w = font_size * (0.61 if mono else 0.56)
    dot_extra = 12 if dot_color else 0
    width = round(pad_x * 2 + dot_extra + len(label) * char_w, 1)
    font = FONT_MONO if mono else FONT_SANS
    text_x = x + pad_x + dot_extra
    text_y = y + height / 2 + font_size * 0.35
    dot_svg = (
        f'<circle cx="{x + pad_x + 3.5:.1f}" cy="{y + height / 2:.1f}" r="3.2" fill="{dot_color}" />'
        if dot_color
        else ""
    )
    svg = (
        f'<g>'
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height}" rx="6" '
        f'fill="{bg}" stroke="{border}" stroke-width="1" />'
        f'{dot_svg}'
        f'<text x="{text_x:.1f}" y="{text_y:.1f}" font-family="{font}" '
        f'font-size="{font_size}" font-weight="500" fill="{color}">{esc(label)}</text>'
        f'</g>'
    )
    return svg, width


def pill_row(
    x: float,
    y: float,
    items: list[tuple[str, dict]],
    gap: float = 8,
) -> str:
    parts: list[str] = []
    cur = x
    for label, opts in items:
        markup, w = pill(cur, y, label, **opts)
        parts.append(markup)
        cur += w + gap
    return "\n  ".join(parts)


def make_hero() -> str:
    w, h = 880, 290
    focus_items = pill_row(
        40,
        228,
        [
            ("01 / EVAL HARNESSES", {"bg": "#0f1c2f", "border": "#1e3a52", "color": "#7dd3fc", "font_size": 10.5, "height": 25, "pad_x": 10}),
            ("02 / AI AGENTS", {"bg": "#0f1c2f", "border": "#1f3548", "color": "#6ee7b7", "font_size": 10.5, "height": 25, "pad_x": 10}),
            ("03 / FULL-STACK", {"bg": "#111b30", "border": "#2a3556", "color": "#c7d2fe", "font_size": 10.5, "height": 25, "pad_x": 10}),
        ],
        gap=8,
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Santhosh — AI/ML, LLM Systems &amp; Full-Stack Engineering">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090f1d" />
      <stop offset="55%" stop-color="#0d1526" />
      <stop offset="100%" stop-color="#0a1220" />
    </linearGradient>
    <radialGradient id="glowCyan" cx="18%" cy="15%" r="55%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glowEmerald" cx="88%" cy="82%" r="48%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.13" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="topRail" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.95" />
      <stop offset="45%" stop-color="{SKY}" stop-opacity="0.7" />
      <stop offset="75%" stop-color="{EMERALD}" stop-opacity="0.65" />
      <stop offset="100%" stop-color="{INDIGO}" stop-opacity="0.0" />
    </linearGradient>
    <linearGradient id="nameAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" />
      <stop offset="100%" stop-color="{EMERALD}" />
    </linearGradient>
    <linearGradient id="wireGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.35" />
      <stop offset="50%" stop-color="{SKY}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0.9" />
    </linearGradient>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.9" fill="#334155" opacity="0.45" />
    </pattern>
    <clipPath id="cardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" />
    </clipPath>
    <filter id="softGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <style>
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      @keyframes pulseRing {{
        0% {{ r: 4; opacity: 0.7; }}
        100% {{ r: 10; opacity: 0; }}
      }}
      @keyframes blinkCursor {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes dashFlow {{
        to {{ stroke-dashoffset: -28; }}
      }}
      .live-dot {{ animation: pulseDot 2.2s ease-in-out infinite; }}
      .live-ring {{ animation: pulseRing 2.2s ease-out infinite; }}
      .cursor {{ animation: blinkCursor 1.15s step-end infinite; }}
      .flow-line {{ stroke-dasharray: 5 9; animation: dashFlow 1.8s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="url(#bg)" />
    <rect width="{w}" height="{h}" fill="url(#dotGrid)" />
    <rect width="{w}" height="{h}" fill="url(#glowCyan)" />
    <rect width="{w}" height="{h}" fill="url(#glowEmerald)" />
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topRail)" />
    <!-- Subtle diagonal engineering contour -->
    <path d="M510 0 L590 0 L470 290 L390 290 Z" fill="#1e293b" opacity="0.16" />
  </g>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{BORDER}" stroke-width="1" />

  <!-- Left column: Identity -->
  <g>
    <!-- Live status pill -->
    <rect x="40" y="34" width="322" height="26" rx="13" fill="#0d1e2b" stroke="#1e4450" stroke-width="1" />
    <circle cx="55" cy="47" r="4" fill="{EMERALD}" opacity="0.3" class="live-ring" />
    <circle cx="55" cy="47" r="3.2" fill="{EMERALD}" class="live-dot" />
    <text x="66" y="51" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="#a7f3d0">BUILDING IN PUBLIC</text>
    <text x="206" y="51" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">·  @Santhosh-07-rog</text>

    <!-- Display Name -->
    <text x="40" y="122" font-family="{FONT_SANS}" font-size="54" font-weight="800" letter-spacing="-1.6" fill="{TEXT_PRIMARY}">Santhosh</text>
    <rect x="284" y="109" width="11" height="11" rx="2.5" fill="url(#nameAccent)" class="cursor" />

    <!-- Role subtitle -->
    <text x="40" y="156" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" letter-spacing="0.3" fill="{CYAN}">AI/ML  ·  LLM Systems  ·  Full-Stack Engineering</text>

    <!-- Tagline -->
    <text x="40" y="186" font-family="{FONT_SANS}" font-size="14.5" fill="{TEXT_BODY}">Building reliable AI systems, evaluation harnesses,</text>
    <text x="40" y="206" font-family="{FONT_SANS}" font-size="14.5" fill="{TEXT_MUTED}">and fast full-stack apps designed to ship.</text>

    <!-- Focus chips -->
    {focus_items}
  </g>

  <!-- Right column: Terminal + Evaluation Pipeline panel -->
  <g transform="translate(500, 34)">
    <rect width="340" height="222" rx="11" fill="#0a111f" stroke="{BORDER_BRIGHT}" stroke-width="1" />
    <!-- Top bar -->
    <path d="M11 0 H329 A11 11 0 0 1 340 11 V32 H0 V11 A11 11 0 0 1 11 0 Z" fill="#101a2c" />
    <line x1="0" y1="32" x2="340" y2="32" stroke="{BORDER}" stroke-width="1" />
    <circle cx="16" cy="16" r="4" fill="#334155" />
    <circle cx="30" cy="16" r="4" fill="#334155" />
    <circle cx="44" cy="16" r="4" fill="#334155" />
    <text x="64" y="20" font-family="{FONT_MONO}" font-size="10.5" fill="{TEXT_MUTED}">evalgate · pipeline.yaml</text>
    <rect x="278" y="8" width="48" height="16" rx="4" fill="#06281f" stroke="#10b981" stroke-opacity="0.45" stroke-width="0.8" />
    <text x="302" y="19.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{EMERALD}">LIVE</text>

    <!-- Pipeline node diagram -->
    <line x1="48" y1="74" x2="292" y2="74" stroke="url(#wireGrad)" stroke-width="1.5" opacity="0.55" />
    <line x1="48" y1="74" x2="292" y2="74" stroke="{CYAN}" stroke-width="1.8" class="flow-line" opacity="0.85" />

    <!-- Traveling signal pulse -->
    <circle r="3.5" cy="74" fill="{CYAN}" filter="url(#softGlow)">
      <animate attributeName="cx" values="48;292;48" dur="4.2s" repeatCount="indefinite" />
      <animate attributeName="fill" values="{CYAN};{SKY};{EMERALD};{CYAN}" dur="4.2s" repeatCount="indefinite" />
    </circle>

    <!-- Nodes -->
    <g>
      <rect x="18" y="57" width="60" height="34" rx="7" fill="#111d33" stroke="#2c4569" stroke-width="1" />
      <circle cx="48" cy="49" r="2.2" fill="{TEXT_DIM}" />
      <text x="48" y="77.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{TEXT_BODY}">CORPUS</text>

      <rect x="98" y="57" width="62" height="34" rx="7" fill="#102136" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1" />
      <circle cx="129" cy="49" r="2.2" fill="{CYAN}" />
      <text x="129" y="77.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="#a5f3fc">HYBRID</text>

      <rect x="180" y="57" width="60" height="34" rx="7" fill="#111f38" stroke="{SKY}" stroke-opacity="0.55" stroke-width="1" />
      <circle cx="210" cy="49" r="2.2" fill="{SKY}" />
      <text x="210" y="77.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="#bae6fd">SCORE</text>

      <rect x="260" y="57" width="62" height="34" rx="7" fill="#09261f" stroke="{EMERALD}" stroke-opacity="0.65" stroke-width="1" />
      <circle cx="291" cy="49" r="2.2" fill="{EMERALD}" />
      <text x="291" y="77.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="#6ee7b7">GATE</text>
    </g>

    <line x1="18" y1="108" x2="322" y2="108" stroke="{BORDER}" stroke-width="1" />

    <!-- Monospace terminal telemetry -->
    <text x="18" y="130" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_DIM}">$</text>
    <text x="31" y="130" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_PRIMARY}">evalgate gate --policy ci.yaml</text>

    <text x="18" y="155" font-family="{FONT_MONO}" font-size="10.8" fill="{CYAN}">▸</text>
    <text x="31" y="155" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_MUTED}">retriever</text>
    <text x="118" y="155" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_BODY}">bm25 + tfidf (rrf)</text>
    <text x="322" y="155" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{EMERALD}">OK</text>

    <text x="18" y="177" font-family="{FONT_MONO}" font-size="10.8" fill="{CYAN}">▸</text>
    <text x="31" y="177" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_MUTED}">checks</text>
    <text x="118" y="177" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_BODY}">citations + ground.</text>
    <text x="322" y="177" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{EMERALD}">PASS</text>

    <text x="18" y="199" font-family="{FONT_MONO}" font-size="10.8" fill="{CYAN}">▸</text>
    <text x="31" y="199" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_MUTED}">runtime</text>
    <text x="118" y="199" font-family="{FONT_MONO}" font-size="10.8" fill="{TEXT_BODY}">2 deps · py 3.11+</text>
    <text x="322" y="199" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" fill="{SKY}">SHIP</text>
  </g>
</svg>
'''


def make_section_header(index: str, title: str, right_tag: str) -> str:
    w, h = 880, 36
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
  <defs>
    <linearGradient id="rule" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.55" />
      <stop offset="50%" stop-color="{BORDER_BRIGHT}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{BORDER}" stop-opacity="0.25" />
    </linearGradient>
  </defs>
  <rect x="0" y="10" width="3" height="16" rx="1.5" fill="{CYAN}" />
  <text x="12" y="22.5" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{CYAN}">{esc(index)}</text>
  <text x="36" y="22.5" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.3" fill="{TEXT_DIM}">//</text>
  <text x="58" y="22.5" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.4" fill="{TEXT_PRIMARY}">{esc(title)}</text>
  <line x1="255" y1="18" x2="710" y2="18" stroke="url(#rule)" stroke-width="1" />
  <text x="876" y="22" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" font-weight="500" letter-spacing="0.8" fill="{TEXT_DIM}">{esc(right_tag)}</text>
</svg>
'''


def make_project_evalgate() -> str:
    w, h = 880, 194
    tags = pill_row(
        34,
        142,
        [
            ("BM25 / TF-IDF / RRF", {"bg": "#0f2136", "border": "#1e3a5f", "color": "#7dd3fc", "font_size": 10.5, "height": 24, "pad_x": 9}),
            ("Pydantic v2", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10.5, "height": 24, "pad_x": 9}),
            ("Ollama & OpenAI-compat", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10.5, "height": 24, "pad_x": 9}),
            ("GitHub Actions", {"bg": "#0c221d", "border": "#1a4538", "color": "#6ee7b7", "font_size": 10.5, "height": 24, "pad_x": 9}),
        ],
        gap=8,
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="evalgate — Flagship LLM &amp; RAG evaluation harness">
  <defs>
    <linearGradient id="evBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1526" />
      <stop offset="100%" stop-color="#0d1424" />
    </linearGradient>
    <linearGradient id="evRail" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{CYAN}" />
      <stop offset="100%" stop-color="{EMERALD}" />
    </linearGradient>
    <radialGradient id="evGlow" cx="92%" cy="15%" r="48%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.12" />
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="evClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" />
    </clipPath>
  </defs>

  <g clip-path="url(#evClip)">
    <rect width="{w}" height="{h}" fill="url(#evBg)" />
    <rect width="{w}" height="{h}" fill="url(#evGlow)" />
    <rect x="0" y="0" width="4.5" height="{h}" fill="url(#evRail)" />
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" fill="none" stroke="{BORDER_BRIGHT}" stroke-width="1" />

  <!-- Top eyebrow badges -->
  <rect x="34" y="24" width="84" height="21" rx="5" fill="#06281f" stroke="{EMERALD}" stroke-opacity="0.5" stroke-width="0.9" />
  <circle cx="45" cy="34.5" r="2.7" fill="{EMERALD}" />
  <text x="53" y="38" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" letter-spacing="0.7" fill="#6ee7b7">FLAGSHIP</text>

  <text x="130" y="38" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="0.6" fill="{TEXT_DIM}">PYTHON 3.11+  ·  MIT  ·  OPEN SOURCE</text>

  <!-- Title -->
  <text x="34" y="79" font-family="{FONT_SANS}" font-size="29" font-weight="800" letter-spacing="-0.6" fill="{TEXT_PRIMARY}">evalgate</text>
  <text x="172" y="77" font-family="{FONT_MONO}" font-size="11.5" fill="{CYAN}">↗ santhosh-07-rog.github.io/evalgate</text>

  <!-- Description -->
  <text x="34" y="106" font-family="{FONT_SANS}" font-size="13.5" fill="{TEXT_BODY}">Config-driven LLM &amp; RAG evaluation harness with retrieval metrics, groundedness checks,</text>
  <text x="34" y="125" font-family="{FONT_SANS}" font-size="13.5" fill="{TEXT_MUTED}">CI regression gates, and a zero-dependency interactive HTML leaderboard.</text>

  <!-- Tech pills -->
  {tags}

  <!-- Right mini metrics & stages card -->
  <g transform="translate(612, 24)">
    <rect width="242" height="146" rx="10" fill="#09101d" stroke="{BORDER}" stroke-width="1" />
    <text x="16" y="24" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" letter-spacing="0.8" fill="{TEXT_DIM}">HARNESS SNAPSHOT</text>
    <circle cx="222" cy="20" r="3" fill="{EMERALD}" />

    <line x1="16" y1="35" x2="226" y2="35" stroke="{BORDER}" stroke-width="0.9" />

    <!-- 2x2 mini stat tiles -->
    <g transform="translate(16, 46)">
      <rect width="100" height="40" rx="6" fill="#101b30" stroke="#1e2f4a" stroke-width="0.8" />
      <text x="10" y="18" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{CYAN}">2 suites</text>
      <text x="10" y="32" font-family="{FONT_MONO}" font-size="9.2" fill="{TEXT_DIM}">30 eval cases</text>

      <rect x="110" y="0" width="100" height="40" rx="6" fill="#101b30" stroke="#1e2f4a" stroke-width="0.8" />
      <text x="120" y="18" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{EMERALD}">2 deps</text>
      <text x="120" y="32" font-family="{FONT_MONO}" font-size="9.2" fill="{TEXT_DIM}">zero SDK bloat</text>
    </g>

    <!-- Checklist -->
    <text x="16" y="110" font-family="{FONT_MONO}" font-size="10" fill="{EMERALD}">✓</text>
    <text x="29" y="110" font-family="{FONT_MONO}" font-size="10" fill="{TEXT_BODY}">Recall@k · MRR · NDCG · CI</text>
    <text x="16" y="129" font-family="{FONT_MONO}" font-size="10" fill="{EMERALD}">✓</text>
    <text x="29" y="129" font-family="{FONT_MONO}" font-size="10" fill="{TEXT_BODY}">Static HTML leaderboard</text>
  </g>
</svg>
'''


def make_project_ai_assistant() -> str:
    w, h = 432, 224
    tags = pill_row(
        26,
        176,
        [
            ("FastAPI", {"bg": "#0f2136", "border": "#1f3c5c", "color": "#7dd3fc", "font_size": 10, "height": 23, "pad_x": 8}),
            ("LangChain", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10, "height": 23, "pad_x": 8}),
            ("Groq", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10, "height": 23, "pad_x": 8}),
            ("React", {"bg": "#0c221d", "border": "#1a4538", "color": "#6ee7b7", "font_size": 10, "height": 23, "pad_x": 8}),
            ("Vite", {"bg": "#161a31", "border": "#2c3461", "color": "#c7d2fe", "font_size": 10, "height": 23, "pad_x": 8}),
        ],
        gap=6,
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="ai-assistant — Full-stack real-time AI assistant">
  <defs>
    <linearGradient id="aiBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0c1526" />
      <stop offset="100%" stop-color="#0d1424" />
    </linearGradient>
    <linearGradient id="aiTop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" />
      <stop offset="100%" stop-color="{SKY}" stop-opacity="0.25" />
    </linearGradient>
    <clipPath id="aiClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" />
    </clipPath>
  </defs>

  <g clip-path="url(#aiClip)">
    <rect width="{w}" height="{h}" fill="url(#aiBg)" />
    <rect x="0" y="0" width="{w}" height="3" fill="url(#aiTop)" />
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" fill="none" stroke="{BORDER}" stroke-width="1" />

  <text x="26" y="34" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{CYAN}">FULL-STACK AI  ·  AGENT</text>
  <text x="406" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_DIM}">↗</text>

  <text x="26" y="66" font-family="{FONT_SANS}" font-size="23" font-weight="800" letter-spacing="-0.4" fill="{TEXT_PRIMARY}">ai-assistant</text>

  <text x="26" y="92" font-family="{FONT_SANS}" font-size="12.8" fill="{TEXT_BODY}">Real-time AI assistant with live Tavily web search,</text>
  <text x="26" y="110" font-family="{FONT_SANS}" font-size="12.8" fill="{TEXT_MUTED}">LangChain tool calling, Groq &amp; buffered memory.</text>

  <!-- Mini flow bar -->
  <g transform="translate(26, 126)">
    <rect width="380" height="36" rx="8" fill="#09101d" stroke="{BORDER}" stroke-width="0.9" />
    <text x="58" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{EMERALD}">React 19</text>
    <text x="114" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{TEXT_DIM}">→</text>
    <text x="182" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{SKY}">FastAPI / SSE</text>
    <text x="250" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" fill="{TEXT_DIM}">→</text>
    <text x="317" y="22" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{CYAN}">Groq + Tavily</text>
  </g>

  {tags}
</svg>
'''


def make_project_churn() -> str:
    w, h = 432, 224
    tags = pill_row(
        26,
        176,
        [
            ("scikit-learn", {"bg": "#151a31", "border": "#2b3662", "color": "#c7d2fe", "font_size": 10, "height": 23, "pad_x": 8}),
            ("pandas", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10, "height": 23, "pad_x": 8}),
            ("seaborn", {"bg": "#111b2e", "border": "#24354f", "color": TEXT_BODY, "font_size": 10, "height": 23, "pad_x": 8}),
            ("Jupyter", {"bg": "#1c1a2e", "border": "#363158", "color": "#ddd6fe", "font_size": 10, "height": 23, "pad_x": 8}),
        ],
        gap=6,
    )
    # Exact ROC-AUC figures documented in Churn-Prediction/model_comparison_summary.md
    bar_max = 175
    bars = [
        ("Random Forest", 0.97, f"{EMERALD}", "~0.97 AUC"),
        ("Logistic Reg.", 0.84, f"{SKY}", "~0.84 AUC"),
        ("Rule-Based", 0.72, "#64748b", "~0.72 AUC"),
    ]
    bar_svg_parts = []
    for idx, (label, val, color, readout) in enumerate(bars):
        by = 122 + idx * 17
        fill_w = round(bar_max * val, 1)
        bar_svg_parts.append(
            f'<text x="26" y="{by + 8.5}" font-family="{FONT_MONO}" font-size="9.8" fill="{TEXT_MUTED}">{label}</text>'
            f'<rect x="128" y="{by + 1}" width="{bar_max}" height="8" rx="4" fill="#172236" />'
            f'<rect x="128" y="{by + 1}" width="{fill_w}" height="8" rx="4" fill="{color}" />'
            f'<text x="406" y="{by + 8.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.6" font-weight="600" fill="{color if idx == 0 else TEXT_BODY}">{readout}</text>'
        )
    bar_svg = "\n  ".join(bar_svg_parts)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Churn-Prediction — Customer churn ML benchmark">
  <defs>
    <linearGradient id="chBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d1425" />
      <stop offset="100%" stop-color="#0e1326" />
    </linearGradient>
    <linearGradient id="chTop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{INDIGO}" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0.3" />
    </linearGradient>
    <clipPath id="chClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" />
    </clipPath>
  </defs>

  <g clip-path="url(#chClip)">
    <rect width="{w}" height="{h}" fill="url(#chBg)" />
    <rect x="0" y="0" width="{w}" height="3" fill="url(#chTop)" />
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" fill="none" stroke="{BORDER}" stroke-width="1" />

  <text x="26" y="34" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8" fill="{INDIGO}">ML PIPELINE  ·  BENCHMARK</text>
  <text x="406" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_DIM}">↗</text>

  <text x="26" y="66" font-family="{FONT_SANS}" font-size="23" font-weight="800" letter-spacing="-0.4" fill="{TEXT_PRIMARY}">Churn-Prediction</text>

  <text x="26" y="92" font-family="{FONT_SANS}" font-size="12.8" fill="{TEXT_BODY}">Customer churn study benchmarking 3 approaches</text>
  <text x="26" y="109" font-family="{FONT_SANS}" font-size="12.4" fill="{TEXT_MUTED}">with cross-validation, ROC curves &amp; feature ranking.</text>

  {bar_svg}

  {tags}
</svg>
'''


def make_stack() -> str:
    w, h = 880, 224
    columns = [
        (
            "01 · AI & LLM SYSTEMS",
            CYAN,
            [
                ("RAG Pipelines", "LLM Eval"),
                ("LangChain", "Groq LLM"),
                ("Tavily Search", "BM25 / RRF"),
            ],
            "#0f2136",
            "#1e3d5c",
            "#bae6fd",
        ),
        (
            "02 · ML & DATA SCIENCE",
            INDIGO,
            [
                ("Python", "scikit-learn"),
                ("pandas", "NumPy"),
                ("matplotlib", "seaborn"),
            ],
            "#141a32",
            "#2a3560",
            "#e0e7ff",
        ),
        (
            "03 · FULL-STACK & INFRA",
            EMERALD,
            [
                ("FastAPI", "Pydantic v2"),
                ("React", "Vite"),
                ("JavaScript", "GitHub Actions"),
            ],
            "#0b211c",
            "#1b4438",
            "#d1fae5",
        ),
    ]

    col_w = 266
    gap = 17
    start_x = 24
    col_svgs = []
    for i, (heading, accent, rows, pbg, pborder, pcolor) in enumerate(columns):
        cx = start_x + i * (col_w + gap)
        pills = []
        for r_idx, row_items in enumerate(rows):
            py = 76 + r_idx * 38
            px = cx + 18
            for item in row_items:
                markup, pw = pill(
                    px,
                    py,
                    item,
                    bg=pbg,
                    border=pborder,
                    color=pcolor,
                    font_size=10.8,
                    height=28,
                    pad_x=10,
                )
                pills.append(markup)
                px += pw + 8

        col_svgs.append(
            f'<rect x="{cx}" y="22" width="{col_w}" height="180" rx="10" fill="#09111f" stroke="{BORDER}" stroke-width="1" />'
            f'<circle cx="{cx + 22}" cy="46" r="3.5" fill="{accent}" />'
            f'<text x="{cx + 33}" y="50" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="0.8" fill="{TEXT_PRIMARY}">{esc(heading)}</text>'
            f'<line x1="{cx + 18}" y1="62" x2="{cx + col_w - 18}" y2="62" stroke="{BORDER}" stroke-width="0.9" />'
            + "".join(pills)
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Toolkit and Tech Stack">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" fill="{BG_CARD}" stroke="{BORDER}" stroke-width="1" />
  {"".join(col_svgs)}
</svg>
'''


def make_footer() -> str:
    w, h = 880, 62
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Santhosh-07-rog profile footer">
  <defs>
    <linearGradient id="footLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.0" />
      <stop offset="30%" stop-color="{CYAN}" stop-opacity="0.7" />
      <stop offset="70%" stop-color="{EMERALD}" stop-opacity="0.7" />
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0.0" />
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="11" fill="#0a111f" stroke="{BORDER}" stroke-width="1" />
  <rect x="0" y="{h - 2}" width="{w}" height="2" fill="url(#footLine)" />
  <text x="26" y="35" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{TEXT_PRIMARY}">Santhosh</text>
  <text x="90" y="35" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_DIM}">·  @Santhosh-07-rog</text>
  <circle cx="440" cy="31" r="2.5" fill="{CYAN}" opacity="0.65" />
  <text x="854" y="35" text-anchor="end" font-family="{FONT_MONO}" font-size="10.4" fill="{TEXT_DIM}">Self-hosted SVGs  ·  Zero third-party trackers</text>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "hero.svg": make_hero(),
        "sec-work.svg": make_section_header("01", "FEATURED WORK", "3 SELECTED REPOS"),
        "project-evalgate.svg": make_project_evalgate(),
        "project-ai-assistant.svg": make_project_ai_assistant(),
        "project-churn.svg": make_project_churn(),
        "sec-stack.svg": make_section_header("02", "TOOLKIT & STACK", "FROM PUBLIC REPOS"),
        "stack.svg": make_stack(),
        "sec-telemetry.svg": make_section_header("03", "LIVE TELEMETRY", "AUTO-SYNCED DAILY"),
        "footer.svg": make_footer(),
    }
    for name, content in outputs.items():
        path = ASSETS / name
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path} ({len(content)} bytes)")


if __name__ == "__main__":
    main()
