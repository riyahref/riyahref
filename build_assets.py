"""Generates the pixel-gallery SVG assets for the profile README.

Run:  python build_assets.py      (writes ./assets/*.svg)
Palette: #252525 panel, #E8E8C6 ink, #474744 surface. Accents only inside pixel art.
"""
import os
import random
from xml.sax.saxutils import escape as esc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets")
os.makedirs(OUT, exist_ok=True)

BG, INK, SURF, DIM = "#252525", "#E8E8C6", "#474744", "#B4B49C"
DEEP = "#1D1D1C"
AMBER, TEAL, ROSE = "#E0A84F", "#6FC2B4", "#D27A6C"
FONT = "'JetBrains Mono','Space Mono','Fira Code',Consolas,'Courier New',monospace"
W = 880

# ---------------------------------------------------------------- pixel font 5x7
G = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    "-": [".....", ".....", ".....", "#####", ".....", ".....", "....."],
    "/": ["....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."],
    ".": [".....", ".....", ".....", ".....", ".....", ".....", "..#.."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "<": ["...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."],
    ">": [".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."],
    " ": ["....."] * 7,
}


def runs(bitmap):
    """Yield (col, row, length) horizontal runs of '#'."""
    for r, line in enumerate(bitmap):
        c = 0
        while c < len(line):
            if line[c] == "#":
                s = c
                while c < len(line) and line[c] == "#":
                    c += 1
                yield s, r, c - s
            else:
                c += 1


def sprite(bitmap, x, y, s, fill, attrs="", inner=""):
    rects = "".join(
        f'<rect x="{x + c * s:g}" y="{y + r * s:g}" width="{n * s:g}" height="{s:g}"/>'
        for c, r, n in runs(bitmap)
    )
    return f'<g fill="{fill}" shape-rendering="crispEdges" {attrs}>{inner}{rects}</g>'


def pw(text, s):
    """Pixel-text width."""
    return (len(text) * 6 - 1) * s


def ptext(text, x, y, s, fill, attrs=""):
    out = []
    for i, ch in enumerate(text.upper()):
        out.append(sprite(G[ch], x + i * 6 * s, y, s, fill))
    return f'<g {attrs}>{"".join(out)}</g>'


def ptext_c(text, cx, y, s, fill, attrs=""):
    return ptext(text, cx - pw(text, s) / 2, y, s, fill, attrs)


def t(x, y, text, size=13, fill=INK, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'xml:space="preserve" {extra}>{esc(text)}</text>')


def cw(size):  # approx monospace char width
    return size * 0.6


def svg(w, h, body, defs="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}" role="img">'
            f'{f"<title>{esc(title)}</title>" if title else ""}<defs>{defs}</defs>{body}</svg>\n')


def blink(dur=1.1):
    return (f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


def pill(x, y, w, h, label, filled=False, size=12, r=8):
    fill = INK if filled else BG
    col = BG if filled else INK
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
            + t(x + w / 2, y + h / 2 + size * 0.36, label, size, col, "middle"))


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"{name:26s} {len(content) / 1024:6.1f} KB")


# ---------------------------------------------------------------- pixel icons
ROCKET = [
    ".....#.....", "....###....", "...#####...", "...#####...", "...##.##...",
    "...#...#...", "...##.##...", "...#####...", "...#####...", "..#######..",
    ".##.###.##.", "##..###..##", "#...#.#...#",
]
FLAME = ["....#.#....", "...#.#.#...", "....#.#...."]
COFFEE = [
    "#######...", "#######.#.", "#######..#", "#######.#.", "#######...", ".#####....", "..###.....",
    "##########",
]
STEAM = [".#.#.#....", "#.#.#.....", ".#.#.#...."]
TERMINAL = [
    "#############", "#...........#", "#.#.........#", "#..#........#", "#.#..###....#",
    "#...........#", "#############", ".....###.....", "...#######...",
]
SPROUT = [
    "..##...##..", ".####.####.", "..###.###..", "....#.#....", ".....#.....",
    ".....#.....", "..#######..", "..#######..", "...#####...", "....###....",
]
HEART = [".##...##.", "####.####", "#########", "#########", ".#######.", "..#####..", "...###...", "....#...."]
PIN = [".#####.", "##...##", "#..#..#", "#.###.#", "##...##", ".##.##.", "..###..", "...#...", "...#..."]
PENCIL = ["......##", ".....###", "....###.", "...###..", "..###...", ".###....", "##......", "#......."]
FACE_TOP = [".#######.", "#.......#", "#.#...#.#", "#.......#"]
MOUTHS = {
    "happy": ["#.#...#.#", "#..###..#"],
    "meh": ["#.......#", "#.#####.#"],
    "sad": ["#..###..#", "#.#...#.#"],
}
FACE_BOT = ["#.......#", ".#######."]


