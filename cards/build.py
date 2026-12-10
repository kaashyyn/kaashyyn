"""Рисует SVG-карточки проектов для README профиля: python3 cards/build.py"""
import pathlib
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).parent
WIDTH, HEIGHT = 440, 210
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace"

PROJECTS = [
    ("sarqyt", "🥡", "Sarqyt", "MOBILE · WEB · BACKEND", "#22c55e",
     ["Food-rescue marketplace for Kazakhstan.", "One Kotlin codebase for Android, iOS and Web,", "Ktor server and Kaspi QR payments."],
     ["Kotlin Multiplatform", "Compose", "Ktor", "PostgreSQL"]),
    ("wectas", "🔗", "Wectas", "BLOCKCHAIN", "#a78bfa",
     ["Product provenance on the blockchain.", "Digital passports that show buyers where", "a product really came from."],
     ["JavaScript", "Blockchain", "Web"]),
    ("kz-legal-skills", "⚖️", "kz-legal-skills", "LEGAL AI", "#fec50c",
     ["An AI lawyer for Kazakhstan law.", "All 23 codes in force and key laws inside,", "every answer cites the actual article."],
     ["Claude Code", "Codex", "ChatGPT", "Python"]),
    ("pitch-shift-3d", "⚽", "pitch-shift-3d", "GAME · 3D", "#f97316",
     ["11-a-side football in the browser.", "Real-time 3D on three.js with", "online rooms over WebRTC."],
     ["three.js", "WebRTC", "JavaScript"]),
]


def pill_row(tags, accent, y):
    x, parts = 28, []
    for tag in tags:
        width = 16 + len(tag) * 7.2
        parts.append(
            f'<rect x="{x}" y="{y}" width="{width:.0f}" height="24" rx="12" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>'
            f'<text x="{x + width / 2:.0f}" y="{y + 16}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{accent}">{escape(tag)}</text>')
        x += width + 8
    return "".join(parts)


for slug, emoji, title, category, accent, lines, tags in PROJECTS:
    description = "".join(
        f'<text x="28" y="{98 + index * 20}" font-family="{FONT}" font-size="14" fill="#8b949e">{escape(line)}</text>'
        for index, line in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
<defs>
  <linearGradient id="glow" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{accent}" stop-opacity="0.16"/>
    <stop offset="0.55" stop-color="{accent}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="card"><rect width="{WIDTH}" height="{HEIGHT}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{WIDTH}" height="{HEIGHT}" fill="#0d1117"/>
  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#glow)"/>
  <rect width="{WIDTH}" height="4" fill="{accent}"/>
</g>
<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="14" fill="none" stroke="#30363d"/>
<text x="28" y="44" font-family="{FONT}" font-size="22">{emoji}</text>
<text x="62" y="44" font-family="{FONT}" font-size="21" font-weight="700" fill="#e6edf3">{escape(title)}</text>
<text x="{WIDTH - 28}" y="42" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{accent}">{escape(category)}</text>
<line x1="28" y1="64" x2="{WIDTH - 28}" y2="64" stroke="#21262d"/>
{description}
{pill_row(tags, accent, 162)}
</svg>
'''
    (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
    print(f"{slug}.svg")
