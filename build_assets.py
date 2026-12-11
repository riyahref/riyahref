"""Generates the "dusk bento" SVG assets for the profile README.

Run:  python build_assets.py      (writes ./assets/*.svg)
"""
import os
import random
from xml.sax.saxutils import escape as esc

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

BG, CARD, LINE = "#09090C", "#0E0E13", "#24242E"
TEXT, SUB, MUTED = "#ECEAF5", "#9C98B0", "#6B6880"
LAV, BLUE, ROSE, GREEN, TEAL, PEACH = "#B69CFF", "#7AA2F7", "#E58FA8", "#9ECE6A", "#73DACA", "#F2A679"
SANS = "Inter,'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',Consolas,monospace"
W = 880


def svg(w, h, body, defs="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{SANS}" role="img"><title>{esc(title)}</title><defs>{defs}</defs>{body}</svg>\n')


def t(x, y, s, size=13, fill=TEXT, anchor="start", weight=400, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{esc(s)}</text>')


def caps(x, y, s, size=10.5, fill=MUTED, anchor="start"):
    return t(x, y, s.upper(), size, fill, anchor, 600, 'letter-spacing="2.2"')


def tw(s, size, k=0.56):
    return len(s) * size * k


def glow(fid, blur=38):
    return (f'<filter id="{fid}" x="-100%" y="-100%" width="300%" height="300%">'
            f'<feGaussianBlur stdDeviation="{blur}"/></filter>')


def chip(x, y, label, color=SUB, size=11.5, h=26, fill="#15151C", stroke=LINE):
    w = tw(label, size) + 26
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}"/>'
            + t(x + w / 2, y + h / 2 + size * 0.36, label, size, color, "middle", 500)), w


def blink():
    return '<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/>'


def wrap(s, n):
    out, cur = [], ""
    for w_ in s.split():
        if len(cur) + len(w_) + 1 > n:
            out.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    return out + [cur]


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print(f"{name:24s} {len(content) / 1024:5.1f} KB")


# ------------------------------------------------------------------ hero
def ridge(rnd, base, amp, rough, peak=None):
    n = 64
    ys = [base + rnd.uniform(-amp, amp) for _ in range(n + 1)]
    for _ in range(3):  # smooth
        ys = [ys[0]] + [(ys[i - 1] + 2 * ys[i] + ys[i + 1]) / 4 for i in range(1, n)] + [ys[-1]]
    ys = [y + rnd.uniform(-rough, rough) for y in ys]
    if peak:
        px, ph, pw = peak
        for i in range(n + 1):
            x = i * W / n
            d = abs(x - px) / pw
            if d < 1:
                ys[i] = min(ys[i], base - ph * (1 - d) ** 1.4)
    pts = " ".join(f"L{i * W / n:.1f} {y:.1f}" for i, y in enumerate(ys))
    return f"M0 400 {pts} L{W} 400 Z"