def face(kind):
    return FACE_TOP + MOUTHS[kind] + FACE_BOT


# ---------------------------------------------------------------- hero
def city(x0, y0, w, h, seed=7):
    """Pixel-art rainy night city. Returns svg body (caller clips)."""
    rnd = random.Random(seed)
    P = 8
    b = []
    # sky bands
    bands = ["#1A1A19", "#1C1C1B", "#1F1F1E", "#222221", "#252524", "#282827"]
    bh = h / len(bands)
    for i, c in enumerate(bands):
        b.append(f'<rect x="{x0}" y="{y0 + i * bh:g}" width="{w}" height="{bh + 1:g}" fill="{c}"/>')
    # stars
    for i in range(26):
        sx = x0 + rnd.randrange(0, w // P) * P
        sy = y0 + rnd.randrange(0, 12) * P // 2
        dur = rnd.uniform(2.5, 6)
        b.append(f'<rect x="{sx}" y="{sy}" width="3" height="3" fill="{INK}" opacity=".5">'
                 f'<animate attributeName="opacity" values=".15;.7;.15" dur="{dur:.1f}s" '
                 f'begin="{rnd.uniform(0, 3):.1f}s" repeatCount="indefinite"/></rect>')
    # moon
    moon = ["..####..", ".###....", "###.....", "###.....", "###.....", "###.....", ".###....", "..####.."]
    b.append(sprite(moon, x0 + 470, y0 + 62, 5, INK, 'opacity=".85"'))
    # three building layers
    layers = [("#2B2B29", 150, 260, 0.10), ("#333331", 110, 210, 0.22), ("#3C3C39", 60, 150, 0.30)]
    for col, hmin, hmax, lit in layers:
        x = x0 - rnd.randrange(0, 4) * P
        while x < x0 + w:
            bw = rnd.randrange(6, 15) * P
            bh_ = rnd.randrange(hmin // P, hmax // P) * P
            top = y0 + h - bh_
            b.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh_}" fill="{col}"/>')
            # roof detail
            if rnd.random() < 0.4:
                b.append(f'<rect x="{x + 2 * P}" y="{top - P}" width="{2 * P}" height="{P}" fill="{col}"/>')
            for wy in range(top + P, y0 + h - P, 2 * P):
                for wx in range(x + P, x + bw - P, 2 * P):
                    r = rnd.random()
                    if r < lit:
                        c = INK if r > lit * 0.25 else (AMBER if r > lit * 0.1 else TEAL)
                        op = rnd.choice([".35", ".5", ".7"])
                        anim = ""
                        if rnd.random() < 0.06:
                            anim = (f'<animate attributeName="opacity" values="{op};.05;{op}" '
                                    f'dur="{rnd.uniform(3, 9):.1f}s" begin="{rnd.uniform(0, 5):.1f}s" '
                                    f'repeatCount="indefinite"/>')
                        b.append(f'<rect x="{wx}" y="{wy}" width="{P - 2}" height="{P - 2}" fill="{c}" opacity="{op}">{anim}</rect>')
            x += bw + rnd.randrange(0, 2) * P
    # walkway with railing + people
    wy = y0 + h - 70
    b.append(f'<rect x="{x0}" y="{wy}" width="{w}" height="6" fill="#4A4A46"/>')
    b.append(f'<rect x="{x0}" y="{wy - 22}" width="{w}" height="3" fill="#4A4A46"/>')
    for px in range(x0, x0 + w, 24):
        b.append(f'<rect x="{px}" y="{wy - 22}" width="3" height="22" fill="#4A4A46"/>')
    person = [".##.", ".##.", "####", "####", ".##.", ".##.", ".#.#"]
    for px in (x0 + 210, x0 + 236, x0 + 520, x0 + 610):
        b.append(sprite(person, px, wy - 28, 4, "#121211"))
    # street glow
    b.append(f'<rect x="{x0}" y="{wy + 6}" width="{w}" height="{y0 + h - wy - 6}" fill="#161615"/>')
    for gx in range(x0 + 40, x0 + w, 140):
        b.append(f'<rect x="{gx}" y="{wy + 30}" width="60" height="4" fill="{AMBER}" opacity=".18"/>')
    # neon sign
    sx, sy = x0 + w - 230, y0 + 120
    b.append(f'<rect x="{sx - 10}" y="{sy - 10}" width="46" height="{4 * 8 * 4 + 12}" rx="4" fill="#121211" stroke="{TEAL}" stroke-opacity=".5"/>')
    sign = "".join(sprite(G[ch], sx, sy + i * 32, 5, TEAL) for i, ch in enumerate("CODE"))
    b.append(f'<g opacity=".95">{sign}<animate attributeName="opacity" values=".95;.95;.3;.95;.95;.4;.95" '
             f'keyTimes="0;.6;.62;.64;.8;.81;1" dur="5s" repeatCount="indefinite"/></g>')
    b.append(f'<rect x="{sx - 30}" y="{sy - 30}" width="86" height="170" fill="{TEAL}" opacity=".05"/>')
    # rain
    rain = []
    for i in range(90):
        rx = x0 + rnd.randrange(0, w)
        ry = y0 + rnd.randrange(-h, 0)
        dur = rnd.uniform(0.9, 1.6)
        rain.append(f'<rect x="{rx}" y="{ry}" width="1.5" height="{rnd.choice([10, 14, 18])}" fill="{INK}" '
                    f'opacity="{rnd.choice([".12", ".2", ".28"])}"><animateTransform attributeName="transform" '
                    f'type="translate" from="0 0" to="-18 {h + 20}" dur="{dur:.2f}s" '
                    f'begin="-{rnd.uniform(0, dur):.2f}s" repeatCount="indefinite"/></rect>')
    b.append("<g>" + "".join(rain) + "</g>")
    return "".join(b)


def hero():
    H = 830
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{BG}"/>']
    # nav pill
    b.append(f'<rect x="32" y="26" width="816" height="42" rx="11" fill="none" stroke="{INK}" stroke-opacity=".55"/>')
    items = [("home", 210), ("projects", 330), ("toolkit", 560), ("contact", 680)]
    for name, x in items:
        b.append(t(x, 52, name, 12, INK, "middle"))
    b.append(f'<rect x="{210 - 16}" y="57" width="32" height="1.2" fill="{INK}"/>')
    b.append(sprite(ROCKET, 440 - 11, 35, 2, INK))
    # pixel title
    b.append(ptext_c("RIYA", W / 2, 108, 14, INK))
    b.append(ptext_c("PANJWANI", W / 2, 228, 14, INK))
    # scene
    sx, sy, sw, sh = 32, 352, 816, 382
    defs = f'<clipPath id="scene"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="16"/></clipPath>'
    b.append(f'<g clip-path="url(#scene)">{city(sx, sy, sw, sh)}</g>')
    b.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="16" fill="none" stroke="{INK}" stroke-opacity=".55"/>')
    # intro box (top-left overlay)
    b.append(f'<path d="M{sx} {sy + 16} a16 16 0 0 1 16 -16 H{sx + 400} a0 0 0 0 1 0 0 V{sy + 104} '
             f'a12 12 0 0 1 -12 12 H{sx} Z" fill="{BG}" fill-opacity=".94" stroke="{INK}" stroke-opacity=".55"/>')
    lines = ["ai/ml + full-stack engineer.",
             "i build practical things: real-time apps,",
             "dashboards, computer vision & backend systems."]
    for i, line in enumerate(lines):
        b.append(t(sx + 22, sy + 34 + i * 22, line, 12.5, INK if i == 0 else DIM))
    b.append(f'<rect x="{sx + 22 + cw(12.5) * len(lines[2]) + 4:g}" y="{sy + 34 + 44 - 11}" width="7" height="13" fill="{INK}">{blink()}</rect>')
    # pills top-right
    b.append(pill(sx + sw - 290, sy + 22, 140, 28, "featured work", True))
    b.append(pill(sx + sw - 136, sy + 22, 112, 28, "say hi"))
    # icon strip
    iy = 752
    b.append(f'<rect x="32" y="{iy}" width="816" height="50" rx="12" fill="{INK}"/>')
    slots = [32 + 816 * (i + 0.5) / 5 for i in range(5)]
    b.append(sprite(COFFEE, slots[0] - 15, iy + 15, 3, BG))
    b.append(sprite(STEAM, slots[0] - 15, iy + 4, 3, BG, inner=
                    '<animate attributeName="opacity" values=".2;.9;.2" dur="2.4s" repeatCount="indefinite"/>'))
    b.append(sprite(TERMINAL, slots[1] - 19.5, iy + 11, 3, BG))
    b.append(sprite(ROCKET, slots[2] - 16.5, iy + 4, 3, BG))
    b.append(sprite(FLAME, slots[2] - 16.5, iy + 43, 2.2, AMBER, inner=
                    '<animate attributeName="opacity" values=".9;.3;.9" dur=".5s" repeatCount="indefinite"/>'))
    b.append(sprite(SPROUT, slots[3] - 16.5, iy + 10, 3, BG))
    b.append(f'<g transform="translate({slots[4]} {iy + 25})">'
             f'{sprite(HEART, -13.5, -12, 3, BG)}<animateTransform attributeName="transform" type="scale" '
             f'additive="sum" values="1;1.12;1;1" dur="1.6s" repeatCount="indefinite"/></g>')
    write("hero.svg", svg(W, H, "".join(b), defs, "Riya Panjwani - AI/ML + full-stack engineer"))


# ---------------------------------------------------------------- section tabs
def label(slug, text):
    w = int(len(text) * cw(19) + 84)
    b = [f'<path d="M0 6 H{w - 14} a14 14 0 0 1 14 14 V46 a14 14 0 0 1 -14 14 H0 Z" fill="{BG}" '
         f'stroke="{INK}" stroke-opacity=".7"/>',
         t(30, 40, text, 19, INK),
         f'<rect x="{30 + cw(19) * len(text) + 8:g}" y="25" width="9" height="17" fill="{INK}">{blink(1.3)}</rect>']
    write(f"label-{slug}.svg", svg(W, 66, "".join(b), title=text))


# ---------------------------------------------------------------- cards
CW, CH = 430, 352
TX, TY, TW, TH = 16, 16, 398, 168


def thumb_bg():
    return (f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="10" fill="{DEEP}"/>'
            + "".join(f'<rect x="{x}" y="{TY}" width="1" height="{TH}" fill="{INK}" opacity=".04"/>'
                      for x in range(TX + 14, TX + TW, 14))
            + "".join(f'<rect x="{TX}" y="{y}" width="{TW}" height="1" fill="{INK}" opacity=".04"/>'
                      for y in range(TY + 14, TY + TH, 14)))


def th_sentinel():
    b = [thumb_bg()]
    # service rows
    for i in range(4):
        y = TY + 26 + i * 32
        b.append(f'<rect x="{TX + 18}" y="{y}" width="92" height="20" rx="4" fill="none" stroke="{INK}" stroke-opacity=".35"/>')
        c = ROSE if i == 2 else TEAL
        dot = f'<rect x="{TX + 26}" y="{y + 6}" width="8" height="8" fill="{c}">'
        dot += (f'<animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/>' if i == 2 else "")
        b.append(dot + "</rect>")
        b.append(f'<rect x="{TX + 42}" y="{y + 8}" width="{rnd_w[i]}" height="4" fill="{INK}" opacity=".45"/>')
    # heartbeat
    pts = [0, 0, 0, 0, -1, 0, 0, 3, -6, 2, 0, 0, 0, -1, 0, 0, 0, 0, 4, -7, 3, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0, 0]
    base = TY + 92
    s = 7
    path = "".join(f'<rect x="{TX + 126 + i * 8}" y="{min(base, base + v * s)}" width="8" height="{abs(v) * s + 5}" fill="{TEAL}"/>'
                   for i, v in enumerate(pts))
    b.append(f'<g opacity=".9">{path}</g>')
    b.append(f'<rect x="{TX + 120}" y="{TY + 10}" width="22" height="{TH - 20}" fill="{INK}" opacity=".07">'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;250 0" dur="3s" repeatCount="indefinite"/></rect>')
    b.append(t(TX + TW - 18, TY + TH - 14, "incident -> slack", 10, DIM, "end"))
    return "".join(b)


rnd_w = [48, 36, 56, 40]


def th_crm():
    b = [thumb_bg()]
    cols = ["new", "qualified", "proposal", "won"]
    cwid = 84
    for i, name in enumerate(cols):
        x = TX + 18 + i * (cwid + 10)
        b.append(f'<rect x="{x}" y="{TY + 16}" width="{cwid}" height="{TH - 32}" rx="6" fill="none" stroke="{INK}" stroke-opacity=".25"/>')
        b.append(t(x + 8, TY + 32, name, 10, AMBER if name == "won" else DIM))
        n = [3, 2, 2, 1][i]
        for k in range(n):
            b.append(f'<rect x="{x + 8}" y="{TY + 42 + k * 28}" width="{cwid - 16}" height="20" rx="3" fill="{INK}" opacity="{.75 if name != "won" else 1}"/>')
            b.append(f'<rect x="{x + 14}" y="{TY + 49 + k * 28}" width="{30 + (k * 13) % 20}" height="4" fill="{BG}" opacity=".6"/>')
    # moving card
    x1 = TX + 18 + (cwid + 10) + 8
    b.append(f'<g><rect x="{x1}" y="{TY + 98}" width="{cwid - 16}" height="20" rx="3" fill="{AMBER}"/>'
             f'<rect x="{x1 + 6}" y="{TY + 105}" width="34" height="4" fill="{BG}" opacity=".6"/>'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{cwid + 10} -28;{cwid + 10} -28" '
             f'keyTimes="0;.35;.6;1" dur="3.2s" repeatCount="indefinite"/></g>')
    return "".join(b)


def th_route():
    b = [thumb_bg()]
    rnd = random.Random(3)
    # city blocks
    for gx in range(TX + 12, TX + TW - 20, 40):
        for gy in range(TY + 12, TY + TH - 20, 34):
            b.append(f'<rect x="{gx}" y="{gy}" width="{28 + rnd.randrange(0, 2) * 4}" height="24" rx="2" fill="{SURF}" opacity="{rnd.choice([".5", ".7", ".9"])}"/>')
    # danger zone
    b.append(f'<rect x="{TX + 180}" y="{TY + 40}" width="76" height="64" fill="{ROSE}" opacity=".18"/>')
    # route (pixel steps) along streets
    d = f"M{TX + 46} {TY + 154} V{TY + 120} H{TX + 166} V{TY + 18} H{TX + 286} V{TY + 52} H{TX + 326}"
    b.append(f'<path d="{d}" fill="none" stroke="{AMBER}" stroke-width="5" stroke-dasharray="6 4"/>')
    b.append(f'<rect x="-5" y="-5" width="10" height="10" fill="{INK}"><animateMotion path="{d}" dur="4s" repeatCount="indefinite"/></rect>')
    b.append(sprite(PIN, TX + 326 - 7, TY + 52 - 34, 3.2, ROSE))
    b.append(t(TX + TW - 14, TY + TH - 12, "safety-ranked", 10, DIM, "end"))
    return "".join(b)


def th_vibe():
    b = [thumb_bg()]
    groups = [("happy", TEAL, 104), ("meh", INK, 62), ("sad", ROSE, 38)]
    for i, (kind, col, hgt) in enumerate(groups):
        x = TX + 56 + i * 112
        base = TY + TH - 18
        b.append(f'<rect x="{x}" y="{base - hgt}" width="44" height="{hgt}" fill="{col}" opacity=".85">'
                 f'<animate attributeName="height" values="{hgt * .7:g};{hgt};{hgt * .7:g}" dur="{3 + i}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{base - hgt * .7:g};{base - hgt};{base - hgt * .7:g}" dur="{3 + i}s" repeatCount="indefinite"/></rect>')
        b.append(sprite(face(kind), x + 8, TY + 14, 3.2, col))
    b.append(f'<rect x="{TX + 30}" y="{TY + TH - 18}" width="{TW - 60}" height="1.5" fill="{INK}" opacity=".5"/>')
    return "".join(b)


def th_booth():
    b = [thumb_bg()]
    for i, kind in enumerate(["happy", "meh", "happy"]):
        x = TX + 52 + i * 104
        b.append(f'<rect x="{x}" y="{TY + 18}" width="88" height="{TH - 36}" rx="3" fill="{INK}"/>')
        b.append(f'<rect x="{x + 6}" y="{TY + 24}" width="76" height="{TH - 66}" fill="{SURF}"/>')
        b.append(sprite(face(kind), x + 44 - 18, TY + 40, 4, INK))
        b.append(f'<rect x="{x + 18}" y="{TY + TH - 32}" width="52" height="4" fill="{BG}" opacity=".5"/>')
    b.append(f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="10" fill="#FFFFFF" opacity="0">'
             f'<animate attributeName="opacity" values="0;0;.55;0;0" keyTimes="0;.86;.88;.94;1" dur="4s" repeatCount="indefinite"/></rect>')
    return "".join(b)


def th_canvas():
    b = [thumb_bg()]
    for x in range(TX + 20, TX + TW - 10, 20):
        for y in range(TY + 20, TY + TH - 10, 20):
            b.append(f'<rect x="{x}" y="{y}" width="2" height="2" fill="{INK}" opacity=".18"/>')
    d = (f"M{TX + 50} {TY + 120} C{TX + 90} {TY + 20} {TX + 140} {TY + 20} {TX + 170} {TY + 90} "
         f"S{TX + 240} {TY + 150} {TX + 280} {TY + 70} S{TX + 330} {TY + 40} {TX + 350} {TY + 60}")
    b.append(f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="7" stroke-linecap="square" '
             f'stroke-dasharray="520" stroke-dashoffset="520"><animate attributeName="stroke-dashoffset" '
             f'values="520;0;0" keyTimes="0;.7;1" dur="4s" repeatCount="indefinite"/></path>')
    b.append(sprite(PENCIL, TX + 350, TY + 32, 4, INK))
    b.append(t(TX + TW - 14, TY + TH - 12, "pinch = draw", 10, DIM, "end"))
    return "".join(b)


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > n:
            lines.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    return lines


def card(slug, idx, title, desc, tags, art):
    b = [f'<rect x=".5" y=".5" width="{CW - 1}" height="{CH - 1}" rx="16" fill="{BG}" stroke="{SURF}"/>',
         f'<g clip-path="url(#th)">{art()}</g>']
    defs = f'<clipPath id="th"><rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="10"/></clipPath>'
    b.append(f'<rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="10" fill="none" stroke="{INK}" stroke-opacity=".35"/>')
    b.append(ptext(title, TX + 2, 204, 3, INK))
    b.append(t(CW - 18, 222, f"{idx:02d}", 11, DIM, "end"))
    for i, line in enumerate(wrap(desc, 56)[:3]):
        b.append(t(TX + 2, 248 + i * 18, line, 11.5, DIM))
    b.append(t(TX + 2, CH - 26, " · ".join(tags), 10.5, INK, extra='opacity=".8"'))
    b.append(pill(CW - 96, CH - 44, 78, 26, "view ->", size=11))
    write(f"card-{slug}.svg", svg(CW, CH, "".join(b), defs, title=f"{title}: {desc}"))


# ---------------------------------------------------------------- private builds
def private():
    H = 250
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{SURF}"/>']
    tiles = [
        ("SIH26046", "clinical trials", "Trial-management system with a deterministic, auditable regulatory co-pilot.",
         "223 backend tests passing", "team · sih 2026"),
        ("SIH26055", "smart scan", "Reinforcement-learning scan strategy: double-DQN written from scratch in NumPy.",
         "simulation + ablations", "team · sih 2026"),
        ("F1 AI", "race strategy", "Tyre-degradation model + Monte Carlo pit-stop strategy ranking on FastF1 data.",
         "real timing data", "solo"),
    ]
    tw = (W - 48 - 24) / 3
    for i, (name, sub, desc, fact, who) in enumerate(tiles):
        x = 24 + i * (tw + 12)
        b.append(f'<rect x="{x}" y="24" width="{tw}" height="{H - 48}" rx="12" fill="{DEEP}" stroke="{INK}" stroke-opacity=".3"/>')
        b.append(ptext(name, x + 18, 42, 3, INK))
        b.append(t(x + 18, 86, sub, 11, AMBER))
        for k, line in enumerate(wrap(desc, 34)):
            b.append(t(x + 18, 112 + k * 17, line, 11, DIM))
        b.append(f'<rect x="{x + 18}" y="{H - 66}" width="8" height="8" fill="{TEAL}"/>')
        b.append(t(x + 32, H - 58, fact, 10.5, INK))
        b.append(t(x + 18, H - 38, who, 10, DIM, extra='opacity=".8"'))
        lock = [".###.", "#...#", "#...#", "#####", "##.##", "##.##", "#####"]
        b.append(sprite(lock, x + tw - 34, 42, 3, SURF))
    write("private.svg", svg(W, H, "".join(b), title="Private and team builds - walkthrough on request"))


# ---------------------------------------------------------------- toolkit
def toolkit():
    groups = [
        ("languages", ["python", "java", "typescript", "javascript", "sql"]),
        ("ai / ml", ["pandas", "numpy", "xgboost", "tensorflow", "mediapipe", "streamlit"]),
        ("frontend", ["react", "next.js", "vite", "tailwind", "recharts", "leaflet"]),
        ("backend", ["node.js", "express", "socket.io", "prisma", "postgres", "mongodb", "redis"]),
        ("ship", ["docker", "github actions", "git", "linux"]),
    ]
    row_h = 46
    H = 36 + len(groups) * row_h + 16
    b = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{SURF}"/>']
    for gi, (name, chips) in enumerate(groups):
        y = 30 + gi * row_h
        b.append(t(32, y + 19, name, 12, DIM))
        b.append(f'<rect x="32" y="{y + 26}" width="{len(name) * cw(12):g}" height="1" fill="{DIM}" opacity=".4"/>')
        x = 160
        for c in chips:
            w = len(c) * cw(12) + 24
            filled = gi == 0 and c in ("python", "java")
            b.append(pill(x, y, round(w), 28, c, filled, 12, 7))
            x += w + 10
    write("toolkit.svg", svg(W, H, "".join(b), title="Toolkit"))


# ---------------------------------------------------------------- contact + footer
def button(slug, text, icon):
    w = int(len(text) * cw(14) + 74)
    b = [f'<rect x=".5" y=".5" width="{w - 1}" height="47" rx="12" fill="{BG}" stroke="{INK}" stroke-opacity=".7"/>',
         sprite(icon, 18, 15, 2.4, INK), t(52, 29, text, 14, INK)]
    write(f"btn-{slug}.svg", svg(w, 48, "".join(b), title=text))


ENVELOPE = ["#########", "##.....##", "#.#...#.#", "#..#.#..#", "#...#...#", "#.......#", "#########"]
LINK_IN = ["#########", "#.#######", "#########", "#.#.#..##", "#.#..#.##", "#.#.##.##", "#########"]
OCTO = ["..#####..", ".#######.", "##.###.##", "#########", ".#######.", "..#.#.#..", ".#..#..#."]


def footer():
    H = 150
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{BG}"/>']
    rnd = random.Random(11)
    for i in range(30):
        b.append(f'<rect x="{rnd.randrange(20, W - 20)}" y="{rnd.randrange(14, 90)}" width="3" height="3" fill="{INK}" opacity=".3">'
                 f'<animate attributeName="opacity" values=".1;.6;.1" dur="{rnd.uniform(2, 5):.1f}s" repeatCount="indefinite"/></rect>')
    # horizon
    for x in range(0, W, 8):
        h = 4 + (x * 7 % 23) // 6 * 4
        b.append(f'<rect x="{x}" y="{H - 34 - h}" width="8" height="{h}" fill="{SURF}"/>')
    b.append(f'<rect x="0" y="{H - 34}" width="{W}" height="34" fill="{SURF}"/>')
    b.append(f'<g>{sprite(ROCKET, 90, 40, 4, INK)}{sprite(FLAME, 90, 92, 4, AMBER)}'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="2.4s" repeatCount="indefinite"/></g>')
    b.append(ptext("THANKS FOR SCROLLING", 200, 50, 3, INK))
    b.append(t(200, 92, "more pixels on the way. new builds land here first.", 12, DIM))
    b.append(t(W / 2, H - 13, "© riya panjwani", 10, INK, "middle", 'opacity=".55"'))
    write("footer.svg", svg(W, H, "".join(b), title="Thanks for scrolling"))


if __name__ == "__main__":
    hero()
    for slug, text in [("work", "featured work"), ("private", "behind the curtain"),
                       ("toolkit", "toolkit"), ("trail", "contribution trail"), ("contact", "say hi")]:
        label(slug, text)
    card("sentinel", 1, "SENTINEL",
         "Self-hosted uptime and error monitoring. Redis Streams feed a rule worker that opens incidents and alerts Slack, with a live dashboard.",
         ["typescript", "redis streams", "postgres", "docker"], th_sentinel)
    card("crm", 2, "CRM SALES",
         "Sales CRM with rep and manager roles, a lead-to-deal stage pipeline and transactional lead conversion.",
         ["typescript", "express", "prisma", "postgres"], th_crm)
    card("route", 3, "SAFE ROUTE",
         "Ranks routes by a safety score built from weather and live conditions, on a Leaflet map with real-time updates.",
         ["react", "node.js", "socket.io", "leaflet"], th_route)
    card("vibecheck", 4, "VIBE CHECK",
         "Sentiment dashboard for a subreddit: scores post titles, sorts the mood and charts the split.",
         ["react", "vite", "afinn-165", "recharts"], th_vibe)
    card("vibebooth", 5, "VIBEBOOTH",
         "In-browser photobooth: camera capture, face-mesh filters and custom photo strips you can download.",
         ["react", "vite", "mediapipe", "tailwind"], th_booth)
    card("aicanvas", 6, "AI CANVAS",
         "Hands-free drawing: webcam hand tracking turns a pinch into a brush stroke.",
         ["javascript", "canvas", "mediapipe"], th_canvas)
    private()
    toolkit()
    button("email", "email", ENVELOPE)
    button("linkedin", "linkedin", LINK_IN)
    button("github", "github", OCTO)
    footer()
