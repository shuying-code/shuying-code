#!/usr/bin/env python3
"""Generate dark/light SVG GitHub overview and language stats cards using stdlib only."""

import datetime
import html
import json
import os
import urllib.request

OWNER = os.environ.get("GH_USER", "shuying-code")
TOKEN = os.environ.get("GH_TOKEN", "")
OUT_DIR = "assets"

LANG_COLORS = {
    "Rust": "#dea584",
    "Kotlin": "#a97bff",
    "Swift": "#f05138",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "HTML": "#e34c26",
    "CSS": "#663399",
    "Shell": "#89e051",
    "PowerShell": "#012456",
    "Python": "#3572a5",
    "Go": "#00add8",
    "Java": "#b07219",
    "C": "#555555",
    "Dockerfile": "#384d54",
    "Batchfile": "#c1f12e",
}

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "panel": "#161b22",
        "border": "#30363d",
        "title": "#58a6ff",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "track": "#21262d",
        "accent": "#3fb950",
    },
    "light": {
        "bg": "#ffffff",
        "panel": "#f6f8fa",
        "border": "#d0d7de",
        "title": "#0969da",
        "text": "#1f2328",
        "muted": "#57606a",
        "track": "#eaeef2",
        "accent": "#1f883d",
    },
}


def api_get(path: str):
    url = f"https://api.github.com{path}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "shuying-code-profile-stats")
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_metrics():
    user = api_get(f"/users/{OWNER}")
    repos = api_get(f"/users/{OWNER}/repos?per_page=100&type=owner")

    public_repos = [r for r in repos if not r.get("private") and not r.get("fork")]
    project_repos = [r for r in public_repos if r.get("name") != OWNER]
    total_stars = sum(r.get("stargazers_count", 0) for r in public_repos)
    total_forks = sum(r.get("forks_count", 0) for r in public_repos)
    followers = user.get("followers", 0)
    created_year = (user.get("created_at") or "2018")[:4]

    lang_totals = {}
    total_releases = 0
    for repo in project_repos:
        name = repo["name"]
        try:
            langs = api_get(f"/repos/{OWNER}/{name}/languages")
            for lang, size in langs.items():
                lang_totals[lang] = lang_totals.get(lang, 0) + size
        except Exception:
            pass
        try:
            rels = api_get(f"/repos/{OWNER}/{name}/releases?per_page=100")
            total_releases += len(rels)
        except Exception:
            pass

    sorted_langs = sorted(lang_totals.items(), key=lambda x: x[1], reverse=True)
    total_bytes = sum(v for _, v in sorted_langs) or 1
    top_langs = [
        (lang, size, (size / total_bytes) * 100.0)
        for lang, size in sorted_langs[:6]
    ]

    return {
        "projects": len(project_repos),
        "stars": total_stars,
        "forks": total_forks,
        "followers": followers,
        "releases": total_releases,
        "since": created_year,
        "updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "top_langs": top_langs,
    }


def render_svg(metrics: dict, mode: str) -> str:
    t = THEMES[mode]
    top = metrics["top_langs"]
    bar_x, bar_y, bar_w, bar_h = 468, 58, 372, 10

    bar_segments = []
    cur_x = bar_x
    shown_pct = sum(p for _, _, p in top) or 1.0
    for idx, (lang, _, pct) in enumerate(top):
        color = LANG_COLORS.get(lang, "#8b949e")
        seg_w = (bar_w - (cur_x - bar_x)) if idx == len(top) - 1 else (bar_w * (pct / shown_pct))
        seg_w = max(seg_w, 2.0)
        bar_segments.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{color}"/>'
        )
        cur_x += seg_w

    legend_items = []
    for idx, (lang, _, pct) in enumerate(top):
        col = idx % 2
        row = idx // 2
        lx = 468 + col * 192
        ly = 98 + row * 28
        color = LANG_COLORS.get(lang, "#8b949e")
        safe_lang = html.escape(lang)
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="{ly - 4}" r="5" fill="{color}"/>'
            f'<text x="{lx + 18}" y="{ly}" fill="{t["text"]}" font-size="13" font-weight="600">{safe_lang}</text>'
            f'<text x="{lx + 174}" y="{ly}" text-anchor="end" fill="{t["muted"]}" font-size="12.5">{pct:.1f}%</text>'
        )

    rows = [
        ("公开项目", f"{metrics['projects']} 个仓库"),
        ("收获 Stars", f"{metrics['stars']}"),
        ("累计 Releases", f"{metrics['releases']} 个版本"),
        ("关注者 / Since", f"{metrics['followers']} · {metrics['since']}"),
    ]
    stat_rows = []
    for i, (label, val) in enumerate(rows):
        ry = 68 + i * 28
        stat_rows.append(
            f'<text x="36" y="{ry}" fill="{t["muted"]}" font-size="13">{html.escape(label)}</text>'
            f'<text x="392" y="{ry}" text-anchor="end" fill="{t["text"]}" font-size="14" font-weight="700">{html.escape(val)}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 198" width="880" height="198" role="img" aria-label="GitHub Stats">
  <defs>
    <clipPath id="bar-clip-{mode}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
  </defs>
  <g font-family="-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC','Microsoft YaHei',sans-serif">
    <rect x="0.5" y="0.5" width="424" height="197" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="36" y="36" fill="{t['title']}" font-size="15" font-weight="700">GitHub 概览 · {html.escape(OWNER)}</text>
    <line x1="36" y1="48" x2="392" y2="48" stroke="{t['border']}" stroke-width="1" opacity="0.6"/>
    {''.join(stat_rows)}
    <text x="36" y="180" fill="{t['muted']}" font-size="11.5">自动同步日期：{html.escape(metrics['updated'])} UTC</text>

    <rect x="444.5" y="0.5" width="435" height="197" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="468" y="36" fill="{t['title']}" font-size="15" font-weight="700">常用语言分布（按仓库代码体积）</text>
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{t['track']}"/>
    <g clip-path="url(#bar-clip-{mode})">{''.join(bar_segments)}</g>
    {''.join(legend_items)}
    <text x="468" y="180" fill="{t['muted']}" font-size="11.5">统计范围：全部公开原创项目仓库（不含 Fork 与主页仓库）</text>
  </g>
</svg>
'''


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    metrics = collect_metrics()
    for mode in ("dark", "light"):
        svg = render_svg(metrics, mode)
        out_path = os.path.join(OUT_DIR, f"stats-{mode}.svg")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()