def hero():
    H, BH = 360, 360
    rnd = random.Random(5)
    defs = ('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#140B22"/><stop offset=".45" stop-color="#4A2B6B"/>'
            '<stop offset=".72" stop-color="#B66FB4"/><stop offset="1" stop-color="#6B4A8C"/></linearGradient>'
            '<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7C9F0" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#E7C9F0" stop-opacity=".22"/></linearGradient>'
            '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="#09090C" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#09090C" stop-opacity=".92"/></linearGradient>'
            f'<clipPath id="c"><rect width="{W}" height="{BH}" rx="20"/></clipPath>')
    b = [f'<g clip-path="url(#c)"><rect width="{W}" height="{BH}" fill="url(#sky)"/>']
    for _ in range(40):
        b.append(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(4, 120):.0f}" r="{rnd.choice([.6, .8, 1.1])}" fill="#fff" '
                 f'opacity="{rnd.uniform(.2, .7):.2f}"><animate attributeName="opacity" values=".15;.8;.15" '
                 f'dur="{rnd.uniform(3, 7):.1f}s" repeatCount="indefinite"/></circle>')
    layers = [(205, 10, 4, "#7A5294", (300, 70, 150)), (225, 14, 4, "#5E3D7C", None),
              (245, 18, 5, "#45295F", None), (268, 20, 6, "#311D46", None), (295, 22, 6, "#1E1230", None)]
    for i, (base, amp, rough, col, peak) in enumerate(layers):
        b.append(f'<path d="{ridge(rnd, base, amp, rough, peak)}" fill="{col}"/>')
        if i < 4:
            b.append(f'<rect y="{base - 30}" width="{W}" height="60" fill="url(#mist)">'
                     f'<animateTransform attributeName="transform" type="translate" values="0 0;-12 0;0 0" '
                     f'dur="{14 + i * 4}s" repeatCount="indefinite"/></rect>')
    b.append(f'<rect width="{W}" height="{BH}" fill="url(#fade)"/></g>')
    b.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{BH - 1}" rx="20" fill="none" stroke="#ffffff" stroke-opacity=".08"/>')
    b.append(t(W / 2, 120, "riya panjwani", 54, "#F6F1FF", "middle", 600, 'letter-spacing="-1.5"'))
    b.append(caps(W / 2, 156, "ai / ml  ·  full-stack  ·  backend", 12, "#E5D6F5", "middle"))
    chips = ["always building", "open to internships", "bhopal, india"]
    widths = [tw(c, 11.5) + 26 for c in chips]
    x = W / 2 - (sum(widths) + 10 * (len(chips) - 1)) / 2
    for c in chips:
        s, w = chip(x, 300, c, "#E5D6F5", fill="#0E0A16", stroke="#ffffff22")
        b.append(f'<g opacity=".95">{s}</g>')
        x += w + 10
    write("hero.svg", svg(W, H, "".join(b), defs, "Riya Panjwani - AI/ML, full-stack, backend"))


# ------------------------------------------------------------------ cards
def card(x, y, w, h, accent=None, blob=None, rx=16):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{CARD}" stroke="{LINE}"/>'
    if blob:
        cid = f"k{x}_{y}"
        bx, by, r, col, op = blob
        s = (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath>' + s +
             f'<g clip-path="url(#{cid})"><circle cx="{x + bx}" cy="{y + by}" r="{r}" fill="{col}" opacity="{op}" filter="url(#g)"/></g>')
    if accent:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{accent}" stroke-opacity=".55"/>'
    return s


def about():
    H = 270
    b = [card(0, 0, 584, H, blob=(520, 40, 120, LAV, .35))]
    b.append(caps(30, 40, "about"))
    b.append(t(30, 82, "Building practical AI", 30, TEXT, weight=600, extra='letter-spacing="-.6"'))
    b.append(t(30, 118, "that actually ships.", 30, TEXT, weight=600, extra='letter-spacing="-.6"'))
    para = ("AI/ML student from Bhopal. I like taking an idea from a notebook to a real product: "
            "APIs, dashboards, real-time apps and a bit of computer vision. Java for DSA, Python for ML, TypeScript for everything else.")
    for i, line in enumerate(wrap(para, 70)):
        b.append(t(30, 156 + i * 21, line, 13.5, SUB))
    b.append(t(30, 240, "> open to internships & collaborations", 12.5, LAV, extra=f'font-family="{MONO}"'))
    b.append(f'<rect x="{30 + len("> open to internships & collaborations") * 7.55:.0f}" y="229" width="8" height="14" fill="{LAV}">{blink()}</rect>')
    # right stack
    x, w, h = 600, 280, (H - 14) / 2
    b.append(card(x, 0, w, h, blob=(230, 30, 70, ROSE, .45)))
    b.append(caps(x + 24, 34, "always learning"))
    b.append(t(x + 24, 72, "distributed systems,", 17, TEXT, weight=600))
    b.append(t(x + 24, 96, "RL & system design", 17, TEXT, weight=600))
    b.append(sparkle(x + w - 40, 38, ROSE))
    y2 = h + 14
    b.append(card(x, y2, w, h, blob=(230, 100, 70, PEACH, .4)))
    b.append(caps(x + 24, y2 + 34, "currently"))
    b.append(t(x + 24, y2 + 72, "shipping sentinel:", 17, TEXT, weight=600))
    b.append(t(x + 24, y2 + 96, "uptime + error monitoring", 13.5, SUB))
    b.append(f'<circle cx="{x + w - 36}" cy="{y2 + 30}" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>')
    write("about.svg", svg(W, H, "".join(b), glow("g"), "About: building practical AI that actually ships"))


