"""Draw self-contained vector artwork with no external resources."""

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
MINT, CYAN = "#00F5D4", "#00D9FF"
tiles = [
    (
        "leadership",
        "Engineering Leadership",
        ("Technical strategy, teams", "and execution"),
        "M16 3L21 12 16 10 11 12ZM16 10V17M5 23V17H27V23M16 17V23",
        [(5, 26), (16, 26), (27, 26)],
    ),
    (
        "architecture",
        "Software Architecture",
        ("Distributed systems and", "scalable platforms"),
        "M16 2L28 8 16 14 4 8ZM4 8V16L16 22 28 16V8M16 14V22M4 22L16 29 28 22",
        [],
    ),
    (
        "ai",
        "AI & Machine Learning",
        ("LLMs, RAG and GPU inference",),
        "M4 6L16 16 4 26M16 5V27M28 6L16 16 28 26M4 6L16 5 28 6M4 26L16 27 28 26",
        [(4, 6), (4, 26), (16, 16), (28, 6), (28, 26)],
    ),
    (
        "fullstack",
        "Full-Stack Engineering",
        ("Web, backend, mobile", "and desktop"),
        "M17 23H2V4H27V10M2 10H27M8 14L11 17 8 20M13 20H16M20 13H30V29H20ZM24 26H26M11 23V28M6 28H16",
        [(7, 7)],
    ),
    (
        "qa",
        "Quality Engineering",
        ("Test automation and reliability",),
        "M27 10A13 13 0 1 0 29 17M9 15L15 21 28 6M3 16H6M16 3V6M16 26V29",
        [],
    ),
    (
        "infra",
        "Platform & Delivery",
        ("Infrastructure, DevOps", "and CI/CD"),
        "M2 4H19V12H2ZM2 16H16V24H2ZM19 8H26V18M21 14L26 19 31 14M20 26H31",
        [(6, 8), (6, 20)],
    ),
]


def label(x, y, content, size, color="#F0F6FC", weight=700, center=False):
    anchor = "middle" if center else "start"
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="Geist,Arial,sans-serif" font-size="{size}" font-weight="{weight}">{escape(content)}</text>'


def icon(x, y, path, color, nodes=()):
    circles = "".join(
        f'<circle cx="{a}" cy="{b}" r="2" fill="{color}"/>' for a, b in nodes
    )
    return f'<g transform="translate({x} {y})" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"><path d="{path}"/>{circles}</g>'


def write(name, w, h, body):
    dest = ROOT / (name + ".svg")
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#161B22"/><stop offset="1" stop-color="#0C151D"/></linearGradient></defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="17" fill="url(#g)" stroke="#30424F"/>
{body}</svg>\n''',
        encoding="utf-8",
    )


for i, (name, title, detail, path, nodes) in enumerate(tiles):
    c = (MINT, CYAN)[i % 2]
    write(
        "tiles/" + name,
        396,
        120,
        f'<circle cx="49" cy="60" r="31" fill="{c}" opacity=".07"/>'
        + icon(33, 44, path, c, nodes)
        + label(96, 43, title, 20)
        + "".join(
            label(96, 71 + j * 21, line, 16, "#B7C9D6", 500)
            for j, line in enumerate(detail)
        ),
    )
for name, title, detail, ref in [
    ("juno", "jUno", "Add GPU inference for AMD hardware", "ml-cab  /  #31"),
    (
        "oauth",
        "OpenCode Anthropic Auth",
        "Harden OAuth and response handling",
        "ex-machina-co  /  #250",
    ),
    (
        "stream",
        "OpenCode Anthropic Auth",
        "Handle tool names split across chunks",
        "ex-machina-co  /  #218",
    ),
    (
        "tests",
        "G37Project",
        "Add REST tests and Allure reporting",
        "SeleniumQALight  /  #269",
    ),
]:
    write(
        "projects/" + name,
        400,
        114,
        label(21, 34, title, 20)
        + label(21, 63, detail, 16, "#B7C9D6", 500)
        + label(21, 92, ref, 14, MINT)
        + icon(349, 13, "M9 23L23 9H10M23 9V22", CYAN),
    )
