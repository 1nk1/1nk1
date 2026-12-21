"""Render the stack as responsive, standalone SVG panels. No network or web fonts."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "stack"
ROOT.mkdir(exist_ok=True)


def text(x, y, s, size, color="#EEF6FA", centered=True):
    anchor = "middle" if centered else "start"
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Geist,Arial,sans-serif" font-size="{size}" font-weight="600" fill="{color}" stroke="none">{escape(s)}</text>'


def path(d):
    return f'<path d="{d}"/>'


def orbit(angles):
    return "".join(
        f'<ellipse cx="16" cy="16" rx="15" ry="5.8" transform="rotate({a} 16 16)"/>'
        for a in angles
    )


def badge(s):
    return path("M6 3H26Q29 3 29 6V26Q29 29 26 29H6Q3 29 3 26V6Q3 3 6 3Z") + text(
        16, 21, s, 14, "currentColor"
    )


icons = {
    "TypeScript": badge("TS"),
    "JavaScript": badge("JS"),
    "Python": path(
        "M10 10V6Q10 2 16 2T22 6V13Q22 16 19 16H12Q8 16 8 21V23H6Q2 23 2 16T6 10H16M22 22V26Q22 30 16 30T10 26V20M22 9H26Q30 9 30 16T26 22H16M14 6H15M17 26H18"
    ),
    "Java": path(
        "M4 15H24V19Q24 26 14 26T4 19ZM24 16Q34 15 26 22H23M3 30H26M11 11C4 6 20 4 14 1M17 12C12 8 23 7 20 4"
    ),
    "Go": path(
        "M1 9H11M3 13H8M1 17H6M21 11A7 7 0 1 0 21 20V16H16M30 19A4 4 0 1 0 22 19A4 4 0 1 0 30 19"
    ),
    "Rust": '<circle cx="16" cy="16" r="12"/>'
    + "".join(
        f'<path transform="rotate({a} 16 16)" d="M16 2V4"/>' for a in range(0, 360, 30)
    )
    + path("M12 22V10H18A3 3 0 1 1 18 16H12M17 16L21 22"),
    "React": orbit([0, 60, 120])
    + '<circle cx="16" cy="16" r="2" fill="currentColor"/>',
    "Next.js": '<circle cx="16" cy="16" r="14"/>' + path("M10 23V9L25 27M22 9V18"),
    "Vue": path("M2 5H11L16 13 21 5H30L16 28ZM7 5L16 20 25 5"),
    "Vite": path(
        "M3 6L11 8M23 8L29 6 16 29 3 6M14 4L23 2 18 12 22 11 13 23 15 15 11 16Z"
    ),
    "Node.js": path("M16 2L29 9V23L16 30 3 23V9ZM10 21V11L21 21V11"),
    "FastAPI": '<circle cx="16" cy="16" r="14"/>'
    + path("M19 5L9 18H15L13 27 23 14H17Z"),
    "REST": path(
        "M11 3Q6 3 6 8V12Q6 16 2 16Q6 16 6 20V24Q6 29 11 29M21 3Q26 3 26 8V12Q26 16 30 16Q26 16 26 20V24Q26 29 21 29M13 22L19 10"
    ),
    "Pydantic": path(
        "M5 27V10L16 3 27 10V21L16 28 11 25M11 21L16 24 23 19V12L16 8 10 12V18L14 21 21 14"
    ),
    "PyTorch": path(
        "M16 3L7 12A12 12 0 1 0 25 12M21 7A1.4 1.4 0 1 0 24 7A1.4 1.4 0 1 0 21 7"
    ),
    "OpenAI": "".join(
        f'<path transform="rotate({a} 16 16)" d="M16 9L22 13V6Q15 -2 9 6L6 11"/>'
        for a in range(0, 360, 60)
    ),
    "Ollama": path(
        "M8 12Q4 1 8 2L13 9Q16 8 19 9L24 2Q28 1 24 12C31 22 24 30 16 30S1 22 8 12ZM10 16H11M21 16H22M11 26Q9 20 16 20T21 26M15 24H17"
    ),
    "ROCm": path(
        "M4 4H28V28H4ZM10 10H22V22H10ZM10 1V4M16 1V4M22 1V4M10 28V31M16 28V31M22 28V31M1 10H4M1 16H4M1 22H4M28 10H31M28 16H31M28 22H31"
    ),
    "HIP": path("M2 8H19V3L30 12 19 21V16H12M30 24H13V29L2 20 7 16"),
    "PostgreSQL": path(
        "M12 20L8 24Q2 19 2 9Q3 2 12 5Q18 2 23 5Q32 4 28 15L25 20Q32 21 25 23L20 22 19 27Q16 32 13 27V16Q10 13 12 9Q18 4 22 11V15L20 22M13 12H14M19 12H20M10 22Q5 28 13 25"
    ),
    "Redis": path(
        "M2 10L16 4 30 10 16 16ZM2 15L16 21 30 15M2 20L16 26 30 20M2 10V14M30 10V14M2 20V23L16 29 30 23V20"
    ),
    "pgvector": path(
        "M4 7C4 1 28 1 28 7S4 13 4 7V25Q5 30 16 29M28 7V16M11 25L25 15H18M25 15V22M18 27L28 20"
    ),
    "MySQL": path(
        "M3 8Q14 1 24 15L29 17 25 19 30 26Q21 22 18 17L11 20 13 15Q6 15 3 8ZM9 9H10"
    ),
    "Playwright": path(
        "M3 5Q10 9 17 4V14Q17 22 10 24Q3 20 3 14ZM7 11H8M12 11H13M7 18Q10 15 13 18M20 10Q26 11 30 8V18Q30 25 23 28Q19 27 16 23M21 16H22M26 16H27M20 20Q23 24 27 20"
    ),
    "Pytest": path("M2 9H30M6 4H26M6 14V24M12 14V29M18 14V23M24 14V19"),
    "Vitest": path("M2 17L12 27 29 9M15 3L7 14H13L12 20 22 8H16Z"),
    "Allure": path("M15 3A13 13 0 1 0 29 17H15ZM19 2V13H30Q29 4 19 2Z"),
    "Docker": path(
        "M2 16H24Q27 16 30 12Q27 27 13 27Q4 27 2 16ZM6 16V11H21V16M11 16V6H16V16M25 15L24 10 28 13M8 20H9"
    ),
    "Actions": path(
        "M15 8A6 6 0 1 1 3 8A6 6 0 1 1 15 8M8 6L11 8 8 10ZM9 14V23H16M29 23A6 6 0 1 1 17 23A6 6 0 1 1 29 23M20 23L22 25 26 21"
    ),
    "Nginx": path("M16 2L28 9V23L16 30 4 23V9ZM11 22V10L21 22V10"),
    "Bash": path("M2 5H30V27H2ZM7 11L13 16 7 21M16 21H24"),
    "Swift": path(
        "M3 6L16 16 9 6 23 16Q26 12 21 3Q31 11 27 21L30 28Q26 24 22 25Q10 31 2 19Q11 24 18 20Z"
    ),
    "Flutter": path("M3 16L17 2H26L8 21ZM11 24L21 14H30L20 24 26 30H17Z"),
    "Electron": "".join(
        f'<g transform="rotate({a} 16 16)"><path d="M3 18C-3 7 25 10 30 16Q33 22 12 21"/><circle cx="4" cy="18" r="1.8" fill="currentColor"/></g>'
        for a in range(0, 360, 120)
    ),
    "SwiftUI": path("M4 9L16 3 28 9 16 15ZM4 15L16 21 28 15M4 21L16 28 28 21"),
    "Git": path(
        "M16 2L30 16 16 30 2 16ZM10 8L22 20M16 14V23M14 23A2 2 0 1 0 18 23A2 2 0 1 0 14 23M20 20A2 2 0 1 0 24 20A2 2 0 1 0 20 20"
    ),
    "Bun": path(
        "M3 18Q3 11 12 8L18 4Q18 7 24 9Q30 12 29 19C29 30 3 31 3 18ZM10 17H11M21 17H22M14 20Q16 23 18 20M10 12L14 9"
    ),
    "Ansible": '<circle cx="16" cy="16" r="14"/>' + path("M9 24L16 7 24 25 13 17"),
    "CMake": path("M15 2L2 28H30ZM15 2L13 22 30 28M13 22L2 28M17 24L23 15"),
    "Grafana": path(
        "M29 13Q28 1 16 4L11 2 10 7 4 8 6 13 2 18 7 20 8 26 13 25Q25 33 28 20Q30 9 18 10Q9 11 13 20Q18 26 22 19L19 17"
    ),
    "Sentry": path("M3 26H10Q10 19 5 18L9 12Q16 16 17 26H23Q22 14 12 8L16 2 30 26H23"),
    "Prometheus": path(
        "M5 20Q1 14 8 7L10 13 15 2 18 11 24 5Q30 16 26 20ZM4 23H28M10 27H22M14 30H18"
    ),
    "C#": badge("C#"),
    "SQL": '<ellipse cx="16" cy="7" rx="12" ry="5"/>'
    + path("M4 7V25Q16 33 28 25V7M4 16Q16 24 28 16"),
    "Protobuf": path(
        "M4 3H20L28 11V29H4ZM20 3V11H28M9 15H13M17 15H23M9 20H18M22 20H23M9 25H11M15 25H23"
    ),
    "WebSockets": path(
        "M10 4L2 12 10 20M22 12L30 20 22 28M2 12H21L16 7M30 20H11L16 25"
    ),
    "gRPC": path(
        "M3 3H13V13H3ZM19 19H29V29H19ZM18 8H25V14M22 11L25 14 28 11M14 24H7V18M4 21L7 18 10 21"
    ),
    "NumPy": path(
        "M2 9L16 2 30 9 16 16ZM2 9V23L16 30 30 23V9M16 16V30M9 13V26M23 13V26M2 16L16 23 30 16M9 5L23 12M9 12L23 5"
    ),
    "MCP": path(
        "M3 14L13 4C19-2 27 6 21 12L12 21M8 17L18 7M29 18L19 28C13 34 5 26 11 20L20 11M24 15L14 25"
    ),
    "SSE": path("M3 6H14M3 16H21M3 26H12M15 10L21 16 15 22M23 10L29 16 23 22"),
    "Ruff": path("M13 2H24L17 12H26L9 30 13 18H5Z"),
    "Terraform": path(
        "M2 3L11 8V18L2 13ZM13 9L21 14V24L13 19ZM23 14L31 9V19L23 24ZM13 21L21 26V31L13 27Z"
    ),
    "Kubernetes": path(
        "M16 2L28 8 31 20 23 30H9L1 20 4 8ZM16 6V16L6 13M16 16L26 13M16 16L10 25M16 16L22 25"
    )
    + '<circle cx="16" cy="16" r="6"/>',
}

panels = [
    ("languages", "Languages & systems", ["TypeScript", "Python", "Go", "Rust"]),
    ("frontend", "Frontend engineering", ["React", "Next.js", "Vue", "Vite"]),
    ("backend", "Backend & APIs", ["Node.js", "FastAPI", "Pydantic", "REST"]),
    ("inference", "AI & GPU computing", ["PyTorch", "NumPy", "ROCm", "HIP"]),
    ("quality", "Quality engineering", ["Playwright", "Pytest", "Vitest", "Allure"]),
    ("platform", "Infrastructure & delivery", ["Docker", "Actions", "Bash", "Ansible"]),
    ("models", "LLM integration", ["OpenAI", "Ollama", "MCP", "SSE"]),
    (
        "data",
        "Databases & vector search",
        ["PostgreSQL", "Redis", "MySQL", "pgvector"],
    ),
    ("clients", "Mobile & desktop", ["Swift", "Flutter", "Electron", "SwiftUI"]),
    ("interfaces", "API integration", ["Protobuf", "WebSockets", "gRPC"]),
    ("monitoring", "Observability", ["Prometheus", "Grafana", "Sentry"]),
    ("tooling", "Developer tooling", ["Bun", "Git", "CMake", "Ruff"]),
    ("runtime", "Additional languages", ["Java", "JavaScript", "C#", "SQL"]),
    ("operations", "Deployment & operations", ["Terraform", "Kubernetes", "Nginx"]),
]
colors = ["#00F5D4", "#58DBFF", "#77EEC1", "#ABBDFF", "#71E4FA", "#78F6D0"]


def svg(w, h, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="surface" x2="1" y2="1"><stop stop-color="#161F29"/><stop offset="1" stop-color="#0B121A"/></linearGradient></defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="url(#surface)" stroke="#30424F"/>
{body}</svg>\n'''


def symbol(name, x, y, c):
    return f'<g transform="translate({x - 16} {y - 16})" fill="none" color="{c}" stroke="{c}" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">{icons[name]}</g>'


for i, (slug, title, items) in enumerate(panels):
    c = colors[i % len(colors)]
    body = text(22, 34, title, 19, centered=False) + text(358, 34, f"{i + 1:02}", 15, c)
    body += '<path d="M22 50H374" stroke="#2C3946"/>'
    for j, name in enumerate(items):
        x = round(10 + (j + 0.5) * 376 / len(items))
        body += symbol(name, x, 87, c) + text(x, 131, name, 14)
    (ROOT / (slug + ".svg")).write_text(svg(396, 152, body), encoding="utf-8")

pipeline = [
    ("MCP", "Agent & tools", "Plan a request and choose tools."),
    ("pgvector", "Retrieval", "Find context with embeddings."),
    ("ROCm", "Inference", "Call an LLM or a GPU backend."),
    ("SSE", "Streaming", "Deliver incremental responses."),
    ("Vitest", "Evaluation", "Test answers and tool behavior."),
]
for mobile in (False, True):
    width = 392 if mobile else 900
    body = text(25, 38, "AI ENGINEERING   /   ILLUSTRATIVE FLOW", 15, "#00F5D4", False)
    for i, (key, title, subtitle) in enumerate(pipeline):
        y = 91 + i * (108 if mobile else 73)
        c = colors[i]
        if i < 4 and not mobile:
            body += f'<path d="M51 {y + 22}v{64 if mobile else 29}" stroke="#446573" stroke-width="2"/>'
        body += symbol(key, 51, y, c) + text(92, y + 6, title, 20, centered=False)
        body += text(
            29 if mobile else 330,
            y + (47 if mobile else 6),
            subtitle,
            17 if mobile else 19,
            "#BDD1DB",
            False,
        )
        body += text(width - 40, y + 5, f"0{i + 1}", 15, c)
    name = "ai-mobile.svg" if mobile else "ai.svg"
    (ROOT.parent / name).write_text(
        svg(width, 608 if mobile else 435, body), encoding="utf-8"
    )