def sparkle(cx, cy, col, r=10):
    return (f'<path d="M{cx} {cy - r} Q{cx + 2} {cy - 2} {cx + r} {cy} Q{cx + 2} {cy + 2} {cx} {cy + r} '
            f'Q{cx - 2} {cy + 2} {cx - r} {cy} Q{cx - 2} {cy - 2} {cx} {cy - r}Z" fill="{col}">'
            f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};90 {cx} {cy}" dur="6s" repeatCount="indefinite"/></path>')


def panel(x, y, w, h, accent, title, icon, rows, kind):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{CARD}" stroke="{accent}" stroke-opacity=".6"/>',
         f'<path d="M{x} {y + 12} a12 12 0 0 1 12 -12 H{x + w - 12} a12 12 0 0 1 12 12 V{y + 40} H{x} Z" fill="{accent}" fill-opacity=".09"/>',
         f'<line x1="{x}" y1="{y + 40}" x2="{x + w}" y2="{y + 40}" stroke="{accent}" stroke-opacity=".35" stroke-dasharray="3 3"/>',
         t(x + 16, y + 26, icon, 13, accent, weight=700), t(x + 36, y + 26, title, 13, accent, weight=600)]
    for i, row in enumerate(rows):
        ry = y + 68 + i * 30
        if kind == "check":
            done, tag, text = row
            s.append(f'<rect x="{x + 16}" y="{ry - 11}" width="13" height="13" rx="3" fill="{accent if done else "none"}" '
                     f'fill-opacity="{.85 if done else 0}" stroke="{accent if done else MUTED}"/>')
            if done:
                s.append(f'<path d="M{x + 19} {ry - 4.5} l3 3 l5 -6" fill="none" stroke="{CARD}" stroke-width="2"/>')
            cw_ = tw(tag, 10.5) + 16
            s.append(f'<rect x="{x + 38}" y="{ry - 13}" width="{cw_:g}" height="18" rx="9" fill="{accent}" fill-opacity=".14"/>')
            s.append(t(x + 38 + cw_ / 2, ry, tag, 10.5, accent, "middle", 600))
            s.append(t(x + 46 + cw_, ry, text, 12.5, SUB))
        else:
            s.append(f'<circle cx="{x + 21}" cy="{ry - 4}" r="2.5" fill="{accent}"/>')
            head, rest = row
            s.append(f'<text x="{x + 34}" y="{ry}" font-size="12.5"><tspan fill="{TEXT}" font-weight="600">{esc(head)}</tspan>'
                     f'<tspan fill="{SUB}"> {esc(rest)}</tspan></text>')
    return "".join(s)


