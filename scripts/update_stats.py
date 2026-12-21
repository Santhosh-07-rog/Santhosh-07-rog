"""Fetch live GitHub telemetry for Santhosh-07-rog and render assets/stats.svg.

Pure Python standard library — safe to run directly in GitHub Actions with zero pip installs.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_PROFILE_USER", "Santhosh-07-rog")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "stats.svg"

FONT_SANS = "-apple-system, 'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

BG_CARD = "#0d1424"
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

LANG_COLORS = {
    "Python": "#22d3ee",
    "JavaScript": "#f59e0b",
    "TypeScript": "#38bdf8",
    "Jupyter Notebook": "#818cf8",
    "HTML": "#fb7185",
    "CSS": "#a78bfa",
    "Shell": "#10b981",
}

REPO_BADGES = {
    "evalgate": ("FLAGSHIP", "#06281f", "#1a4538", "#6ee7b7"),
    "ai-assistant": ("AI APP", "#0f2136", "#1e3d5c", "#7dd3fc"),
    "Churn-Prediction": ("ML STUDY", "#141a32", "#2a3560", "#c7d2fe"),
}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def gh_get(url: str) -> object:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_snapshot() -> dict:
    user = gh_get(f"https://api.github.com/users/{USERNAME}")
    repos = gh_get(f"https://api.github.com/users/{USERNAME}/repos?type=owner&per_page=100&sort=pushed")

    own_public = [r for r in repos if not r.get("private") and not r.get("fork")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_public)
    total_forks = sum(int(r.get("forks_count", 0)) for r in own_public)
    followers = int(user.get("followers", 0))

    created_raw = user.get("created_at", "")
    active_since = created_raw[:7] if len(created_raw) >= 7 else "—"
    if len(created_raw) >= 7:
        try:
            d = dt.datetime.strptime(created_raw[:10], "%Y-%m-%d")
            active_since = d.strftime("%b %Y")
        except ValueError:
            pass

    lang_bytes: dict[str, int] = {}
    notebook_repos = 0
    for repo in own_public:
        if repo.get("language") == "Jupyter Notebook":
            notebook_repos += 1
        lang_url = repo.get("languages_url")
        if not lang_url:
            continue
        try:
            langs = gh_get(lang_url)
        except urllib.error.URLError:
            continue
        for lang, count in langs.items():
            # Exclude .ipynb JSON payloads from code-byte percentages so real source code stays readable.
            if lang == "Jupyter Notebook":
                continue
            lang_bytes[lang] = lang_bytes.get(lang, 0) + int(count)

    # Order recent repos (exclude profile README repo from top slots if enough project repos exist)
    project_repos = [r for r in own_public if r.get("name", "").lower() != USERNAME.lower()]
    if len(project_repos) >= 4:
        recent_source = project_repos
    else:
        recent_source = own_public
    recent_source = sorted(recent_source, key=lambda r: r.get("pushed_at", ""), reverse=True)[:4]

    recent = []
    for r in recent_source:
        pushed = (r.get("pushed_at") or "")[:10]
        recent.append(
            {
                "name": r.get("name", ""),
                "language": r.get("language") or "Markdown",
                "pushed": pushed or "—",
                "stars": int(r.get("stargazers_count", 0)),
            }
        )

    synced = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d UTC")
    return {
        "public_repos": len(own_public),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "followers": followers,
        "active_since": active_since,
        "lang_bytes": lang_bytes,
        "notebook_repos": notebook_repos,
        "recent": recent,
        "synced": synced,
    }


def render_stats_svg(data: dict) -> str:
    w, h = 880, 224
    lang_bytes: dict[str, int] = data["lang_bytes"]
    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)

    # Group tiny languages beyond top 4 into "Other"
    if len(sorted_langs) > 4:
        top_langs = sorted_langs[:3]
        other_sum = sum(v for _, v in sorted_langs[3:])
        top_langs.append(("Other", other_sum))
    else:
        top_langs = sorted_langs

    # Build stacked bar segments (x=42..392, total width=350)
    bar_x, bar_y, bar_w, bar_h = 42, 92, 354, 12
    bar_segments = []
    cur_x = bar_x
    for idx, (lang, count) in enumerate(top_langs):
        seg_w = (count / total_bytes) * bar_w
        if idx == len(top_langs) - 1:
            seg_w = (bar_x + bar_w) - cur_x
        color = LANG_COLORS.get(lang, "#64748b")
        bar_segments.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(seg_w, 1.5):.1f}" height="{bar_h}" fill="{color}" />'
        )
        cur_x += seg_w

    # Build language legend (2x2 grid with comfortable column gutter)
    legend_parts = []
    for idx, (lang, count) in enumerate(top_langs):
        col = idx % 2
        row = idx // 2
        lx = 42 + col * 188
        ly = 126 + row * 24
        pct = count * 100.0 / total_bytes
        color = LANG_COLORS.get(lang, "#64748b")
        legend_parts.append(
            f'<circle cx="{lx + 4}" cy="{ly - 3.5}" r="3.8" fill="{color}" />'
            f'<text x="{lx + 15}" y="{ly}" font-family="{FONT_MONO}" font-size="11" fill="{TEXT_BODY}">{esc(lang)}</text>'
            f'<text x="{lx + 162}" y="{ly}" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{TEXT_PRIMARY}">{pct:.1f}%</text>'
        )

    # Bottom KPI chips inside left panel (avoid shouting zero vanity metrics; auto-show once >= 1)
    kpis: list[tuple[str, str]] = [
        ("REPOS", str(data["public_repos"])),
        ("SINCE", str(data["active_since"])),
    ]
    if data["total_stars"] > 0:
        kpis.append(("STARS", str(data["total_stars"])))
    elif data["notebook_repos"] > 0:
        kpis.append(("NOTEBOOKS", str(data["notebook_repos"])))
    if data["followers"] > 0:
        kpis.append(("FOLLOWERS", str(data["followers"])))
    kpis = kpis[:3]

    kpi_parts = []
    kw = 110
    kgap = 12
    for idx, (label, val) in enumerate(kpis):
        kx = 42 + idx * (kw + kgap)
        kpi_parts.append(
            f'<rect x="{kx}" y="166" width="{kw}" height="38" rx="7" fill="#0d1729" stroke="{BORDER}" stroke-width="0.9" />'
            f'<text x="{kx + 11}" y="181" font-family="{FONT_MONO}" font-size="8.8" font-weight="600" letter-spacing="0.6" fill="{TEXT_DIM}">{esc(label)}</text>'
            f'<text x="{kx + 11}" y="197" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{CYAN if idx == 0 else TEXT_PRIMARY}">{esc(val)}</text>'
        )

    # Right panel: recent public repos
    recent_parts = []
    for idx, repo in enumerate(data["recent"]):
        ry = 76 + idx * 32
        rname = repo["name"]
        rlang = repo["language"]
        rpushed = repo["pushed"]
        lcolor = LANG_COLORS.get(rlang, "#94a3b8")

        badge_info = REPO_BADGES.get(rname)
        if not badge_info and rname.lower() == USERNAME.lower():
            badge_info = ("PROFILE", "#0f1e2e", "#203d55", "#93c5fd")

        badge_svg = ""
        if badge_info:
            blabel, bbg, bborder, bcolor = badge_info
            bw = round(12 + len(blabel) * 5.9, 1)
            bx = 738 - bw
            badge_svg = (
                f'<rect x="{bx:.1f}" y="{ry - 9.5}" width="{bw:.1f}" height="18" rx="4" '
                f'fill="{bbg}" stroke="{bborder}" stroke-width="0.8" />'
                f'<text x="{bx + bw / 2:.1f}" y="{ry + 2.8}" text-anchor="middle" '
                f'font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.5" fill="{bcolor}">{esc(blabel)}</text>'
            )

        row_bg = (
            f'<rect x="444" y="{ry - 14}" width="406" height="27" rx="6" fill="#0e192b" />'
            if idx % 2 == 0
            else ""
        )
        recent_parts.append(
            f'{row_bg}'
            f'<circle cx="458" cy="{ry - 0.5}" r="3.6" fill="{lcolor}" />'
            f'<text x="470" y="{ry + 3.5}" font-family="{FONT_MONO}" font-size="11.3" font-weight="600" fill="{TEXT_PRIMARY}">{esc(rname)}</text>'
            f'{badge_svg}'
            f'<text x="838" y="{ry + 3.5}" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" fill="{TEXT_DIM}">{esc(rpushed)}</text>'
        )

    nb_note = (
        f"Excl. .ipynb JSON · {data['notebook_repos']} notebook repo"
        if data["notebook_repos"] == 1
        else (f"Excl. .ipynb JSON · {data['notebook_repos']} notebook repos" if data["notebook_repos"] > 1 else "By source bytes")
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Live GitHub telemetry for {esc(USERNAME)}">
  <defs>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" />
    </clipPath>
    <linearGradient id="statsTop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.7" />
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{INDIGO}" stop-opacity="0.15" />
    </linearGradient>
    <clipPath id="statsCardClip">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" />
    </clipPath>
  </defs>

  <g clip-path="url(#statsCardClip)">
    <rect width="{w}" height="{h}" fill="{BG_CARD}" />
    <rect x="0" y="0" width="{w}" height="2" fill="url(#statsTop)" />
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13" fill="none" stroke="{BORDER}" stroke-width="1" />

  <!-- Panel headers -->
  <text x="42" y="34" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.9" fill="{TEXT_PRIMARY}">SOURCE CODE MIX</text>
  <text x="396" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{TEXT_DIM}">{esc(nb_note)}</text>

  <line x1="42" y1="46" x2="396" y2="46" stroke="{BORDER}" stroke-width="0.9" />
  <text x="42" y="76" font-family="{FONT_SANS}" font-size="12" fill="{TEXT_MUTED}">Language share across owned public repositories</text>

  <!-- Stacked bar -->
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="6" fill="#172236" />
  <g clip-path="url(#barClip)">
    {"".join(bar_segments)}
  </g>

  <!-- Legend -->
  {"".join(legend_parts)}

  <!-- KPI strip -->
  {"".join(kpi_parts)}

  <!-- Center divider -->
  <line x1="420" y1="22" x2="420" y2="202" stroke="{BORDER}" stroke-width="1" />

  <!-- Right panel: Recent public repos -->
  <circle cx="450" cy="30.5" r="3.2" fill="{EMERALD}" />
  <text x="460" y="34" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.9" fill="{TEXT_PRIMARY}">RECENT PUBLIC ACTIVITY</text>
  <text x="838" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{TEXT_DIM}">{esc(data['synced'])}</text>
  <line x1="444" y1="46" x2="850" y2="46" stroke="{BORDER}" stroke-width="0.9" />

  {"".join(recent_parts)}

  <text x="838" y="203" text-anchor="end" font-family="{FONT_MONO}" font-size="9.4" fill="{TEXT_DIM}">Synced via GitHub Actions · public owner repos</text>
</svg>
'''


def main() -> None:
    data = fetch_snapshot()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    svg = render_stats_svg(data)
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"updated {OUT_PATH} ({len(svg)} bytes) — {data['public_repos']} repos, synced {data['synced']}")


if __name__ == "__main__":
    main()
