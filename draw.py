#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news poster (entry.png).

Pure PIL drawing, no network, deterministic: the same script run twice
writes byte-identical output. Rendered locally; main.py only copies the
finished PNG into /output.
"""
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (13, 34, 56)
NAVY2 = (19, 50, 78)
CREAM = (247, 243, 232)
PAPER = (253, 251, 244)
GOLD = (214, 164, 62)
RED = (176, 42, 34)
BLUE = (38, 84, 150)
GREEN = (46, 125, 72)
TEAL = (43, 122, 120)
INK = (26, 30, 36)
GREY = (104, 110, 118)
LINE = (205, 199, 182)
DARKLINE = (9, 24, 40)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_KICK = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 40)
F_HEAD2 = font("DejaVuSans-Bold.ttf", 30)
F_DECK = font("DejaVuSans.ttf", 23)
F_BODY = font("DejaVuSans.ttf", 21)
F_SMALL = font("DejaVuSans.ttf", 18)
F_TINY = font("DejaVuSans-Bold.ttf", 15)
F_SERIF = font("DejaVuSerif-Bold.ttf", 30)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, box, fill=PAPER, outline=None, radius=14, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=F_KICK, fill=color)
    return y + 26


def body(draw, x, y, text, max_w, leading=28, color=INK, fnt=F_BODY):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# ---- header band ----
d.rectangle([0, 0, W, 158], fill=NAVY2)
d.line([0, 158, W, 158], fill=GOLD, width=3)
d.text((28, 26), "SUNDAY  \u2022  WORLD NEWS IN ONE IMAGE", font=F_KICK, fill=GOLD)
d.text((28, 52), "29 NOVEMBER 2026", font=F_TITLE, fill=CREAM)
d.text((28, 126), "One day, summed up: the stories the world woke to, voted on, and braced for.",
       font=F_SMALL, fill=(196, 205, 214))
# small globe mark, top right
cx, cy, r = 936, 78, 46
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=None)
d.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=GOLD, width=2)
d.ellipse([cx - 20, cy - r, cx + 20, cy + r], outline=GOLD, width=2)
d.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)
d.line([cx - r, cy - 22, cx + r, cy - 22], fill=GOLD, width=2)
d.line([cx - r, cy + 22, cx + r, cy + 22], fill=GOLD, width=2)

# ---- LEAD: Spain (left, large) ----
panel(d, [28, 176, 618, 530])
x0, y0 = 52, 196
y0 = kicker(d, x0, y0, "LEAD  \u2022  SPAIN VOTES")
d.text((x0, y0), "SPAIN TURNS RIGHT", font=F_HEAD, fill=INK)
y0 += 50
y0 = body(d, x0, y0, "S\u00e1nchez concedes after eight years as the PP and Vox pass the 176-seat majority.", 540, leading=28)
y0 += 8
# ballot box pictogram, left; seat bars, right of it
bx, by = x0, y0
d.rectangle([bx, by + 34, bx + 104, by + 104], fill=RED, outline=INK, width=2)
d.rectangle([bx + 8, by + 26, bx + 96, by + 40], fill=(140, 30, 24), outline=INK, width=2)
d.rectangle([bx + 38, by + 30, bx + 66, by + 34], fill=INK)
# seat bars
bars = [("PP", 134, BLUE), ("PSOE", 115, RED), ("Vox", 53, GREEN)]
bar_x, bar_w_max = 186, 330
bar_y = y0 + 2
for label, seats, col in bars:
    d.text((bar_x, bar_y - 2), label, font=F_TINY, fill=INK)
    d.rectangle([bar_x + 58, bar_y, bar_x + 58 + bar_w_max, bar_y + 22], fill=(232, 229, 218))
    wpx = int(bar_w_max * seats / 350)
    d.rectangle([bar_x + 58, bar_y, bar_x + 58 + wpx, bar_y + 22], fill=col)
    d.text((bar_x + 58 + bar_w_max + 8, bar_y - 2), str(seats), font=F_TINY, fill=INK)
    bar_y += 28
# majority marker at 176/350 across the bar track
mx = bar_x + 58 + int(bar_w_max * 176 / 350)
d.line([mx, y0 - 4, mx, bar_y - 8], fill=INK, width=2)
d.text((mx - 34, bar_y - 2), "176 = majority", font=F_TINY, fill=INK)
y0 = bar_y + 30
d.line([x0, y0, 594, y0], fill=LINE, width=2)
y0 += 10
y0 = body(d, x0, y0, "Record turnout, about 4 in 5 voters. Feij\u00f3o to lead; Vox enters national government talks for the first time.", 540, leading=26, fnt=F_SMALL, color=(58, 64, 72))

# ---- Hormuz (right) ----
panel(d, [638, 176, 996, 530])
x1, y1 = 662, 196
y1 = kicker(d, x1, y1, "THE GULF  \u2022  HORMUZ")
d.text((x1, y1), "MINES HIT TANKERS", font=font("DejaVuSans-Bold.ttf", 28), fill=INK)
y1 += 42
y1 = body(d, x1, y1, "Iran says two tankers hit mines early Sunday; the U.S. destroyed a mine-laying drone, CENTCOM says.", 310, leading=27)
y1 += 6
# tanker pictogram
tx, ty = x1, y1
d.polygon([(tx, ty + 40), (tx + 250, ty + 40), (tx + 226, ty + 68), (tx + 20, ty + 68)], fill=(60, 60, 64), outline=INK)
d.rectangle([tx + 34, ty + 16, tx + 120, ty + 40], fill=RED, outline=INK, width=2)
d.rectangle([tx + 128, ty + 22, tx + 196, ty + 40], fill=(120, 40, 34), outline=INK, width=2)
d.rectangle([tx + 206, ty + 6, tx + 232, ty + 40], fill=CREAM, outline=INK, width=2)
for wx in range(tx, tx + 260, 44):
    d.arc([wx, ty + 66, wx + 40, ty + 84], 0, 180, fill=TEAL, width=3)
# spiked mines
for mx2, my2 in [(tx + 268, ty + 10), (tx + 292, ty + 44)]:
    d.ellipse([mx2 - 13, my2 - 13, mx2 + 13, my2 + 13], fill=INK)
    for ang in range(0, 360, 45):
        ax = mx2 + int(20 * math.cos(math.radians(ang)))
        ay = my2 + int(20 * math.sin(math.radians(ang)))
        d.line([mx2, my2, ax, ay], fill=INK, width=3)
        d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=INK)
y1 = ty + 96
d.line([x1, y1, 972, y1], fill=LINE, width=2)
y1 += 10
y1 = body(d, x1, y1, "Tanker claims unverified; SpaceX denies Starlink report.", 310, leading=22, fnt=F_SMALL, color=(58, 64, 72))

# ---- middle row: three tiles ----
tiles = [
    (28, "MIDDLE EAST", "TROOPS FOR RIYADH",
     "Pakistan sends troops to aid Saudi Arabia against Houthi attacks.", "shield"),
    (362, "UKRAINE", "RECORD DRONE NIGHT",
     "Russia claims 1,246 drones downed overnight; strikes kill at least 10.", "drone"),
    (696, "GAZA  \u2022  ISRAEL", "A FORCE, A SPLIT",
     "Israel approves a pilot Gaza force; Eisenkot ends unity talks.", "helmet"),
]
for tx0, kick, head, deck, icon in tiles:
    panel(d, [tx0, 546, tx0 + 300, 792])
    ty0 = 564
    ty0 = kicker(d, tx0 + 24, ty0, kick)
    # icon row
    ix, iy = tx0 + 24, ty0 + 6
    if icon == "shield":
        d.polygon([(ix + 22, iy), (ix + 44, iy + 8), (ix + 44, iy + 30), (ix + 22, iy + 48), (ix, iy + 30), (ix, iy + 8)], outline=TEAL, width=3)
        d.text((ix + 13, iy + 14), "\u2605", font=font("DejaVuSans-Bold.ttf", 22), fill=TEAL)
    elif icon == "drone":
        d.line([ix + 6, iy + 8, ix + 38, iy + 40], fill=INK, width=3)
        d.line([ix + 38, iy + 8, ix + 6, iy + 40], fill=INK, width=3)
        for px, py in [(ix + 4, iy + 6), (ix + 40, iy + 6), (ix + 4, iy + 42), (ix + 40, iy + 42)]:
            d.ellipse([px - 8, py - 8, px + 8, py + 8], outline=INK, width=3)
        d.rectangle([ix + 15, iy + 17, ix + 29, iy + 31], fill=INK)
    else:
        d.arc([ix, iy, ix + 44, iy + 40], 180, 360, fill=INK, width=3)
        d.line([ix - 6, iy + 38, ix + 50, iy + 38], fill=INK, width=3)
        d.line([ix + 22, iy, ix + 22, iy - 8], fill=INK, width=3)
    d.text((tx0 + 24, ty0 + 58), head, font=font("DejaVuSans-Bold.ttf", 21), fill=INK)
    body(d, tx0 + 24, ty0 + 94, deck, 252, leading=26)

# ---- bottom strip: also on 29 Nov ----
panel(d, [28, 806, 996, 936], fill=NAVY2, outline=GOLD, width=2)
d.text((52, 822), "ALSO ON 29 NOV", font=F_KICK, fill=GOLD)
cols = [
    ("MYANMAR", "Airstrikes kill 50 over the weekend."),
    ("HEALTH", "Measles deaths hit historic low, WHO says."),
    ("MONEY", "Black Friday online sales hit $13.1bn."),
    ("CULTURE", "Mike Love, Beach Boys co-founder, dies at 85."),
]
cx0 = 52
for kick, txt in cols:
    d.text((cx0, 852), kick, font=F_TINY, fill=GOLD)
    body(d, cx0, 872, txt, 212, leading=22, fnt=F_SMALL, color=CREAM)
    cx0 += 236
d.line([52, 918, 972, 918], fill=(52, 84, 112), width=1)

# ---- footer ----
d.text((28, 950), "TOMORROW: Rodrigo Duterte\u2019s ICC trial opens in The Hague  \u2022  All stories first reported 29 November 2026.",
       font=F_SMALL, fill=(196, 205, 214))
d.text((28, 976), "Drawn for the day. Followed on 29 Nov: UNICEF on the Kunar school blast; DR Congo Ebola toll passes 6,000.",
       font=F_SMALL, fill=(140, 152, 164))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
