"""Builds the profile hero: assets/hero-{wide,narrow}-{light,dark}.svg.

Text is converted to outlines, because an SVG shown through <img> on GitHub
cannot load web fonts. The fonts (both under the SIL Open Font License) are
downloaded into tools/.fonts on first run.

    python3 -m venv .venv && .venv/bin/pip install fonttools uharfbuzz
    .venv/bin/python -I tools/hero.py
"""
import io
import pathlib
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "tools" / ".fonts"
GF = "https://github.com/google/fonts/raw/main/ofl/"
SOURCES = {
    "serif": GF + "instrumentserif/InstrumentSerif-Regular.ttf",
    "serif-italic": GF + "instrumentserif/InstrumentSerif-Italic.ttf",
    "mono-var": GF + "jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}

# ---------------------------------------------------------------- content
KICKER = "SOFTWARE ENGINEERING · AI/ML · SYSTEMS"
NAME = "Omkar Bhoir"
FOOTER = "BASED IN MUMBAI, INDIA"
MAP_TITLE = "SIX PROJECTS ACROSS THE STACK"
LAYERS = ["INTERFACE", "BACKEND", "DATA", "AI / ML", "SYSTEMS", "TESTING"]
# Column = project in README order; values = layers it really touches.
PROJECTS = [
    ("01", [0, 1, 2, 3, 5]),  # FinSync
    ("02", [0, 1, 2, 3, 5]),  # Kya Hua?
    ("03", [1, 2, 3, 5]),     # FinSync QA Suite
    ("04", [2, 3]),           # customer-segmentation-rfm
    ("05", [0, 1, 2, 4, 5]),  # SPAZE
    ("06", [0, 1, 2, 4]),     # Auctra
]
FLAGSHIP = 0
# Off: browsers do not pass prefers-reduced-motion into SVGs shown through
# <img>, so the draw-in could not respect that setting on GitHub.
ANIMATE = False

THEMES = {
    "light": dict(bg="#f6f1e9", line="#e0d6c6", ink="#1c1917", muted="#655c51",
                  faint="#ddd2c1", dot="#cbbca5", node="#1c1917", accent="#b03a10",
                  box="#fffcf7", glow=0.11),
    "dark": dict(bg="#0f141a", line="#262d36", ink="#e8edf2", muted="#8b949e",
                 faint="#2a323c", dot="#323b46", node="#c9d1d9", accent="#ff8f5c",
                 box="#151b23", glow=0.13),
}


# ---------------------------------------------------------------- fonts
def font_files():
    FONTS.mkdir(parents=True, exist_ok=True)
    for key, url in SOURCES.items():
        path = FONTS / f"{key}.ttf"
        if not path.exists():
            path.write_bytes(urllib.request.urlopen(url).read())
    for name, wght in (("mono", 400), ("mono-bold", 600)):
        path = FONTS / f"{name}.ttf"
        if not path.exists():
            inst = instancer.instantiateVariableFont(TTFont(FONTS / "mono-var.ttf"), {"wght": wght})
            inst.save(path)
    return {k: FONTS / f"{k}.ttf" for k in ("serif", "serif-italic", "mono", "mono-bold")}


class Face:
    def __init__(self, path):
        data = pathlib.Path(path).read_bytes()
        self.tt = TTFont(io.BytesIO(data))
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upem = self.tt["head"].unitsPerEm
        self.hb = hb.Font(hb.Face(hb.Blob(data)))

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": True})
        return buf.glyph_infos, buf.glyph_positions

    def width(self, text, size, tracking=0.0):
        infos, pos = self.shape(text)
        return sum(p.x_advance for p in pos) * size / self.upem + tracking * len(infos)

    def path(self, text, x, y, size, tracking=0.0, anchor="start"):
        if anchor != "start":
            w = self.width(text, size, tracking) - tracking
            x -= w if anchor == "end" else w / 2
        s = size / self.upem
        infos, pos = self.shape(text)
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        cx = x
        for info, p in zip(infos, pos):
            gx = cx + p.x_offset * s
            gy = y - p.y_offset * s
            self.glyphs[self.order[info.codepoint]].draw(TransformPen(pen, (s, 0, 0, -s, gx, gy)))
            cx += p.x_advance * s + tracking
        return pen.getCommands(), cx - x


# ---------------------------------------------------------------- drawing
def build(layout, theme, faces):
    c = THEMES[theme]
    serif, italic, mono, bold = faces["serif"], faces["serif-italic"], faces["mono"], faces["mono-bold"]
    wide = layout == "wide"
    W, H = (880, 300) if wide else (480, 580)
    out = []

    def text(face, s, x, y, size, fill, tracking=0.0, anchor="start", cls=""):
        d, w = face.path(s, x, y, size, tracking, anchor)
        klass = f' class="{cls}"' if cls else ""
        out.append(f'<path{klass} fill="{fill}" d="{d}"/>')
        return w

    # Panel and a dot grid that fades in towards the map.
    out.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>')
    gx, gy, gw, gh = ((470, 1, W - 471, H - 2) if wide else (1, 250, W - 2, H - 251))
    out.append(
        f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="url(#dots)" mask="url(#fade)"/>'
    )

    # Identity
    L = 44 if wide else 32
    ky = 60 if wide else 52
    out.append(f'<rect x="{L}" y="{ky - 5.5}" width="18" height="2" rx="1" fill="{c["accent"]}"/>')
    text(bold, KICKER, L + 28, ky, 11 if wide else 12, c["muted"], tracking=1.5)
    text(serif, NAME, L - 2, 128 if wide else 118, 66 if wide else 60, c["ink"])
    hs = 29 if wide else 28
    if wide:
        lines = [("I build complete products,", None), ("and the checks that keep them ", "honest.")]
        ys = [182, 217]
    else:
        lines = [("I build complete products,", None), ("and the checks that keep", None), ("them ", "honest.")]
        ys = [170, 204, 238]
    for (plain, accent), y in zip(lines, ys):
        w = text(serif, plain, L, y, hs, c["ink"])
        if accent:
            text(italic, accent, L + w, y, hs, c["accent"])
    if wide:
        text(bold, FOOTER, L, 262, 11, c["muted"], tracking=1.5)

    # Stack map
    if wide:
        lx, x0, dx, y_title, y_num, y0, dy, lsize = 520, 622, 44, 60, 90, 116, 28, 10
        x_end = W - 30
    else:
        lx, x0, dx, y_title, y_num, y0, dy, lsize = 32, 160, 54, 300, 332, 360, 28, 11.5
        x_end = W - 26
    gcx, gcy = x0 + FLAGSHIP * dx, y0 + 2.5 * dy
    out.append(f'<ellipse cx="{gcx}" cy="{gcy}" rx="{dx * 1.3}" ry="{dy * 4.2}" fill="url(#glow)"/>')
    text(bold, MAP_TITLE, lx, y_title, lsize + 0.5, c["muted"], tracking=1.4)
    for i, name in enumerate(LAYERS):
        y = y0 + i * dy
        text(mono, name, lx, y + lsize * 0.36, lsize, c["muted"], tracking=0.6)
        out.append(f'<line x1="{x0 - 22}" y1="{y}" x2="{x_end}" y2="{y}" stroke="{c["faint"]}" stroke-width="1"/>')
    for j, (num, layers) in enumerate(PROJECTS):
        x = x0 + j * dx
        flag = j == FLAGSHIP
        col = c["accent"] if flag else c["node"]
        text(bold if flag else mono, num, x, y_num, lsize + 1, c["accent"] if flag else c["muted"], anchor="middle")
        top, bot = y0 + min(layers) * dy, y0 + max(layers) * dy
        delay = 0.35 + j * 0.12
        out.append(
            f'<line class="trace" pathLength="1" style="animation-delay:{delay:.2f}s" x1="{x}" y1="{top}" x2="{x}" y2="{bot}" '
            f'stroke="{col}" stroke-width="{2.2 if flag else 1.4}" stroke-linecap="round" opacity="{1 if flag else 0.55}"/>'
        )
        span = max(layers) - min(layers) or 1
        for k in layers:
            y = y0 + k * dy
            d2 = delay + 0.55 * (k - min(layers)) / span
            r = 5.2 if flag else 4.2
            out.append(
                f'<circle class="node" style="animation-delay:{d2:.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{col}" '
                f'stroke="{c["bg"]}" stroke-width="2"/>'
            )
    if not wide:
        text(bold, FOOTER, L, H - 30, 12, c["muted"], tracking=1.4)

    fade_dir = 'x1="0" y1="0" x2="1" y2="0"' if wide else 'x1="0" y1="0" x2="0" y2="1"'
    title = "Omkar Bhoir: I build complete products, and the checks that keep them honest."
    desc = (
        "Software engineering, AI/ML and systems. Based in Mumbai, India. "
        "A map shows six projects across the stack: FinSync and Kya Hua? span interface, backend, data, AI/ML "
        "and testing; FinSync QA Suite spans backend, data, AI/ML and testing; Customer Segmentation spans data and AI/ML; "
        "SPAZE spans interface, backend, data, systems and testing; Auctra spans interface, backend, data and systems."
    )
    style = """<style>
.trace{stroke-dasharray:1;animation:draw .9s cubic-bezier(.3,.7,.2,1) backwards}
.node{transform-box:fill-box;transform-origin:center;animation:pop .45s cubic-bezier(.3,1.4,.5,1) backwards}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes pop{from{opacity:0;transform:scale(.2)}to{opacity:1;transform:scale(1)}}
@media (prefers-reduced-motion:reduce){.trace,.node{animation:none}}
</style>
""" if ANIMATE else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">{title}</title>
<desc id="d">{desc}</desc>
{style}<defs>
<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r=".9" fill="{c["dot"]}"/></pattern>
<linearGradient id="g" {fade_dir}><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".45" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{c["accent"]}" stop-opacity="{c["glow"]}"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></radialGradient>
<mask id="fade"><rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="url(#g)"/></mask>
</defs>
{chr(10).join(out)}
</svg>
"""


def build_arch(theme, faces):
    """FinSync's architecture, sized to stay readable on a phone."""
    c = THEMES[theme]
    mono, bold = faces["mono"], faces["mono-bold"]
    W, H = 480, 372
    out = [f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>']

    def box(x, y, w, h, title, sub, strong=False):
        stroke = c["accent"] if strong else c["line"]
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c["box"]}" stroke="{stroke}" stroke-width="{1.6 if strong else 1.2}"/>')
        d, _ = bold.path(title, x + w / 2, y + h / 2 - 3, 16, anchor="middle")
        out.append(f'<path fill="{c["accent"] if strong else c["ink"]}" d="{d}"/>')
        d, _ = mono.path(sub, x + w / 2, y + h / 2 + 17, 12.5, anchor="middle")
        out.append(f'<path fill="{c["muted"]}" d="{d}"/>')

    def arrow(x1, y1, x2, y2):
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c["muted"]}" stroke-width="1.3"/>')
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        p = [(x2, y2), (x2 - 8 * math.cos(a - 0.4), y2 - 8 * math.sin(a - 0.4)), (x2 - 8 * math.cos(a + 0.4), y2 - 8 * math.sin(a + 0.4))]
        out.append('<path fill="%s" d="M%.1f %.1fL%.1f %.1fL%.1f %.1fZ"/>' % (c["muted"], *p[0], *p[1], *p[2]))

    box(130, 24, 220, 64, "Web app", "Next.js 14 · TypeScript")
    arrow(240, 88, 240, 138)
    d, _ = mono.path("REST + JWT", 252, 118, 12, tracking=0.3)
    out.append(f'<path fill="{c["muted"]}" d="{d}"/>')
    box(110, 140, 260, 72, "API", "Express 5 · scheduled jobs", strong=True)
    for cx in (88, 240, 392):
        arrow(240 + (cx - 240) * 0.18, 212, cx, 276)
    box(18, 278, 140, 68, "MongoDB", "Atlas")
    box(170, 278, 140, 68, "Gemini", "AI assistant")
    box(322, 278, 140, 68, "Market data", "Yahoo · NSE")
    desc = ("FinSync architecture: a Next.js 14 web app calls an Express 5 API over REST with JWT. "
            "The API, which also runs scheduled jobs, uses MongoDB Atlas for data, Gemini for the AI assistant, "
            "and Yahoo Finance and NSE for market data.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">FinSync architecture</title>
<desc id="d">{desc}</desc>
{chr(10).join(out)}
</svg>
"""


def main():
    faces = {k: Face(p) for k, p in font_files().items()}
    for layout in ("wide", "narrow"):
        for theme in THEMES:
            path = ROOT / "assets" / f"hero-{layout}-{theme}.svg"
            path.write_text(build(layout, theme, faces), encoding="utf-8")
            print(f"{path.relative_to(ROOT)}  {path.stat().st_size / 1024:.1f} KB")
    for theme in THEMES:
        path = ROOT / "assets" / f"finsync-arch-{theme}.svg"
        path.write_text(build_arch(theme, faces), encoding="utf-8")
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
