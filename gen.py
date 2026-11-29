#!/usr/bin/env python3
"""Draw entry.png: one image summing up Saturday 28 November 2026's world news.
Deterministic: fixed coordinates, fixed palette, no randomness, no timestamps.
1024x1024 RGB PNG. Run: python3 gen.py [output-path] (default: entry.png)."""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = sys.argv[1] if len(sys.argv) > 1 else "entry.png"

PAPER = (247, 242, 231)
INK = (26, 26, 46)
RED = (179, 32, 44)
NAVY = (22, 35, 61)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
GREY = (90, 90, 100)
LIGHT = (238, 232, 218)

F = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = F + "DejaVuSerif-Bold.ttf"
SANS_B = F + "DejaVuSans-Bold.ttf"
SANS = F + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r1, r2, n, fill):
    import math
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
       fill=INK, anchor="ma")
d.text((W // 2, 100), "SATURDAY, 28 NOVEMBER 2026", font=font(SANS_B, 34),
       fill=RED, anchor="ma")
d.line([(24, 148), (W - 24, 148)], fill=GOLD, width=4)

# ---- lead panel: Ukraine drone war ----
d.rounded_rectangle([24, 162, 1000, 442], radius=10, fill=NAVY)
d.text((48, 178), "LEAD  ·  UKRAINE", font=font(SANS_B, 20), fill=GOLD)
d.text((48, 206), "DRONE WAR'S", font=font(SERIF_B, 42), fill=WHITE)
d.text((48, 252), "RECORD NIGHT", font=font(SERIF_B, 42), fill=WHITE)
lead_body = [
    "Russia says its defences downed 1,246",
    "Ukrainian drones overnight — a record",
    "claim it could not verify. Kyiv was hit:",
    "1 woman killed, 5 hurt, two of them children.",
    "Ukraine says 141 of 162 Russian drones",
    "were stopped; Kyiv offers a Black Sea ceasefire.",
]
y = 300
for line in lead_body:
    d.text((48, y), line, font=font(SANS, 19), fill=(220, 224, 235))
    y += 24

# lead graphic: night sky, drones, burst, skyline
gx0, gy0, gx1, gy1 = 648, 162, 1000, 442
for (sx, sy) in [(680, 190), (720, 230), (770, 185), (830, 220), (900, 185),
                 (950, 240), (700, 270), (860, 265), (960, 300), (740, 320)]:
    d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=WHITE)
for (dx, dy) in [(700, 240), (800, 205), (900, 250)]:
    d.ellipse([dx - 16, dy - 5, dx + 16, dy + 5], fill=(140, 150, 170))
    d.line([(dx - 24, dy - 8), (dx + 24, dy - 8)], fill=(140, 150, 170), width=2)
    d.line([(dx - 24, dy + 8), (dx + 24, dy + 8)], fill=(140, 150, 170), width=2)
starburst(d, 920, 330, 46, 20, 10, (255, 176, 32))
starburst(d, 920, 330, 26, 12, 10, (255, 120, 40))
for (bx, bw, bh) in [(660, 46, 60), (712, 34, 90), (752, 52, 48), (810, 30, 78),
                     (846, 44, 58), (896, 36, 88), (938, 50, 52)]:
    d.rectangle([bx, gy1 - bh, bx + bw, gy1], fill=(10, 16, 32))

# ---- six story panels, 3 x 2 ----
PANELS = [
    ("SCHOOL BLAST\nKILLS 7 PUPILS",
     "Depot blast beside a school in Kunar, Afghanistan: 7 pupils killed, 99 hurt.",
     (179, 32, 44), "blast"),
    ("TAIWAN VOTES\nAS JETS CIRCLE",
     "Local polls in 22 cities; a nuclear-power vote. China sends 33 jets, 8 warships.",
     (31, 120, 90), "ballot"),
    ("MISSILE AT\nRIYADH STOPPED",
     "Saudi defences down a Houthi cruise missile aimed at Riyadh — third attack in 72 hours.",
     (20, 90, 140), "shield"),
    ("CULT LEADER\nGUILTY: 123 DEAD",
     "Kenya court convicts Paul Mackenzie over the Shakahola fasting deaths.",
     (120, 70, 20), "gavel"),
    ("VICTORIA SWEEPS\nLABOR OUT",
     "Australia's conservatives win a landslide, ending 12 years of Labor rule.",
     (0, 110, 110), "check"),
    ("BLACK FRIDAY:\n$13.1BN ONLINE",
     "US online spending jumps 11% to a record $13.1bn, Adobe data shows.",
     (150, 100, 0), "bag"),
]

