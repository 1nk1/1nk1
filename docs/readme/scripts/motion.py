"""Generate deterministic 12.5 fps loops and static equivalents offline."""

import math
import random
import subprocess
import textwrap
from functools import cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageFilter, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
MINT, CYAN, WHITE, SOFT = "#00F5D4", "#00D9FF", "#F0F6FC", "#ADC3D2"
W, H = 900, 320


@cache
def font(size, mono):
    family = "Geist Mono" if mono else "Geist"
    path = subprocess.check_output(
        ["fc-match", "-f", "%{file}", family if mono else family + ":style=Bold"],
        text=True,
    )
    if family.replace(" ", "") not in Path(path).name.replace(" ", ""):
        raise RuntimeError("Install " + family)
    return ImageFont.truetype(path, size * 2)


def text(d, x, y, s, n, c=WHITE, mono=False, center=False):
    d.text(
        (x * 2, y * 2), s, font=font(n, mono), fill=c, anchor="mm" if center else "lm"
    )


def line(d, coords, c, w=2):
    d.line([(x * 2, y * 2) for x, y in coords], c, w * 2, joint="curve")


def dot(d, x, y, r, c):
    d.ellipse(((x - r) * 2, (y - r) * 2, (x + r) * 2, (y + r) * 2), c)


def background():
    im = Image.new("RGB", (2 * W, 2 * H), "#080D12")
    d = ImageDraw.Draw(im)
    dot(d, 191, 160, 124, "#09383E")
    im = im.filter(ImageFilter.GaussianBlur(115))
    d = ImageDraw.Draw(im)
    for x in range(12, W, 16):
        for y in range(9, H, 16):
            dot(d, x, y, 0.55, "#22414B")
    return im


base = background()
mark = Image.new("RGB", base.size)
d = ImageDraw.Draw(mark)
for r, w, color in [(121, 1, "#24656C"), (108, 6, MINT), (101, 1, "#187579")]:
    d.arc((382 - r * 2, 320 - r * 2, 382 + r * 2, 320 + r * 2), 37, 323, color, w * 2)
line(d, [(135, 119), (178, 160), (135, 201)], MINT, 12)
line(d, [(191, 200), (246, 200)], CYAN, 11)
for blur, opacity in [(26, 0.27), (8, 0.28), (0, 1)]:
    glow = mark.filter(ImageFilter.GaussianBlur(blur))
    base = ImageChops.add(base, glow.point(lambda v: v * opacity))
commands = [
    "Designing software architecture",
    "Building AI systems",
    "Leading engineering delivery",
    "Automating quality",
    "Shipping production systems",
]
rng = random.Random(17)
dust = [(rng.random(), rng.gauss(0, 1), rng.random(), rng.random()) for _ in range(390)]


def hero(t, mobile=False):
    im = base.copy()
    d = ImageDraw.Draw(im)
    for start, z, lum, hue in dust:
        p = (start + t) % 1
        x = 213 + 174 * p
        y = 160 + z * (12 + 64 * p) + 18 * math.sin(7 * p + math.tau * t)
        k = lum * math.sin(math.pi * p) ** 0.65 * (1 - p) ** 0.7
        if k < 0.06 or abs(y - 160) > 145:
            continue
        color = (7, int(42 + 270 * k), int(50 + (230 + 60 * hue) * k))
        r = 0.45 + 2.1 * k
        d.rectangle((2 * x, 2 * y, 2 * (x + r), 2 * (y + r)), color)
    for i in range(3):
        u = (t + i / 3) % 1
        a = math.radians(37 + 286 * u)
        x, y = 191 + 121 * math.cos(a), 160 + 121 * math.sin(a)
        dot(d, x, y, min(3.6, u * 50, (1 - u) * 50), CYAN)
    if mobile:
        canvas = Image.new("RGB", (896, 1096), "#080D12")
        canvas.paste(im.crop((0, 0, 896, 624)))
        im = canvas
        d = ImageDraw.Draw(im)
        text(d, 224, 343, "1nk1", 60, WHITE, False, True)
        text(d, 224, 407, "Director of Engineering", 29, MINT, False, True)
        left, y, size = 25, 492, 19
    else:
        text(d, 390, 88, "1nk1", 85)
        text(d, 394, 165, "Director of Engineering", 35, MINT)
        left, y, size = 394, 251, 22
    line(d, [(left, y - 46), (W - 48 if not mobile else 423, y - 46)], "#28424B", 1)
    phase = (5 * t + 0.38) % 5
    command = commands[int(phase)]
    u = phase % 1
    part = command[: int(len(command) * min(1, u / 0.30, (1 - u) / 0.14))]
    text(d, left, y, ">", size, MINT, True)
    text(d, left + size, y, part, size, SOFT, True)
    x = left + size + font(size, True).getlength(part) / 2 + 3
    d.rectangle((2 * x, 2 * y - 18, 2 * x + 18, 2 * y + 18), MINT)
    return im


steps = [
    ("Reproduce", "Split a tool name", "read_   |   file"),
    ("Design", "Find the event boundary", "event  ->  data"),
    ("Implement", "Join the fragments", "read_  +  file"),
    ("Test", "Vary the split point", "re  |  ad_file"),
    ("Review", "Check the output", "read_file"),
]