def now():
    H = 380
    w3 = (W - 24) / 3
    b = [panel(0, 0, w3, 170, BLUE, "building", "▣", [
        (False, "sentinel", "README + clean build"), (False, "crm", "CI with postgres"),
        (False, "f1 ai", "smoke tests")], "check"),
        panel(w3 + 12, 0, w3, 170, LAV, "learning", "≡", [
            ("distributed", "systems + queues"), ("reinforcement", "learning"), ("system", "design")], "dot"),
        panel(2 * (w3 + 12), 0, w3, 170, ROSE, "highlights", "✦", [
            ("SIH 2026", "· 2 team entries"), ("GSSoC 2026", "· contributor"), ("223 tests", "· trials backend")], "dot")]
    w2 = (W - 12) / 2
    b.append(panel(0, 184, w2, 140, GREEN, "open source", "✓", [
        (True, "ecoloop", "mobile + tablet fixes · merged"),
        (False, "super-productivity", "sync base url · open")], "check"))
    b.append(panel(w2 + 12, 184, w2, 140, TEAL, "side quests", "◍", [
        ("webcam → paintbrush", "with hand tracking"), ("f1 pit strategy", "Monte Carlo sims"),
        ("photobooth", "with face-mesh filters")], "dot"))
    b.append(t(W / 2, 360, "updated dec 2026", 10.5, MUTED, "middle", extra='letter-spacing="1"'))
    write("now.svg", svg(W, H, "".join(b), title="Right now: building, learning, highlights, open source, side quests"))


PROJECTS = [
    ("sentinel", "Sentinel", "observability", BLUE,
     "Self-hosted uptime + error monitoring. Redis Streams feed a rule worker that opens incidents and pings Slack.",
     ["TypeScript", "Redis", "Postgres", "Docker"]),
    ("crm", "CRM Sales", "business logic", PEACH,
     "Sales CRM with rep / manager roles, a stage pipeline and transactional lead-to-deal conversion.",
     ["TypeScript", "Express", "Prisma", "Postgres"]),
    ("route", "Safe Route", "real-time · maps", TEAL,
     "Ranks routes by a safety score from weather and live conditions, on a Leaflet map with live updates.",
     ["React", "Node", "Socket.IO", "Leaflet"]),
    ("vibecheck", "Vibe Check", "data viz", ROSE,
     "Sentiment dashboard for any subreddit: scores post titles, sorts the mood and charts the split.",
     ["React", "Vite", "AFINN-165", "Recharts"]),
    ("vibebooth", "VibeBooth", "computer vision", LAV,
     "In-browser photobooth with camera capture, face-mesh filters and downloadable photo strips.",
     ["React", "MediaPipe", "Tailwind"]),
    ("aicanvas", "AI Canvas", "gesture input", GREEN,
     "Hands-free drawing: webcam hand tracking turns a pinch into a brush stroke.",
     ["JavaScript", "Canvas", "MediaPipe"]),
]