CELL_W, CELL_H, GAP = 308, 252, 20
X0, Y0 = 24, 462


def icon(kind, cx, cy, accent):
    if kind == "blast":
        d.rectangle([cx - 34, cy + 6, cx + 34, cy + 34], fill=(120, 120, 130))
        d.rectangle([cx - 20, cy + 16, cx - 10, cy + 26], fill=(60, 60, 70))
        d.rectangle([cx + 8, cy + 16, cx + 18, cy + 26], fill=(60, 60, 70))
        starburst(d, cx + 26, cy - 12, 30, 13, 8, (255, 176, 32))
        starburst(d, cx + 26, cy - 12, 16, 8, 8, (255, 110, 30))
    elif kind == "ballot":
        d.rectangle([cx - 34, cy - 6, cx + 34, cy + 34], fill=accent)
        d.rectangle([cx - 18, cy - 6, cx + 18, cy - 1], fill=INK)
        d.polygon([(cx - 8, cy - 34), (cx + 12, cy - 34), (cx + 4, cy - 8),
                   (cx - 16, cy - 8)], fill=WHITE, outline=GREY)
    elif kind == "shield":
        d.polygon([(cx, cy - 34), (cx + 30, cy - 22), (cx + 30, cy + 6),
                   (cx, cy + 34), (cx - 30, cy + 6), (cx - 30, cy - 22)],
                  outline=accent, width=5)
        d.line([(cx - 26, cy + 28), (cx + 26, cy - 28)], fill=RED, width=5)
        starburst(d, cx + 24, cy - 24, 16, 7, 8, (255, 176, 32))
    elif kind == "gavel":
        d.line([(cx - 26, cy + 26), (cx + 26, cy - 26)], fill=(120, 80, 40), width=8)
        d.rectangle([cx - 4, cy - 34, cx + 34, cy - 12], fill=(150, 100, 50))
        d.rectangle([cx - 34, cy + 18, cx + 4, cy + 40], fill=(150, 100, 50))
    elif kind == "check":
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=accent)
        d.line([(cx - 18, cy), (cx - 4, cy + 14), (cx + 20, cy - 14)],
               fill=WHITE, width=8)
    elif kind == "bag":
        d.polygon([(cx - 30, cy - 8), (cx + 30, cy - 8), (cx + 24, cy + 34),
                   (cx - 24, cy + 34)], fill=accent)
        d.arc([cx - 16, cy - 30, cx + 16, cy + 2], 180, 360, fill=INK, width=5)
        d.text((cx, cy + 2), "$", font=font(SANS_B, 26), fill=WHITE, anchor="ma")


for i, (head, body, accent, kind) in enumerate(PANELS):
    col, row = i % 3, i // 3
    x = X0 + col * (CELL_W + GAP)
    y = Y0 + row * (CELL_H + GAP)
    d.rounded_rectangle([x, y, x + CELL_W, y + CELL_H], radius=8,
                        fill=WHITE, outline=(200, 192, 172), width=2)
    d.rectangle([x + 8, y + 8, x + CELL_W - 8, y + 16], fill=accent)
    icon(kind, x + CELL_W // 2, y + 62, accent)
    lines = []
    for part in head.split("\n"):
        lines.extend(wrap(d, part, font(SANS_B, 25), CELL_W - 32))
    ty = y + 108
    for line in lines:
        d.text((x + CELL_W // 2, ty), line, font=font(SANS_B, 25), fill=INK,
               anchor="ma")
        ty += 29
    body_lines = wrap(d, body, font(SANS, 18), CELL_W - 32)
    for line in body_lines[:3]:
        d.text((x + CELL_W // 2, ty), line, font=font(SANS, 18), fill=(60, 60, 75),
               anchor="ma")
        ty += 23

# ---- footer ----
d.text((W // 2, 994), "7 stories from Saturday 28 November 2026, as reported",
       font=font(SANS, 15), fill=GREY, anchor="ma")

img.save(OUT, "PNG")
print("wrote", OUT)
