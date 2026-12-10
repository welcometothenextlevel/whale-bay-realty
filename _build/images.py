"""Resize source photos into img/ as WebP at two widths (+ JPG for the OG image).
Sources live in _build/src/ (Unsplash originals, see README credits)."""
import os
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "src")
# name: (source file, crop aspect w/h or None, widths, dest folder)
JOBS = {
    "hb-sunrise":   ("hb-sunrise.jpg", 16/9, (900, 1800), "img"),
    "hb-wharf":     ("hb-wharf.jpg", 3/2, (800, 1600), "img"),
    "hb-jetty":     ("hb-jetty.jpg", 4/5, (700, 1100), "img"),
    "hb-island":    ("hb-island.jpg", 21/9, (900, 1900), "img"),
    "hb-whale":     ("hb-whale.jpg", 4/3, (700, 1200), "img"),
    "kgari-lake":   ("kgari-lake.jpg", 3/2, (700, 1200), "img"),
    "kgari-tree":   ("kgari-tree.jpg", 4/5, (700, 1100), "img"),
    "trudy":        ("trudy.jpg", 4/5, (520, 688), "img"),
    "photo-4": ("l-exterior.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-2": ("l-living.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-3": ("l-dining.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-1": ("l-living.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-2": ("l-dining.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-3": ("l-window.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-4": ("l-living2.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-5": ("l-exterior.jpg", 4/3, (800, 1600), "img/listing-1"),
    "photo-6": ("l-deck.jpg", 4/3, (800, 1600), "img/listing-1"),
}
FOCUS = {"l-exterior.jpg": 0.62, "l-dining.jpg": 0.55, "l-living2.jpg": 0.6, "hb-jetty.jpg": 0.55}

def crop(im, ar, fy=0.5):
    w, h = im.size
    if w / h > ar:
        nw = round(h * ar); x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w / ar); y = round((h - nh) * fy)
    return im.crop((0, y, w, y + nh))

for name, (src, ar, widths, dest) in JOBS.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src))).convert("RGB")
    if ar: im = crop(im, ar, FOCUS.get(src, 0.5))
    os.makedirs(os.path.join(ROOT, dest), exist_ok=True)
    if dest.startswith("img/listing"):
        # listing photos stay plain JPG so they can be swapped without tools
        im.resize((1400, 1050), Image.LANCZOS).save(os.path.join(ROOT, dest, f"{name}.jpg"), "JPEG", quality=74, optimize=True, progressive=True)
        continue
    for w in widths:
        r = im.resize((w, round(w * im.size[1] / im.size[0])), Image.LANCZOS) if im.size[0] > w else im
        suffix = "" if w == widths[-1] else f"-{w}"
        r.save(os.path.join(ROOT, dest, f"{name}{suffix}.webp"), "WEBP", quality=74, method=6)
    if name == "trudy":
        im.save(os.path.join(ROOT, dest, "trudy.jpg"), "JPEG", quality=86, optimize=True, progressive=True)
    if name == "trudy":
        im.crop((70, 40, 650, 620)).save(os.path.join(ROOT, "img", "trudy-square.webp"), "WEBP", quality=78, method=6)
print("done")
