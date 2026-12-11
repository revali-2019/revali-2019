#!/usr/bin/env python3
"""Build the animated SVG cards for the GitHub profile README.

Run:  python3 tools/build_cards.py   (writes assets/*.svg)
Each card is plain SVG + CSS animation (GitHub shows SVG in <img> and plays CSS
animation, but runs no scripts). Motion stops for prefers-reduced-motion.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

BG, EDGE, INK, MUTED, DIM = "#0e1522", "#25324a", "#f3f5f9", "#a6b1c6", "#5d6a82"
AMBER, TEAL, GREEN, BLUE, VIOLET, ROSE = "#f2b34a", "#3fc1b0", "#5fd08a", "#6aa8ff", "#a78bfa", "#f07a8a"

BASE_CSS = f"""
text {{ font-family: {SANS}; }}
.mono {{ font-family: {MONO}; letter-spacing: .08em; }}
.blink {{ animation: blink 2.4s ease-in-out infinite; }}
.flow {{ stroke-dasharray: 4 7; animation: flow 1.6s linear infinite; }}
.flowslow {{ stroke-dasharray: 3 9; animation: flow 3s linear infinite; }}
@keyframes blink {{ 0%,100% {{ opacity: 1 }} 50% {{ opacity: .25 }} }}
@keyframes flow {{ to {{ stroke-dashoffset: -22 }} }}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
"""

STATUS = {
    "live": (GREEN, "Live"),
    "award": (AMBER, "Live · 2nd place, Supabase Builder Day NYC"),
    "hack": (GREEN, "Built at Agentic Finance Hack NYC"),
    "private": (BLUE, "In daily use · private repo"),
    "prod": (TEAL, "Ran in production"),
    "still": (TEAL, "Still in production today"),
}


def svg(w, h, body, css="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f"<style>{BASE_CSS}{css}</style>{body}</svg>")


def card(name, num, status, title, lines, metrics, visual, css="", alt=""):
    """1000x230 case card: tab, status, title, 2-line pitch, two metrics, visual on the right."""
    color, label = STATUS[status]
    b = [f'<rect x="1" y="13" width="998" height="216" rx="14" fill="{BG}" stroke="{EDGE}"/>',
         # folder tab
         f'<path d="M24 14 v-6 a7 7 0 0 1 7-7 h112 a7 7 0 0 1 7 7 v6" fill="{BG}" stroke="{EDGE}"/>',
         f'<rect x="25" y="10" width="124" height="8" fill="{BG}"/>',
         f'<text x="38" y="20" class="mono" font-size="11" fill="{AMBER}">CASE {num:03d}</text>',
         f'<circle cx="44" cy="50" r="5" fill="{color}" class="blink"/>',
         f'<text x="57" y="54.5" font-size="13" fill="{color}">{escape(label)}</text>',
         f'<text x="36" y="92" font-size="29" font-weight="700" fill="{INK}">{escape(title)}</text>']
    for i, ln in enumerate(lines):
        b.append(f'<text x="36" y="{122 + i * 21}" font-size="15.5" fill="{MUTED}">{escape(ln)}</text>')
    x = 36
    for big, small in metrics:
        b.append(f'<text x="{x}" y="200" font-size="23" font-weight="700" fill="{INK}">{escape(big)}</text>')
        bw = sum(20 if ch in "%W@" else 15 for ch in big) + 8
        b.append(f'<text x="{x + bw}" y="200" font-size="13" fill="{MUTED}">{escape(small)}</text>')
        x += bw + len(small) * 7 + 34
    b.append(f'<line x1="600" y1="36" x2="600" y2="208" stroke="{EDGE}"/>')
    b.append(visual)
    (OUT / f"{name}.svg").write_text(svg(1000, 230, "".join(b), css, alt or f"{title}: {' '.join(lines)}"))


# ---------- visuals (right side, x 620..980, y 30..215) ----------

def v_diary():
    items = [("Moment · photo", VIOLET), ("Commit · feat: passkey", GREEN), ("Voice note · 0:42", AMBER),
             ("Met · badge scanned", TEAL), ("Ask AI · what did I fix?", BLUE)]
    b = [f'<rect x="640" y="32" width="150" height="184" rx="18" fill="#141d2e" stroke="{EDGE}"/>',
         f'<rect x="690" y="39" width="50" height="5" rx="2.5" fill="{EDGE}"/>']
    for i, (t, c) in enumerate(items):
        y = 54 + i * 31
        b.append(f'<g class="it" style="animation-delay:{i * 0.9}s"><rect x="651" y="{y}" width="128" height="25" rx="6" fill="#1b263a"/>'
                 f'<circle cx="661" cy="{y + 12.5}" r="3.5" fill="{c}"/><text x="670" y="{y + 16.5}" font-size="9.5" fill="{INK}">{escape(t)}</text></g>')
    # medal
    b.append('<g transform="translate(880 92)">'
             f'<path d="M-16 -46 L-6 -18 M16 -46 L6 -18" stroke="{BLUE}" stroke-width="7"/>'
             '<circle r="30" fill="#c9d1dc"/><circle r="24" fill="#aeb8c6" stroke="#e6ebf2" stroke-width="2"/>'
             '<text y="10" text-anchor="middle" font-size="28" font-weight="800" fill="#3b4658">2</text></g>'
             f'<text x="880" y="152" text-anchor="middle" font-size="12" fill="{MUTED}">Builder Day NYC</text>'
             f'<text x="880" y="170" text-anchor="middle" class="mono" font-size="10" fill="{DIM}">18 COMMITS · 90 MIN</text>')
    css = ".it{animation:pop 6s ease-out infinite both}@keyframes pop{0%{opacity:0;transform:translateY(6px)}8%,85%{opacity:1;transform:none}100%{opacity:0}}"
    return "".join(b), css


def v_guard():
    b = [f'<line x1="630" y1="122" x2="975" y2="122" stroke="{EDGE}" stroke-width="2"/>',
         f'<rect x="800" y="78" width="16" height="88" rx="4" fill="#1b263a" stroke="{AMBER}"/>',
         f'<text x="808" y="68" text-anchor="middle" class="mono" font-size="10" fill="{AMBER}">LIMITS IN CODE</text>',
         f'<text x="650" y="104" font-size="11" fill="{MUTED}">agent orders</text>',
         f'<text x="900" y="104" text-anchor="middle" font-size="11" fill="{MUTED}">executed</text>']
    for i in range(4):
        b.append(f'<circle cx="640" cy="122" r="6" fill="{GREEN}" class="ord" style="animation-delay:{i * 1.1}s"/>')
    b.append(f'<circle cx="640" cy="122" r="12" fill="{ROSE}" class="big"/>')
    b.append(f'<g class="fid"><rect x="760" y="176" width="96" height="30" rx="8" fill="#1b263a" stroke="{ROSE}"/>'
             f'<text x="808" y="196" text-anchor="middle" font-size="12" fill="{INK}">Face ID?</text></g>')
    css = (".ord{animation:go 4.4s linear infinite both}@keyframes go{0%{opacity:0;transform:translateX(0)}5%{opacity:1}90%{opacity:1}100%{opacity:0;transform:translateX(330px)}}"
           ".big{animation:hold 4.4s ease-in-out infinite}@keyframes hold{0%{transform:translateX(0)}35%,100%{transform:translateX(145px)}}"
           ".fid{animation:blink 1.4s ease-in-out infinite}")
    return "".join(b), css


def v_fleet():
    """Captain in the middle: agent desks on the left, brokers and data on the right."""
    cx, cy = 792, 116
    desks = ["trader", "portfolio management", "risk desk", "real-time market analyzer", "quant desk"]
    links = [("Schwab", BLUE), ("Fidelity", BLUE), ("Alpaca", BLUE), ("Data Services", TEAL)]
    b = [f'<text x="670" y="33" text-anchor="middle" class="mono" font-size="9" fill="{DIM}">AGENT DESKS</text>',
         f'<text x="905" y="33" text-anchor="middle" class="mono" font-size="9" fill="{DIM}">BROKERS + DATA</text>']
    for i, n in enumerate(desks):
        y = 54 + i * 31
        b.append(f'<path d="M732 {y} C 754 {y} 754 {cy} {cx - 28} {cy}" stroke="{EDGE}" fill="none"/>'
                 f'<path d="M732 {y} C 754 {y} 754 {cy} {cx - 28} {cy}" stroke="{TEAL}" fill="none" class="flow" style="animation-delay:{i * .25}s"/>'
                 f'<rect x="608" y="{y - 11}" width="124" height="22" rx="11" fill="#1b263a" stroke="{EDGE}"/>'
                 f'<text x="670" y="{y + 3.5}" text-anchor="middle" font-size="9.5" fill="{INK}">{n}</text>')
    for i, (n, c) in enumerate(links):
        y = 58 + i * 39
        b.append(f'<path d="M{cx + 28} {cy} C 836 {cy} 836 {y} 852 {y}" stroke="{EDGE}" fill="none"/>'
                 f'<path d="M{cx + 28} {cy} C 836 {cy} 836 {y} 852 {y}" stroke="{c}" fill="none" class="flow" style="animation-delay:{i * .25}s"/>'
                 f'<rect x="852" y="{y - 12}" width="106" height="24" rx="12" fill="#1b263a" stroke="{c}"/>'
                 f'<circle cx="866" cy="{y}" r="3" fill="{c}" class="blink"/>'
                 f'<text x="876" y="{y + 4}" font-size="11" font-weight="600" fill="{INK}">{n}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="28" fill="#1b263a" stroke="{AMBER}" stroke-width="2"/>'
             f'<circle cx="{cx}" cy="{cy}" r="28" fill="none" stroke="{AMBER}" class="ring"/>'
             f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="{AMBER}">captain</text>')
    css = ".ring{transform-box:fill-box;transform-origin:center;animation:ring 2.6s ease-out infinite}@keyframes ring{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(1.9)}}"
    return "".join(b), css


def v_kriti():
    import random
    random.seed(7)
    b = [f'<rect x="625" y="36" width="350" height="150" rx="10" fill="#141d2e" stroke="{EDGE}"/>']
    for i in range(58):
        h = 8 + random.random() * 46
        b.append(f'<rect x="{638 + i * 5.6:.1f}" y="{88 - h / 2:.1f}" width="3" height="{h:.1f}" rx="1.5" fill="{VIOLET}" opacity=".75"/>')
    b.append(f'<line x1="638" y1="56" x2="638" y2="120" stroke="{AMBER}" stroke-width="2" class="ph"/>')
    words = ["line 1", "line 2", "line 3"]
    for i, w in enumerate(words):
        y = 138 + i * 0  # single lyric row with moving highlight
    b.append(f'<rect x="645" y="133" width="310" height="34" rx="6" fill="#1b263a"/>'
             f'<rect x="645" y="133" width="310" height="34" rx="6" fill="{VIOLET}" opacity=".35" class="hl"/>'
             f'<text x="800" y="155" text-anchor="middle" font-size="13" fill="{INK}">lyrics timed to the singing, line by line</text>')
    b.append(f'<g transform="translate(625 196)"><rect width="78" height="22" rx="5" fill="#1b263a" stroke="{EDGE}"/>'
             f'<text x="39" y="15" text-anchor="middle" class="mono" font-size="9.5" fill="{MUTED}">1080p MP4</text></g>'
             f'<g transform="translate(711 196)"><rect width="66" height="22" rx="5" fill="#1b263a" stroke="{EDGE}"/>'
             f'<text x="33" y="15" text-anchor="middle" class="mono" font-size="9.5" fill="{MUTED}">SHORTS</text></g>'
             f'<g transform="translate(785 196)"><rect width="88" height="22" rx="5" fill="#1b263a" stroke="{ROSE}"/>'
             f'<text x="44" y="15" text-anchor="middle" class="mono" font-size="9.5" fill="{ROSE}">▶ YOUTUBE</text></g>')
    css = (".ph{animation:sweep 6s linear infinite}@keyframes sweep{to{transform:translateX(322px)}}"
           ".hl{transform-box:fill-box;transform-origin:left;animation:grow 6s linear infinite}@keyframes grow{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}")
    return "".join(b), css


def v_isai():
    b = [f'<text x="628" y="66" font-size="11" fill="{MUTED}">home recording</text>',
         f'<path d="M628 122 C 680 122 690 122 730 122" stroke="{INK}" stroke-width="2" fill="none"/>',
         f'<path d="M730 122 C 760 122 770 72 820 72 L975 72" stroke="{AMBER}" stroke-width="2.5" fill="none" class="flow"/>',
         f'<path d="M730 122 C 760 122 770 172 820 172 L975 172" stroke="{TEAL}" stroke-width="2.5" fill="none" class="flow"/>',
         f'<text x="975" y="62" text-anchor="end" font-size="12" fill="{AMBER}">voice, cleaned and tuned</text>',
         f'<text x="975" y="194" text-anchor="end" font-size="12" fill="{TEAL}">tambura · mridangam · ghatam</text>']
    import math
    for i in range(18):
        h = 6 + 14 * abs(math.sin(i * 1.3))
        b.append(f'<rect x="{632 + i * 5}" y="{122 - h / 2:.1f}" width="2.4" height="{h:.1f}" fill="{INK}" opacity=".7"/>')
    b.append(f'<circle cx="730" cy="122" r="16" fill="#1b263a" stroke="{VIOLET}"/>'
             f'<text x="730" y="126" text-anchor="middle" class="mono" font-size="10" fill="{VIOLET}">Sa</text>'
             f'<circle cx="730" cy="122" r="16" fill="none" stroke="{VIOLET}" class="ring"/>')
    css = ".ring{transform-box:fill-box;transform-origin:center;animation:ring 2.2s ease-out infinite}@keyframes ring{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(2.2)}}"
    return "".join(b), css


def v_commerce():
    pts = [(630, 180), (665, 172), (700, 175), (735, 150), (770, 158), (805, 112), (840, 126), (875, 60), (910, 92), (945, 140), (975, 150)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    b = [f'<path d="{d} L975 200 L630 200 Z" fill="{TEAL}" opacity=".12"/>',
         f'<path d="{d}" stroke="{TEAL}" stroke-width="2.5" fill="none"/>',
         f'<path d="{d}" stroke="#bff3ea" stroke-width="2.5" fill="none" class="flow"/>',
         f'<circle cx="875" cy="60" r="5" fill="{AMBER}" class="blink"/>',
         f'<text x="868" y="46" text-anchor="end" font-size="12" fill="{AMBER}">peak ~4,000 orders/min</text>',
         f'<line x1="630" y1="200" x2="975" y2="200" stroke="{EDGE}"/>',
         f'<text x="630" y="218" class="mono" font-size="9.5" fill="{DIM}">GAME DAY</text>',
         f'<text x="975" y="218" text-anchor="end" class="mono" font-size="9.5" fill="{DIM}">ORDER FLOW</text>']
    return "".join(b), ""


def v_onboard():
    b = [f'<text x="630" y="70" font-size="12" fill="{MUTED}">partner onboarding, before</text>',
         f'<rect x="630" y="80" width="340" height="22" rx="5" fill="#1b263a"/>',
         f'<rect x="630" y="80" width="340" height="22" rx="5" fill="{ROSE}" opacity=".55"/>',
         f'<text x="960" y="96" text-anchor="end" font-size="12" font-weight="700" fill="{INK}">4 weeks</text>',
         f'<text x="630" y="138" font-size="12" fill="{MUTED}">after: canonical model + stateless edge transforms</text>',
         f'<rect x="630" y="148" width="340" height="22" rx="5" fill="#1b263a"/>',
         f'<rect x="630" y="148" width="340" height="22" rx="5" fill="{GREEN}" class="shrink"/>',
         f'<text x="662" y="164" font-size="12" font-weight="700" fill="{BG}" class="lbl">2 days</text>',
         f'<text x="630" y="200" class="mono" font-size="9.5" fill="{DIM}">40 3PLS · 90 DROPSHIP VENDORS · EDI + API</text>']
    css = (".shrink{transform-box:fill-box;transform-origin:left;animation:shr 5s ease-in-out infinite}"
           "@keyframes shr{0%,15%{transform:scaleX(1)}55%,100%{transform:scaleX(.07)}}"
           ".lbl{animation:lb 5s ease-in-out infinite both}@keyframes lb{0%,50%{opacity:0}60%,100%{opacity:1}}")
    return "".join(b), css.replace("fill=\"{BG}\"", "")


def v_mdm():
    import math
    cx, cy = 795, 122
    spokes = ["250+ sites", "products", "teams & players", "leagues", "vendors & brands", "NCAA tools"]
    b = []
    for i, n in enumerate(spokes):
        a = -math.pi / 2 + i * 2 * math.pi / len(spokes)
        x, y = cx + 140 * math.cos(a), cy + 78 * math.sin(a)
        c = AMBER if n == "NCAA tools" else TEAL
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{c}" class="flowslow" style="animation-delay:{i * .3}s"/>'
                 f'<rect x="{x - 52:.0f}" y="{y - 11:.0f}" width="104" height="22" rx="11" fill="#1b263a" stroke="{EDGE}"/>'
                 f'<text x="{x:.0f}" y="{y + 4:.0f}" text-anchor="middle" font-size="10.5" fill="{INK}">{escape(n)}</text>')
    b.append(f'<rect x="{cx - 34}" y="{cy - 17}" width="68" height="34" rx="8" fill="#1b263a" stroke="{AMBER}" stroke-width="2"/>'
             f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" class="mono" font-size="12" font-weight="700" fill="{AMBER}">ID</text>')
    return "".join(b), ""


def v_bank():
    b = [f'<rect x="632" y="58" width="130" height="124" rx="10" fill="#1b263a" stroke="{EDGE}"/>',
         f'<text x="697" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">UK group</text>',
         f'<text x="697" y="104" text-anchor="middle" font-size="10.5" fill="{MUTED}">shared systems</text>',
         f'<rect x="822" y="58" width="140" height="124" rx="10" fill="#1b263a" stroke="{EDGE}"/>',
         f'<rect x="812" y="48" width="160" height="144" rx="14" fill="none" stroke="{AMBER}" stroke-width="2" class="flow"/>',
         f'<text x="892" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}">US operations</text>',
         f'<text x="892" y="104" text-anchor="middle" font-size="10.5" fill="{MUTED}">ring-fenced</text>',
         f'<text x="892" y="210" text-anchor="middle" class="mono" font-size="9.5" fill="{AMBER}">BREXIT-READY BOUNDARY</text>',
         f'<line x1="762" y1="120" x2="812" y2="120" stroke="{DIM}" stroke-dasharray="3 4"/>']
    for i, t in enumerate(["own data", "own controls", "own reporting"]):
        b.append(f'<text x="892" y="{130 + i * 16}" text-anchor="middle" class="mono" font-size="9" fill="{TEAL}">{t.upper()}</text>')
    return "".join(b), ""


# ---------- employer logos (files in tools/logos, see SOURCES.md) ----------
import base64

LOGOS = {  # file, crop viewBox inside the file's own picture size (w, h), fill for one-colour icons, full-bleed
    "ubs": ("ubs.svg", (300, 109.937), "0 2 100 100", None, False),
    "lloyds": ("lloyds.svg", (316, 316), "0 0 316 316", None, True),
    "fanatics": ("fanatics.svg", (233.064, 48.4559), "0 -1.5 51 51", None, False),
    "tcs": ("tcs.svg", (24, 24), "0 0 24 24", "#EE3984", False),
    "dell": ("dell.svg", (24, 24), "0 0 24 24", "#007DB8", False),
}


def logo_badge(key, x, y, size):
    """White rounded badge with the company mark, embedded as a data URI (GitHub blocks outside images)."""
    fname, (iw, ih), crop, fill, bleed = LOGOS[key]
    raw = (Path(__file__).resolve().parent / "logos" / fname).read_text()
    if fill:
        raw = raw.replace("<svg ", f'<svg fill="{fill}" ', 1)
    uri = "data:image/svg+xml;base64," + base64.b64encode(raw.encode()).decode()
    cid = f"clip-{key}"
    pad = 0 if bleed else 2.5
    inner = size - 2 * pad
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="5"/></clipPath>'
            f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="5" fill="#ffffff"/>'
            f'<g clip-path="url(#{cid})"><svg x="{x + pad}" y="{y + pad}" width="{inner}" height="{inner}" viewBox="{crop}" '
            f'preserveAspectRatio="xMidYMid meet"><image width="{iw}" height="{ih}" href="{uri}"/></svg></g>')


# ---------- compact cards (subtle front page) ----------

def mini(name, num, status, title, lines, metrics, color, alt=""):
    """490x250 half-width card for two side by side; one small equalizer as the only motion."""
    w, h = 490, 250
    sc, label = STATUS[status]
    b = [f'<rect x="1" y="13" width="{w - 2}" height="{h - 14}" rx="14" fill="{BG}" stroke="{EDGE}"/>',
         f'<path d="M24 14 v-6 a7 7 0 0 1 7-7 h112 a7 7 0 0 1 7 7 v6" fill="{BG}" stroke="{EDGE}"/>',
         f'<rect x="25" y="10" width="124" height="8" fill="{BG}"/>',
         f'<text x="38" y="20" class="mono" font-size="11" fill="{AMBER}">CASE {num:03d}</text>',
         f'<circle cx="38" cy="48" r="5" fill="{sc}" class="blink"/>',
         f'<text x="51" y="52.5" font-size="13" fill="{sc}">{escape(label)}</text>',
         f'<text x="30" y="88" font-size="25" font-weight="700" fill="{INK}">{escape(title)}</text>']
    for i, ln in enumerate(lines):
        b.append(f'<text x="30" y="{116 + i * 20}" font-size="14.5" fill="{MUTED}">{escape(ln)}</text>')
    x = 30
    for big, small in metrics:
        b.append(f'<text x="{x}" y="{h - 26}" font-size="21" font-weight="700" fill="{INK}">{escape(big)}</text>')
        bw = sum(18 if ch in "%W@" else 13 for ch in big) + 8
        b.append(f'<text x="{x + bw}" y="{h - 26}" font-size="12.5" fill="{MUTED}">{escape(small)}</text>')
        x += bw + len(small) * 6.6 + 30
    for i in range(5):  # small equalizer, top right
        bx = 412 + i * 11
        b.append(f'<rect x="{bx}" y="34" width="6" height="26" rx="3" fill="{color}" class="eq" style="animation-delay:{i * .18}s"/>')
    css = (".eq{transform-box:fill-box;transform-origin:bottom;animation:eq 1.4s ease-in-out infinite both}"
           "@keyframes eq{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}")
    (OUT / f"{name}.svg").write_text(svg(w, h, "".join(b), css, alt or f"{title}: {' '.join(lines)}"))


def track():
    """One compact card for the four enterprise cases; the full cards sit in the folded section."""
    w, h = 1000, 240
    cols = [("COMMERCE PLATFORM", TEAL, "~4,000", "orders/min at peak", "$2B business · team 6 → 60"),
            ("PARTNER ONBOARDING", BLUE, "4 wk → 2 d", "to onboard", "130 partners, no new code"),
            ("MASTER DATA", GREEN, "250+", "sites on one ID", "still in production today"),
            ("BANK ARCHITECTURE", VIOLET, "10 yrs", "ops & finance tech", "Brexit US ring-fence")]
    b = [f'<rect x="1" y="13" width="998" height="{h - 14}" rx="14" fill="{BG}" stroke="{EDGE}"/>',
         f'<path d="M24 14 v-6 a7 7 0 0 1 7-7 h112 a7 7 0 0 1 7 7 v6" fill="{BG}" stroke="{EDGE}"/>',
         f'<rect x="25" y="10" width="124" height="8" fill="{BG}"/>',
         f'<text x="38" y="20" class="mono" font-size="11" fill="{AMBER}">CASES 6–9</text>',
         f'<circle cx="44" cy="50" r="5" fill="{TEAL}" class="blink"/>',
         f'<text x="57" y="54.5" font-size="13" fill="{TEAL}">Ran in production · Wall Street and global e-commerce</text>',
         f'<text x="36" y="92" font-size="27" font-weight="700" fill="{INK}">Enterprise track record</text>']
    for i, (lab, c, big, small, desc) in enumerate(cols):
        x = 36 + i * 240
        if i:
            b.append(f'<line x1="{x - 22}" y1="118" x2="{x - 22}" y2="216" stroke="{EDGE}"/>')
        b.append(f'<text x="{x}" y="128" class="mono" font-size="10.5" fill="{c}">{lab}</text>'
                 f'<text x="{x}" y="166" font-size="26" font-weight="700" fill="{INK}">{escape(big)}</text>'
                 f'<text x="{x}" y="188" font-size="13" fill="{MUTED}">{escape(small)}</text>'
                 f'<text x="{x}" y="212" font-size="12" fill="{DIM}">{escape(desc)}</text>')
    alt = ("Enterprise track record: global e-commerce platform at about 4,000 orders a minute at peak, $2B of business, "
           "team grown from 6 to 60; partner onboarding cut from 4 weeks to 2 days for 130 partners; master data with one ID "
           "across 250+ sites, still in production; 10 years of bank operations and finance technology, including a Brexit "
           "ring-fence of US operations.")
    (OUT / "track.svg").write_text(svg(w, h, "".join(b), "", alt))


# ---------- hero + stack ----------

def hero():
    w, h = 1000, 580
    b = [f'<rect x="1" y="1" width="998" height="{h - 2}" rx="16" fill="{BG}" stroke="{EDGE}"/>',
         f'<text x="40" y="62" font-size="34" font-weight="800" fill="{INK}">Badri Ramamoorthy</text>',
         f'<text x="40" y="92" font-size="16.5" fill="{MUTED}">20 years running platforms on Wall Street and in global e-commerce. Now I ship AI products myself.</text>',
         f'<line x1="40" y1="116" x2="960" y2="116" stroke="{EDGE}"/>',
         f'<text x="40" y="146" class="mono" font-size="11" fill="{DIM}">WHAT I HAVE LED</text>',
         f'<text x="650" y="146" text-anchor="middle" class="mono" font-size="11" fill="{DIM}">THE LAYER I BUILD</text>',
         f'<text x="960" y="146" text-anchor="end" class="mono" font-size="11" fill="{DIM}">WHAT RUNS NOW</text>']
    focus = [("Enterprise Architecture", "Wall Street & global e-commerce"),
             ("Master Data Management", "MDM"),
             ("Digital Asset Management", "DAM"),
             ("Supply Chain Tech", "licensed sports goods"),
             ("Order Management & Fulfillment", ""),
             ("Enterprise Integrations", "B2B partner services (Salesforce B2B, MuleSoft)"),
             ("Tech Leadership", "strategy & execution"),
             ("Program & Portfolio Management", ""),
             ("Multi-Cloud Platform & Deploys", ""),
             ("Technology Team Leadership", "")]
    hub_y = 324
    for i, (t, q) in enumerate(focus):
        top = 162 + i * 32
        mid = top + 13
        qual = f'<tspan dx="6" fill="{MUTED}" font-weight="400">· {escape(q)}</tspan>' if q else ""
        b.append(f'<rect x="40" y="{top}" width="470" height="26" rx="13" fill="#1b263a" stroke="{EDGE}"/>'
                 f'<circle cx="56" cy="{mid}" r="3" fill="{TEAL}"/>'
                 f'<text x="68" y="{mid + 4.5}" font-size="12.5" font-weight="600" fill="{INK}">{escape(t)}{qual}</text>'
                 f'<path d="M510 {mid} C 540 {mid} 535 {hub_y} 555 {hub_y}" stroke="{TEAL}" stroke-opacity=".35" fill="none"/>')
    # where I've worked: company pills under the focus list
    b.append(f'<text x="40" y="514" class="mono" font-size="11" fill="{DIM}">WHERE I HAVE WORKED</text>')
    x = 40
    for co, logo in [("UBS", "ubs"), ("Lloyds Banking Group", "lloyds"), ("Fanatics", "fanatics"),
                     ("TCS", "tcs"), ("Dell", "dell")]:
        pw = len(co) * 7.0 + 46
        b.append(f'<rect x="{x}" y="528" width="{pw:.0f}" height="28" rx="14" fill="none" stroke="{AMBER}"/>'
                 + logo_badge(logo, x + 5, 532, 20) +
                 f'<text x="{x + 32}" y="546.5" font-size="12.5" font-weight="600" fill="{INK}">{escape(co)}</text>')
        x += pw + 10
    b.append(f'<rect x="555" y="{hub_y - 50}" width="190" height="100" rx="12" fill="#1b263a" stroke="{AMBER}" stroke-width="2"/>'
             f'<text x="650" y="{hub_y - 16}" text-anchor="middle" font-size="16" font-weight="700" fill="{AMBER}">Aether Tech</text>'
             f'<text x="650" y="{hub_y + 6}" text-anchor="middle" font-size="12" fill="{INK}">AI agents with guardrails</text>'
             f'<text x="650" y="{hub_y + 26}" text-anchor="middle" font-size="10.5" fill="{MUTED}">limits in code · a human signs off</text>')
    right = [("Hackathon Diary", GREEN), ("Agents with guardrails", GREEN), ("Trading fleet", BLUE),
             ("Kriti Studio", BLUE), ("Isai-Koodam", BLUE)]
    for i, (t, c) in enumerate(right):
        y = hub_y - 80 + i * 40
        b.append(f'<path d="M745 {hub_y} C 780 {hub_y} 775 {y} 800 {y}" stroke="{EDGE}" fill="none"/>'
                 f'<path d="M745 {hub_y} C 780 {hub_y} 775 {y} 800 {y}" stroke="{c}" fill="none" class="flow"/>'
                 f'<circle cx="810" cy="{y}" r="4" fill="{c}" class="blink"/>'
                 f'<text x="822" y="{y + 4.5}" font-size="12.5" fill="{INK}">{escape(t)}</text>')
    b.append(f'<circle cx="862" cy="62" r="4" fill="{GREEN}"/><text x="872" y="66" font-size="11" fill="{MUTED}">live</text>'
             f'<circle cx="910" cy="62" r="4" fill="{BLUE}"/><text x="920" y="66" font-size="11" fill="{MUTED}">private</text>')
    alt = ('Badri Ramamoorthy: 20 years running platforms on Wall Street and in global e-commerce, leading enterprise architecture, master data and digital asset management, supply chain, order management, B2B integrations, program and portfolio management, multi-cloud platforms and technology teams; worked at UBS, Lloyds Banking Group, Fanatics, TCS (Tata Consultancy Services) and Dell; now ships AI products through Aether Tech: Hackathon Diary, agents with guardrails, a trading fleet, Kriti Studio and Isai-Koodam.')
    (OUT / "banner.svg").write_text(svg(w, h, "".join(b), "", alt))


def stack():
    groups = [("AI & AGENTS", AMBER, ["Claude", "Claude Code", "multi-agent desks", "MCP", "Bedrock", "Gemini", "Demucs"]),
              ("PRODUCT", VIOLET, ["TypeScript", "React", "Next.js", "Vite", "Python", "FastAPI", "ffmpeg"]),
              ("PLATFORM & DATA", TEAL, ["Supabase", "Postgres + RLS", "AWS Lambda / EKS", "Kafka", "MongoDB", "Vercel", "websockets"])]
    b = [f'<rect x="1" y="1" width="998" height="178" rx="14" fill="{BG}" stroke="{EDGE}"/>']
    for gi, (g, c, items) in enumerate(groups):
        y = 44 + gi * 46
        b.append(f'<text x="36" y="{y + 4}" class="mono" font-size="11" fill="{c}">{escape(g)}</text>')
        x = 210
        for it in items:
            wdt = len(it) * 7.4 + 24
            b.append(f'<rect x="{x}" y="{y - 13}" width="{wdt:.0f}" height="26" rx="13" fill="#1b263a" stroke="{EDGE}"/>'
                     f'<text x="{x + wdt / 2:.0f}" y="{y + 4}" text-anchor="middle" font-size="12" fill="{INK}">{escape(it)}</text>')
            x += wdt + 9
    (OUT / "stack.svg").write_text(svg(1000, 180, "".join(b), "", "Stack: " + "; ".join(f"{g}: {', '.join(i)}" for g, _, i in groups)))


if __name__ == "__main__":
    hero()
    v, c = v_diary(); card("case-diary", 1, "award", "Hackathon Diary",
        ["Your hackathon, replayed as your portfolio. Built live with Claude", "Code on Supabase: Auth, Postgres + RLS, Realtime, Storage."],
        [("90 min", "to ship"), ("18", "commits")], v, c)
    v, c = v_guard(); card("case-guardrails", 2, "hack", "Agents with guardrails",
        ["Agents trade paper money, but plain code checks every order", "and anything big waits for a human to approve with Face ID."],
        [("100%", "orders checked in code"), ("1 tap", "human approval")], v, c)
    v, c = v_fleet(); card("case-fleet", 3, "private", "Trading fleet",
        ["My own trading platform, run by AI agent desks: a captain plans,", "specialists trade, manage risk, analyze the market in real time and track P&L."],
        [("9", "services"), ("2,100+", "commits")], v, c)
    v, c = v_kriti(); card("case-kriti", 4, "private", "Kriti Studio",
        ["Turns a home recording into a lyric video: Claude finds the lyrics", "and meaning, the app times each line and uploads to YouTube."],
        [("1080p", "video + Shorts"), ("1 tap", "from phone")], v, c)
    v, c = v_isai(); card("case-isai", 5, "private", "Isai-Koodam",
        ["A music room for home audio: lifts the voice out of phone", "recordings, cleans and tunes it, and sets it in its music."],
        [("5", "steps per song"), ("0", "takes ever overwritten")], v, c)
    v, c = v_commerce(); card("case-commerce", 6, "prod", "Global e-commerce platform",
        ["Order management, fulfillment and integration behind about", "$2B of business. Grew the team from 6 to about 60 engineers."],
        [("15 → <2", "min to recover"), ("~4,000", "orders/min peak")], v, c)
    v, c = v_onboard(); card("case-onboarding", 7, "prod", "Partner onboarding",
        ["One canonical model with stateless transforms at the edge,", "so a new 3PL or dropship vendor plugs in without new code."],
        [("4 wk → 2 d", "to onboard"), ("130", "partners")], v, c)
    v, c = v_mdm(); card("case-mdm", 8, "still", "Master data platform",
        ["One ID for every product, site, team, player and vendor.", "Immutable IDs, built to last decades; NCAA adopted them."],
        [("250+", "sites on one ID"), ("1 click", "new site rollout")], v, c)
    v, c = v_bank(); card("case-bank", 9, "prod", "Bank architecture",
        ["Ring-fenced a global bank's US operations for Brexit.", "Ten years leading operations and finance technology."],
        [("2", "global banks"), ("10 yrs", "ops & finance tech")], v, c)
    mini("mini-kriti", 4, "private", "Kriti Studio",
         ["Turns a home recording into a lyric video.", "Claude finds the lyrics and meaning; the app", "times each line and uploads to YouTube."],
         [("1080p", "video + Shorts"), ("1 tap", "from phone")], VIOLET)
    mini("mini-isai", 5, "private", "Isai-Koodam",
         ["A music room for home audio. Lifts the voice", "out of phone recordings, cleans and tunes it,", "and sets it in its music."],
         [("5", "steps per song"), ("0", "takes overwritten")], AMBER)
    track()
    stack()
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