def project(i, slug, name, kind, accent, desc, tags):
    CW, CH = 434, 214
    b = [card(0, 0, CW, CH, blob=(CW - 40, 10, 90, accent, .42))]
    b.append(caps(24, 36, f"{i:02d}  ·  {kind}", 10.5, SUB))
    b.append(t(24, 76, name, 25, TEXT, weight=600, extra='letter-spacing="-.4"'))
    b.append(f'<path d="M{CW - 44} 62 l12 -12 M{CW - 42} 50 h10 v10" stroke="{TEXT}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    for k, line in enumerate(wrap(desc, 58)[:3]):
        b.append(t(24, 108 + k * 20, line, 13, SUB))
    x = 24
    for tag in tags:
        s, w = chip(x, CH - 46, tag, accent, 11, 24)
        b.append(s)
        x += w + 8
    write(f"p-{slug}.svg", svg(CW, CH, "".join(b), glow("g", 34), f"{name}: {desc}"))


def stack():
    rows = [["Python", "Java", "TypeScript", "JavaScript", "SQL"],
            ["Pandas", "NumPy", "XGBoost", "TensorFlow", "MediaPipe", "Streamlit"],
            ["React", "Next.js", "Tailwind", "Node.js", "Express", "Socket.IO"],
            ["Postgres", "Prisma", "MongoDB", "Redis", "Docker", "GitHub Actions"]]
    H = 30 + len(rows) * 38 + 20
    b = [card(0, 0, W, H, blob=(120, H, 160, LAV, .22)),
         f'<g clip-path="url(#k0_0)"><circle cx="{W - 120}" cy="0" r="150" fill="{BLUE}" opacity=".16" filter="url(#g)"/></g>',
         ]
    for r, row in enumerate(rows):
        widths = [tw(c, 12) + 26 for c in row]
        x = W / 2 - (sum(widths) + 10 * (len(row) - 1)) / 2
        for c in row:
            s, w = chip(x, 32 + r * 38, c, TEXT if r == 0 else SUB, 12, 28)
            b.append(s)
            x += w + 10
    write("stack.svg", svg(W, H, "".join(b), glow("g", 50), "Stack"))


def label(slug, text):
    H = 44
    w = tw(text, 11) + len(text) * 2.2 + 40
    b = [f'<line x1="0" y1="22" x2="{W / 2 - w / 2:g}" y2="22" stroke="{LAV}" stroke-opacity=".45"/>',
         f'<line x1="{W / 2 + w / 2:g}" y1="22" x2="{W}" y2="22" stroke="{LAV}" stroke-opacity=".45"/>',
         caps(W / 2, 26, text, 11, "#8E88A8", "middle")]
    write(f"label-{slug}.svg", svg(W, H, "".join(b), title=text))


def button(slug, text, color, icon):
    w = tw(text, 13) + 64
    b = [f'<rect x=".75" y=".75" width="{w - 1.5:g}" height="40.5" rx="20.25" fill="{CARD}" stroke="{color}" stroke-opacity=".75" stroke-width="1.2"/>',
         f'<g transform="translate(18 12)" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon}</g>',
         t(44, 26, text, 13, TEXT, weight=500)]
    write(f"btn-{slug}.svg", svg(w, 42, "".join(b), title=text))


ICONS = {
    "github": '<path d="M9 1a8 8 0 0 0-2.5 15.6c.4 0 .5-.2.5-.4v-1.5c-2.2.5-2.7-1-2.7-1-.4-.9-.9-1.2-.9-1.2-.7-.5.1-.5.1-.5.8.1 1.2.8 1.2.8.7 1.2 1.9.9 2.3.7.1-.5.3-.9.5-1.1-1.8-.2-3.7-.9-3.7-4 0-.9.3-1.6.8-2.1-.1-.2-.4-1 .1-2.1 0 0 .7-.2 2.2.8a7.5 7.5 0 0 1 4 0c1.5-1 2.2-.8 2.2-.8.4 1.1.2 1.9.1 2.1.5.6.8 1.3.8 2.1 0 3.1-1.9 3.8-3.7 4 .3.3.6.8.6 1.5v2.2c0 .2.1.5.6.4A8 8 0 0 0 9 1z"/>',
    "linkedin": '<rect x="1" y="1" width="16" height="16" rx="3"/><path d="M5 7.5v5.5M5 4.8v.1M8.5 13V7.5M8.5 10c0-1.5 1-2.5 2.2-2.5S13 8.3 13 10v3"/>',
    "email": '<rect x="1" y="3" width="16" height="12" rx="2.5"/><path d="M2 4.5l7 5.5 7-5.5"/>',
}


def footer():
    b = [f'<line x1="0" y1="20" x2="{W}" y2="20" stroke="{LAV}" stroke-opacity=".3"/>',
         sparkle(W / 2, 20, LAV, 7),
         t(W / 2, 54, "thanks for stopping by", 12, "#8E88A8", "middle", 500, 'letter-spacing="1.5"')]
    write("footer.svg", svg(W, 66, "".join(b), title="thanks for stopping by"))


if __name__ == "__main__":
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))
    hero()
    about()
    now()
    for i, p in enumerate(PROJECTS, 1):
        project(i, *p)
    stack()
    for slug, text in [("now", "right now"), ("work", "featured projects"), ("stack", "toolkit"), ("connect", "connect")]:
        label(slug, text)
    button("github", "GitHub", "#D6D3E6", ICONS["github"].replace("<path ", '<path fill="#D6D3E6" stroke="none" '))
    button("linkedin", "LinkedIn", BLUE, ICONS["linkedin"])
    button("email", "Email", ROSE, ICONS["email"])
    footer()
