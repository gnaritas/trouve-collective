#!/usr/bin/env python3
"""Generate /og.png for Trouvé Collective share card (1200x630).

Identity only — aged-cream field, wordmark, slogan, town line, phone parsed from
public/index.html (never hand-typed). Vintage-shop palette: cream paper, espresso
ink, bordeaux + antique brass. No builder names, no preview/claim markers
(Ramon ruling 2026-11-12, UID 3034). No shop photos (photos-first gate: 0 own
photos as of build — typography-led card until the gallery lands).
"""
import re
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
HTML = (ROOT / "public" / "index.html").read_text()
OUT = ROOT / "public" / "og.png"

W, H = 1200, 630
PAPER = (247, 242, 231)
PAPER2 = (239, 230, 211)
INK = (36, 31, 24)
INK2 = (76, 68, 54)
WINE = (92, 46, 46)
BRASS = (168, 133, 74)
BRASS2 = (199, 168, 105)

m = re.search(r'\+1[-\s]?\(?\d{3}\)?[-\s.]?\d{3}[-\s.]?\d{4}', HTML)
if not m:
    raise SystemExit("phone not found in index.html")
digits = re.sub(r"\D", "", m.group(0))
phone = "(%s) %s-%s" % (digits[1:4], digits[4:7], digits[7:11])

F = "/System/Library/Fonts/Supplemental/Georgia.ttf"
FBI = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
FB = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
FS = "/System/Library/Fonts/Supplemental/GillSans.ttc"

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# layered paper bands for depth
d.rectangle([0, 0, W, H], fill=PAPER)
d.rectangle([0, H - 118, W, H], fill=PAPER2)
# brass hairline frame
for inset, col in ((26, BRASS), (34, BRASS2)):
    d.rectangle([inset, inset, W - inset, H - inset], outline=col, width=2)
# corner ticks
for x, y in ((26, 26), (W - 26, 26), (26, H - 26), (W - 26, H - 26)):
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=BRASS)

# kicker
kick = font(FS, 21) if pathlib.Path(FS).exists() else font(F, 21)
ktxt = "DOWNTOWN TRYON  ·  NORTH CAROLINA"
kw = d.textlength(ktxt, font=kick)
d.text(((W - kw) / 2, 96), ktxt, font=kick, fill=WINE)

# wordmark
f1 = font(FB, 96)
line1 = "Trouvé"
line2 = "Collective"
w1 = d.textlength(line1, font=f1)
w2 = d.textlength(line2, font=f1)
d.text(((W - w1) / 2, 140), line1, font=f1, fill=INK)
d.text(((W - w2) / 2, 244), line2, font=f1, fill=WINE)

# rule + slogan
d.rectangle([W / 2 - 46, 372, W / 2 + 46, 375], fill=BRASS)
fi = font(FBI, 34)
slog = "Found pieces that tell a story."
sw = d.textlength(slog, font=fi)
d.text(((W - sw) / 2, 396), slog, font=fi, fill=INK2)

# bottom band: what + phone
fb = font(F, 26)
band = "Curated vintage & home goods  ·  Interior design"
bw = d.textlength(band, font=fb)
d.text(((W - bw) / 2, H - 92), band, font=fb, fill=INK)
fp = font(F, 24)
ptxt = phone + "   ·   98 N Trade St"
pw = d.textlength(ptxt, font=fp)
d.text(((W - pw) / 2, H - 54), ptxt, font=fp, fill=INK2)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, OUT.stat().st_size, "bytes; phone =", phone)