def flow(t):
    index = int(5 * t)
    phase = 5 * t - index
    title, detail, example = steps[index]
    im = background_flow.copy()
    d = ImageDraw.Draw(im)
    text(d, 48, 49, f"0{index + 1} / 05    STREAMING", 20, MINT, True)
    text(d, 46, 112, title, 48)
    text(d, 48, 169, detail, 26, SOFT)
    d.rounded_rectangle((928, 100, 1706, 382), 32, "#0A1119", "#29414E", 2)
    text(d, 658, 121, example, 30, CYAN, True, True)
    line(d, [(81, 237), (819, 237)], "#335260", 3)
    end = 81 + 184.5 * (index + min(1, phase * 1.3))
    line(d, [(81, 237), (min(819, end), 237)], MINT, 3)
    for j, (label, _, _) in enumerate(steps):
        x = 81 + j * 184.5
        dot(d, x, 237, 16, MINT if j <= index else "#345360")
        text(d, x, 237, str(j + 1), 19, "#08111B" if j <= index else WHITE, False, True)
        text(d, x, 281, label, 21, WHITE if j == index else SOFT, False, True)
    return im


background_flow = background()


def hero_mobile(t):
    return hero(t, True)


stages = [
    ("Strategy", "Choose the outcome.", "Weigh trade-offs and set priorities."),
    ("Architecture", "Design the system.", "Define boundaries and failure modes."),
    ("Planning", "Plan the delivery.", "Align teams on scope and dependencies."),
    ("Engineering", "Build together.", "Set standards and mentor through review."),
    ("Quality", "Test the risks.", "Automate checks at critical boundaries."),
    ("Delivery", "Release in stages.", "Verify each change and plan rollback."),
    (
        "Operations",
        "Keep services reliable.",
        "Monitor infrastructure and investigate failures.",
    ),
    ("Improvement", "Learn from production.", "Turn feedback into the next decision."),
]


def leadership(t, mobile=False):
    i = int(t * 8)
    title, action, detail = stages[i]
    im = background_flow.crop((0, 0, 896, 792)) if mobile else background_flow.copy()
    d = ImageDraw.Draw(im)
    x = 30 if mobile else 45
    text(d, x, 38, f"0{i + 1} / 08   ENGINEERING LEADERSHIP", 17, MINT, True)
    text(d, x, 98, title, 44 if mobile else 50)
    text(d, x, 157, action, 26, WHITE)
    for n, part in enumerate(textwrap.wrap(detail, 32 if mobile else 60)):
        text(d, x, 195 + n * 26, part, 20, SOFT)
    # A continuous track connects decisions to the next cycle.
    if mobile:
        pts = [(50 + 116 * j, 286) for j in range(4)] + [
            (398 - 116 * j, 353) for j in range(4)
        ]
    else:
        pts = [(63 + 110 * j, 257) for j in range(8)]
        for j, (name, *_) in enumerate(stages):
            text(d, pts[j][0], 296, name, 15, SOFT if j != i else WHITE, False, True)
    line(d, pts, "#345360", 3)
    u = (1 - math.cos(math.pi * (8 * t - i))) / 2
    a, b = pts[i], pts[min(7, i + 1)]
    line(
        d,
        pts[: i + 1] + [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)],
        MINT,
        3,
    )
    for j, (px, py) in enumerate(pts):
        if i == j:
            dot(d, px, py, 23, "#16525A")
        dot(d, px, py, 16, MINT if j <= i else "#314755")
        text(d, px, py, str(j + 1), 18, "#080D12" if j <= i else WHITE, False, True)
    if not mobile:
        for j in range(8):
            angle = math.tau * j / 8 - math.pi / 2
            end = angle + math.pi * 0.23
            d.arc(
                (1330, 50, 1666, 386),
                math.degrees(angle),
                math.degrees(end),
                MINT if j <= i else "#21404C",
                10,
            )
        text(d, 749, 110, f"0{i + 1}", 53, CYAN, True, True)
    return im


def flow_mobile(t):
    index = int(t * 5)
    im = background_flow.crop((0, 0, 896, 640))
    d = ImageDraw.Draw(im)
    title, detail, example = steps[index]
    text(d, 32, 40, f"0{index + 1} / 05   STREAMING", 19, MINT, True)
    text(d, 31, 97, title, 44)
    text(d, 32, 147, detail, 24, SOFT)
    d.rounded_rectangle((64, 352, 832, 520), 28, "#0A1119", "#29414E", 2)
    text(d, 224, 218, example, 28, CYAN, True, True)
    line(d, [(32, 289), (416, 289)], "#335260", 4)
    line(d, [(32, 289), (32 + 384 * t, 289)], MINT, 4)
    return im


def render(name, draw, count, still):
    def frame(i):
        image = draw(i / count)
        return image.resize(
            (image.width // 2, image.height // 2), Image.Resampling.LANCZOS
        )

    png = frame(still)
    png.save(ROOT / (name + ".png"), optimize=True)
    palette = png.quantize(colors=96)
    frames = [
        frame(i).quantize(palette=palette, dither=Image.Dither.NONE)
        for i in range(count)
    ]
    dest = ROOT / (name + ".gif")
    frames[0].save(
        dest,
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=80,
        disposal=1,
        optimize=False,
    )
    with Image.open(dest) as gif:
        assert gif.info["loop"] == 0 and gif.n_frames > 1
        assert (
            sum(f.info["duration"] for f in ImageSequence.Iterator(gif)) == count * 80
        )
        print(name, gif.n_frames, dest.stat().st_size)


render("hero", hero, 110, 0)
render("flow", flow, 120, 76)
render("hero-mobile", hero_mobile, 110, 0)
render("flow-mobile", flow_mobile, 120, 76)
render("leadership", leadership, 192, 7)
render("leadership-mobile", lambda t: leadership(t, True), 192, 7)
