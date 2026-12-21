"""Draw self-contained vector artwork with no external resources."""

from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
MINT, CYAN = "#00F5D4", "#00D9FF"
tiles = [
    (
        "ai",
        "AI & Machine Learning",
        "GPU inference",
        "M5 7L16 4 27 10 27 22 16 28 5 25Z M5 7L16 16 27 10M5 25L16 16 27 22M16 4V28",
        [(5, 7), (5, 25), (16, 16), (27, 10), (27, 22)],
    ),
    (
        "architecture",
        "Software Architecture",
        "Backend integration",
        "M2 10L16 3 30 10 16 17Z M2 16L16 23 30 16M2 22L16 29 30 22",
        [],
    ),
    (
        "tools",
        "Developer Tools",
        "Streaming tool calls",
        "M4 5H28Q30 5 30 7V25Q30 27 28 27H4Q2 27 2 25V7Q2 5 4 5ZM3 11H29M8 15L12 19 8 23M17 23H23",
        [(7, 8)],
    ),
    (
        "qa",
        "QA & Test Automation",
        "REST tests and reports",
        "M10 3H22M13 3V12L4 26Q3 29 7 29H25Q29 29 28 26L19 12V3M12 21L15 24 21 18",
        [(10, 13), (23, 9)],
    ),
    (
        "security",
        "Security & Authentication",
        "OAuth and credentials",
        "M16 2L29 7V14Q28 24 16 30Q4 24 3 14V7ZM16 16V21M13 13A3 3 0 1 0 19 13A3 3 0 1 0 13 13",
        [],
    ),
    (
        "infra",
        "Infrastructure & DevOps",
        "GPU runtime support",
        "M3 3H29V12H3ZM3 16H29V25H3ZM16 25V30M10 30H22M20 8H25M20 21H25",
        [(8, 8), (8, 21)],
    ),
]
stack = [
    ("TypeScript", "M2 4H30V29H2ZM7 12H15M11 12V24M25 13C18 9 16 17 22 18S25 27 18 23"),
    (
        "Java",
        "M5 14H24V20Q24 26 16 26H13Q5 26 5 20ZM24 15Q35 14 26 22H24M4 30H26M12 10C6 6 18 5 14 1M18 10Q15 8 20 5",
    ),
    (
        "ROCm",
        "M4 4H28V28H4ZM10 10H22V22H10ZM10 1V4M16 1V4M22 1V4M10 28V31M16 28V31M22 28V31M1 10H4M1 16H4M1 22H4M28 10H31M28 16H31M28 22H31",
    ),
    ("HIP", "M2 8H19V3L30 12 19 21V16H12M30 24H13V29L2 20 7 16"),
    (
        "REST",
        "M10 3Q6 3 6 7V12Q6 16 2 16Q6 16 6 20V25Q6 29 10 29M22 3Q26 3 26 7V12Q26 16 30 16Q26 16 26 20V25Q26 29 22 29M13 21L19 11",
    ),
    ("Allure", "M15 3A13 13 0 1 0 29 17H15ZM19 2V13H30Q29 4 19 2Z"),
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
        320,
        96,
        f'<circle cx="42" cy="48" r="28" fill="{c}" opacity=".07"/>'
        + icon(26, 32, path, c, nodes)
        + label(80, 44, title, 16)
        + label(80, 66, detail, 14, "#B7C9D6", 500),
    )
for i, (name, path) in enumerate(stack):
    write(
        "stack/" + name.lower(),
        128,
        90,
        icon(48, 14, path, (CYAN, MINT)[i % 2]) + label(64, 71, name, 15, center=True),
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
