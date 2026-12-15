#!/usr/bin/env python3
"""Deny Everything: a golden retriever, an exploded sofa cushion, total innocence.

Draws an original editorial cartoon with PIL at 2x and downscales to 1024x1024,
writing /output/entry.png (MAKEFUN_OUTPUT_DIR overrides /output locally).
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

INK = (43, 36, 32)
WALL = (250, 238, 214)
FLOOR = (196, 138, 90)
RUG = (178, 64, 58)
SOFA = (38, 110, 116)
SOFA_D = (27, 84, 90)
SOFA_L = (62, 140, 146)
GOLD = (244, 196, 106)
GOLD_D = (219, 156, 72)
CREAM = (252, 230, 190)
FLUFF = (255, 253, 248)
FLUFF_SH = (216, 222, 228)

img = Image.new("RGB", (W, H), WALL)
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(7)


def sc(*vals):
    return [v * S for v in vals]


def ellipse(box, fill, outline=None, width=1):
    d.ellipse(sc(*box), fill=fill, outline=outline, width=width * S)


def rrect(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(sc(*box), radius=r * S, fill=fill, outline=outline, width=width * S)


def line(pts, fill, width=4):
    d.line([tuple(sc(x, y)) for x, y in pts], fill=fill, width=width * S, joint="curve")


def poly(pts, fill, outline=None, width=1):
    d.polygon([tuple(sc(x, y)) for x, y in pts], fill=fill, outline=outline, width=width * S)


def fluff_cloud(cx, cy, r, seed=0):
    """A puffy cluster of overlapping white circles with a soft grey edge."""
    r2 = random.Random(seed)
    blobs = [(cx, cy, r)]
    for i in range(7):
        a = i / 7 * math.tau + r2.uniform(-0.3, 0.3)
        blobs.append((cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.42,
                      r * r2.uniform(0.42, 0.6)))
    for x, y, rr in blobs:
        ellipse([x - rr, y - rr * 0.82, x + rr, y + rr * 0.82], FLUFF_SH)
    for x, y, rr in blobs:
        ellipse([x - rr, y - rr * 0.82 - 4, x + rr, y + rr * 0.82 - 4], FLUFF)


# ---------- room ----------
d.rectangle(sc(0, 740, 1024, 1024), fill=FLOOR)
for x in range(0, 1025, 128):
    line([(x, 740), (x - 60, 1024)], (170, 114, 70), 3)
ellipse([90, 830, 934, 1006], RUG, INK, 4)
ellipse([170, 862, 854, 976], (214, 108, 84))
# crooked picture frame on the wall (collateral damage)
poly([(96, 120), (268, 96), (286, 252), (114, 276)], (255, 252, 240), INK, 6)
poly([(122, 140), (250, 122), (262, 232), (136, 250)], (168, 216, 220))
ellipse([196, 140, 240, 184], (255, 210, 63))
poly([(130, 246), (190, 188), (232, 240), (258, 210), (262, 234)], (96, 158, 104))

# ---------- sofa ----------
ellipse([120, 800, 904, 892], (0, 0, 0, 60))               # shadow
rrect([150, 420, 874, 700], 46, SOFA_D, INK, 6)            # back
rrect([186, 448, 512, 640], 34, SOFA, INK, 5)              # left back cushion
rrect([512, 448, 838, 640], 34, SOFA_L, INK, 5)            # right back cushion
rrect([110, 560, 262, 820], 52, SOFA, INK, 6)              # left arm
rrect([762, 560, 914, 820], 52, SOFA, INK, 6)              # right arm
rrect([230, 640, 794, 830], 36, SOFA_D, INK, 6)            # seat base
# torn seat cushion: jagged burst seam, fabric flaps peeled back
poly([(300, 700), (420, 660), (470, 706), (560, 652), (640, 700), (724, 664),
      (740, 760), (620, 800), (470, 776), (330, 806), (286, 748)],
     (245, 214, 160), INK, 5)
poly([(300, 700), (392, 716), (330, 806), (286, 748)], SOFA_L, INK, 4)   # left flap
poly([(724, 664), (740, 760), (648, 730), (640, 700)], SOFA, INK, 4)     # right flap
for x, y in [(392, 716), (470, 706), (560, 706), (648, 730)]:            # stitching
    line([(x - 14, y), (x + 14, y)], INK, 3)

# fluff erupting behind / around the dog
fluff_cloud(330, 640, 92, 1)
fluff_cloud(700, 636, 96, 2)
fluff_cloud(512, 700, 120, 3)
fluff_cloud(238, 730, 64, 4)
fluff_cloud(792, 726, 68, 5)

# ---------- the dog: sitting proudly, denying everything ----------
# tail curled out to the right, fluff stuck to it
line([(620, 790), (730, 820), (800, 786)], GOLD_D, 44)
line([(620, 790), (730, 820), (800, 786)], GOLD, 30)
fluff_cloud(792, 778, 34, 6)
# haunches + body
ellipse([356, 548, 668, 856], GOLD, INK, 6)
ellipse([330, 730, 470, 862], GOLD_D, INK, 5)
ellipse([554, 730, 694, 862], GOLD_D, INK, 5)
ellipse([420, 548, 604, 850], CREAM)                       # chest
for i in range(4):                                          # chest feathering
    y = 660 + i * 40
    line([(466, y), (512, y + 18), (558, y)], (238, 210, 168), 5)
# front legs planted either side of the evidence, paws forward
rrect([404, 720, 468, 856], 30, GOLD, INK, 5)
rrect([556, 720, 620, 856], 30, GOLD, INK, 5)
ellipse([390, 826, 482, 876], CREAM, INK, 5)
ellipse([542, 826, 634, 876], CREAM, INK, 5)
for x in (420, 448, 572, 600):
    line([(x, 838), (x, 862)], INK, 4)
# ears (behind head)
ellipse([356, 330, 472, 600], GOLD_D, INK, 6)
ellipse([552, 330, 668, 600], GOLD_D, INK, 6)
# head
ellipse([392, 300, 632, 560], GOLD, INK, 6)
ellipse([440, 300, 584, 420], (244, 188, 104))             # forehead light
# muzzle
ellipse([442, 442, 582, 552], CREAM, INK, 5)
ellipse([478, 452, 546, 500], (52, 40, 38))                # nose
ellipse([492, 458, 518, 476], (120, 104, 100))             # nose shine
line([(512, 500), (512, 520)], INK, 5)
# calm, flat, absolutely-not-guilty mouth
d.arc(sc(478, 496, 546, 548), start=15, end=165, fill=INK, width=5 * S)
# half-lidded eyes glancing sideways, brows raised in innocence
for cx in (462, 562):
    ellipse([cx - 27, 386, cx + 27, 432], (255, 255, 255), INK, 4)
    ellipse([cx - 4, 394, cx + 24, 428], (52, 40, 38))     # pupils looking right
    ellipse([cx + 8, 398, cx + 18, 410], (255, 255, 255))
    d.pieslice(sc(cx - 30, 372, cx + 30, 430), start=180, end=360, fill=GOLD)  # heavy lid
    line([(cx - 28, 402), (cx + 28, 402)], INK, 5)
    d.arc(sc(cx - 30, 336, cx + 30, 386), start=200, end=340, fill=GOLD_D, width=8 * S)  # brow
# fluff on top of the head — he has no idea how it got there
fluff_cloud(512, 298, 40, 8)
fluff_cloud(430, 540, 30, 9)                                # fluff on cheek

# ---------- fluff everywhere ----------
for cx, cy, r, seed in [(180, 880, 56, 11), (850, 884, 60, 12), (512, 916, 66, 13),
                        (300, 930, 44, 14), (724, 936, 46, 15), (140, 640, 40, 16),
                        (884, 620, 42, 17), (250, 470, 30, 18), (782, 452, 32, 19)]:
    fluff_cloud(cx, cy, r, seed)
for _ in range(46):                                         # drifting tufts in the air
    x, y, r = rng.uniform(60, 964), rng.uniform(300, 760), rng.uniform(7, 17)
    if 380 < x < 650 and 290 < y < 580:
        continue
    ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], FLUFF, FLUFF_SH, 2)

# ---------- speech bubble ----------
bubble = [296, 40, 990, 252]
poly([(560, 238), (640, 238), (566, 322)], (255, 255, 255), INK, 6)   # tail
d.rectangle(sc(556, 226, 646, 248), fill=(255, 255, 255))             # tail seam cover
rrect(bubble, 54, (255, 255, 255), INK, 7)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 52 * S)
lines = ["“I have never seen", "this cushion before.”"]
for i, text in enumerate(lines):
    d.text(sc(643, 106 + i * 74), text, font=font, fill=INK, anchor="mm")

img = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, optimize=True)
print(f"wrote {OUT}: {img.size[0]}x{img.size[1]}, {os.path.getsize(OUT) / 1024:.1f} KiB")
