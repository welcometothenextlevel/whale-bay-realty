"""Generate img/logo.svg, img/logo-white.svg, img/favicon.svg and the mark.

Text is converted to outlines (Cormorant Garamond SemiBold + Inter Medium) so the
SVGs render identically everywhere, including as <img> and in email signatures.
Fonts: Google Fonts variable TTFs, downloaded to _build/fonts/ (not committed).
"""
import os, re, sys, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS = os.path.join(HERE, "fonts")
SRC = {
    "cg.ttf": "https://github.com/google/fonts/raw/main/ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf",
    "inter.ttf": "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
}
os.makedirs(FONTS, exist_ok=True)
for name, url in SRC.items():
    p = os.path.join(FONTS, name)
    if not os.path.exists(p):
        urllib.request.urlretrieve(url, p)

NAVY, GOLD, TURQ = "#0F2A44", "#C9A24B", "#2BA3B8"

def load(name, **axes):
    f = TTFont(os.path.join(FONTS, name))
    return instancer.instantiateVariableFont(f, axes)

def text_path(font, text, x, baseline, cap_px, tracking_em=0.0, width=None):
    """Return (svg path d, advance width) for text set at cap height cap_px.
    If width is given, tracking is solved so the text spans exactly that width."""
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    cap = font["OS/2"].sCapHeight or font["head"].unitsPerEm * 0.7
    s = cap_px / cap
    names = [cmap[ord(c)] for c in text]
    advs = [gs[n].width * s for n in names]
    # ink width of last glyph (exclude its right side bearing)
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs); gs[names[-1]].draw(bp)
    last_ink = (bp.bounds[2] if bp.bounds else gs[names[-1]].width) * s
    bp0 = BoundsPen(gs); gs[names[0]].draw(bp0)
    first_lsb = (bp0.bounds[0] if bp0.bounds else 0) * s
    em = font["head"].unitsPerEm * s
    gaps = len(text) - 1
    if width is not None:
        natural = sum(advs[:-1]) + last_ink - first_lsb
        tr = (width - natural) / gaps if gaps else 0
    else:
        tr = tracking_em * em
    pen = SVGPathPen(gs)
    cx = x - first_lsb
    for n, a in zip(names, advs):
        tp = TransformPen(pen, (s, 0, 0, -s, cx, baseline))
        gs[n].draw(tp)
        cx += a + tr
    total = cx - tr - advs[-1] + last_ink - (x - first_lsb) - first_lsb
    cmd = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.2f}".rstrip("0").rstrip("."), pen.getCommands())
    return cmd, total

# --- the mark: gold fluke rising from turquoise swell, drawn on a 64 grid ---
TAIL = ("M27.9 44.5C28.9 37.6 29.9 30.8 30.3 25.6"
        "C24 24 14 17 4.2 6.2"
        "C13 11 24 10.4 32 15.2"
        "C40 10.4 51 11 59.8 6.2"
        "C50 17 40 24 33.7 25.6"
        "C34.1 30.8 35.1 37.6 36.1 44.5Z")
WAVES = [
    ("M3 45.5C12.5 39.6 21.5 39.8 31.5 44.6S51.5 50.2 61 43.4", 3.4, 1),
    ("M9 53.2C17.4 48.6 25.6 48.7 33.6 52.4S49.4 56.6 56 51.8", 2.6, 0.75),
]
WAVES_FAV = [
    ("M3 46C12.5 39.6 21.5 39.8 31.5 44.8S51.5 50.6 61 43.6", 5.2, 1),
    ("M10 56C18 51 26 51 33.6 54.6S48.6 59 55 54.2", 4.4, 0.8),
]

def mark(ox, oy, scale, waves=WAVES, wave_col=TURQ):
    g = [f'<g transform="translate({ox} {oy}) scale({scale})">',
         f'<path fill="{GOLD}" d="{TAIL}"/>']
    for d, w, o in waves:
        g.append(f'<path fill="none" stroke="{wave_col}" stroke-width="{w}" stroke-linecap="round"'
                 + (f' stroke-opacity="{o}"' if o != 1 else "") + f' d="{d}"/>')
    g.append("</g>")
    return "".join(g)

def build():
    cg = load("cg.ttf", wght=600)
    inter = load("inter.ttf", wght=500, opsz=14)
    # Horizontal lockup, viewBox 0 0 W 64
    tx = 78
    d1, w1 = text_path(cg, "WHALE BAY", tx, 33, 22, tracking_em=0.14)
    _, rw = text_path(inter, "REALTY", 0, 53, 8.6, tracking_em=0.4)
    rx = tx + (w1 - rw) / 2
    d2, _ = text_path(inter, "REALTY", rx, 53, 8.6, tracking_em=0.4)
    gap = 9
    rules = (f'<path fill="none" stroke="{GOLD}" stroke-width="1" d="M{tx+1:.1f} 48.7H{rx-gap:.1f}M{rx+rw+gap:.1f} 48.7H{tx+w1-1:.1f}"/>')
    W = round(tx + w1 + 2)
    out = {}
    for name, word, sub in (("logo.svg", NAVY, NAVY), ("logo-white.svg", "#FFFFFF", "#FFFFFF")):
        out[name] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 64" role="img" aria-label="Whale Bay Realty">'
                     f'<title>Whale Bay Realty</title>{mark(0, 0, 1)}'
                     f'<path fill="{word}" d="{d1}"/>'
                     f'<path fill="{sub}"' + (' fill-opacity=".82"' if sub == "#FFFFFF" else "") + f' d="{d2}"/>{rules}</svg>')
    out["favicon.svg"] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 2 64 60">'
                          + mark(0, 0, 1, WAVES_FAV) + "</svg>")
    out["mark.svg"] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 4 64 56">' + mark(0, 0, 1) + "</svg>")
    for n, s in out.items():
        with open(os.path.join(ROOT, "img", n), "w") as f:
            f.write(s)
    # inline-ready snippets for build.py
    with open(os.path.join(HERE, "logo_paths.py"), "w") as f:
        f.write(f"W={W}\nTAIL={TAIL!r}\nWAVES={WAVES!r}\nWORD={d1!r}\nSUB={d2!r}\n")
    print("logo width", W)

if __name__ == "__main__":
    build()
