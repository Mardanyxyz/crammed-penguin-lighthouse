"""Render the crammed-keeper penguin picture at build time (Pillow)."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = 3
W = 1024
img = Image.new("RGB", (W * F, W * F), (10, 18, 48))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return [x * F for x in v]


def ell(box, **kw):
    d.ellipse(sc(box), **kw)


def poly(pts, **kw):
    d.polygon([(x * F, y * F) for x, y in pts], **kw)


def line(pts, fill, width=4):
    d.line([(x * F, y * F) for x, y in pts], fill=fill, width=width * F, joint="curve")


def arc(box, a0, a1, fill, width=4):
    d.arc(sc(box), a0, a1, fill=fill, width=width * F)


def rrect(box, r, **kw):
    d.rounded_rectangle(sc(box), radius=r * F, **kw)


# --- sky gradient ---
for y in range(W):
    t = y / W
    r = int(8 + 26 * t)
    g = int(16 + 34 * t)
    b = int(52 + 58 * t)
    d.line([(0, y * F), (W * F, y * F)], fill=(r, g, b), width=F)

random.seed(7)
for _ in range(150):
    x, y = random.uniform(0, W), random.uniform(0, 620)
    s = random.choice([1.6, 2.2, 3.0])
    a = random.randint(90, 230)
    ell([x - s, y - s, x + s, y + s], fill=(255, 246, 214, a))

# crescent moon, top left
ell([70, 60, 190, 180], fill=(250, 232, 178, 255))
ell([108, 48, 218, 168], fill=(13, 24, 62, 255))

# --- sea ---
poly([(0, 760), (1024, 760), (1024, 1024), (0, 1024)], fill=(13, 62, 92, 255))
for i in range(26):
    y = 786 + i * 9.5
    off = (i % 2) * 34
    for x in range(-40 + off, 1060, 118):
        arc([x, y, x + 64, y + 22], 15, 165, (86, 160, 190, 120), 3)

# warm light pool on the water, right of the rock
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.polygon([(520 * F, 300 * F), (1010 * F, 700 * F), (1010 * F, 900 * F),
            (560 * F, 760 * F)], fill=(255, 196, 92, 46))
gd.ellipse([330 * F, 120 * F, 760 * F, 560 * F], fill=(255, 205, 105, 52))
glow = glow.filter(ImageFilter.GaussianBlur(38 * F))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# --- rocky islet ---
poly([(250, 820), (330, 730), (470, 705), (620, 725), (700, 820),
      (660, 865), (300, 865)], fill=(52, 58, 86, 255))
poly([(330, 730), (470, 705), (620, 725), (560, 770), (400, 772)],
     fill=(74, 82, 112, 255))
for x, y, s in [(330, 800, 26), (600, 805, 34), (470, 828, 22)]:
    ell([x - s, y - s * 0.45, x + s, y + s * 0.45], fill=(40, 46, 72, 255))

# --- tiny lighthouse tower (penguin is far too big for it) ---
# tapered tower body, cream with red bands
poly([(356, 748), (392, 380), (632, 380), (668, 748)], fill=(250, 238, 214, 255))
for y0, y1 in [(452, 522), (596, 666)]:
    t0 = (y0 - 380) / 368
    t1 = (y1 - 380) / 368
    poly([(392 - 36 * t0, y0), (632 + 36 * t0, y0),
          (632 + 36 * t1, y1), (392 - 36 * t1, y1)], fill=(216, 72, 64, 255))
line([(356, 748), (392, 380)], (120, 70, 60, 255), 6)
line([(668, 748), (632, 380)], (120, 70, 60, 255), 6)

# gallery deck + railing
rrect([344, 352, 680, 388], 12, fill=(44, 48, 78, 255))
for x in range(362, 672, 26):
    line([(x, 352), (x, 318)], (44, 48, 78, 255), 5)
line([(352, 320), (672, 320)], (44, 48, 78, 255), 6)

# lamp room glass behind the penguin's head
rrect([398, 192, 626, 356], 18, fill=(255, 214, 120, 255))
rrect([398, 192, 626, 356], 18, outline=(44, 48, 78, 255), width=8 * F)
line([(512, 196), (512, 352)], (44, 48, 78, 160), 5)
# roof, pushed up / tilted by the head inside
poly([(372, 210), (512, 96), (658, 196), (626, 220), (512, 142), (400, 228)],
     fill=(196, 56, 58, 255))
poly([(400, 228), (512, 142), (626, 220)], fill=(216, 72, 64, 255))
ell([498, 82, 528, 112], fill=(250, 196, 84, 255))

# the lamp itself: a glowing orb squeezed beside his cheek
for rad, alpha in [(92, 55), (68, 85), (50, 255)]:
    ell([570 - rad, 270 - rad, 570 + rad, 270 + rad],
        fill=(255, 226, 140, alpha))
ell([536, 236, 604, 304], fill=(255, 248, 205, 255))
rrect([552, 306, 588, 330], 6, fill=(90, 64, 44, 255))
for ang in (-38, -14, 12, 36):
    x2 = 570 + 150 * math.cos(math.radians(ang))
    y2 = 270 + 150 * math.sin(math.radians(ang))
    line([(626, 270 + (y2 - 270) * 0.42), (x2 + 60, y2)], (255, 214, 120, 150), 7)

# --- penguin: head crammed in the lamp room ---
ell([388, 176, 540, 368], fill=(30, 34, 56, 255))          # head
ell([416, 230, 524, 362], fill=(255, 252, 244, 255))        # face
ell([436, 254, 468, 300], fill=(30, 34, 56, 255))           # eye patch L
ell([480, 254, 512, 300], fill=(30, 34, 56, 255))           # eye patch R
ell([446, 268, 460, 286], fill=(255, 255, 255, 255))
ell([490, 268, 504, 286], fill=(255, 255, 255, 255))
ell([450, 274, 458, 284], fill=(20, 20, 34, 255))
ell([494, 274, 502, 284], fill=(20, 20, 34, 255))
# heavy sleepy eyelids
arc([434, 248, 470, 286], 180, 360, (30, 34, 56, 255), 9)
arc([478, 248, 514, 286], 180, 360, (30, 34, 56, 255), 9)
# beak, squashed against the glass
poly([(454, 306), (496, 306), (475, 332)], fill=(245, 150, 52, 255))
# rosy cheeks from the lamp warmth
ell([420, 306, 450, 330], fill=(248, 150, 130, 170))
ell([502, 306, 532, 330], fill=(248, 150, 130, 170))
# nightcap flopped over one side
poly([(402, 200), (448, 132), (522, 152), (514, 198), (464, 172), (422, 216)],
     fill=(64, 110, 190, 255))
line([(402, 204), (518, 198)], (250, 238, 214, 255), 13)
ell([430, 116, 468, 154], fill=(250, 238, 214, 255))
# glass frame redrawn over the squeezed head so the lamp room reads as glass
rrect([398, 192, 626, 356], 18, outline=(44, 48, 78, 255), width=8 * F)
line([(398, 356), (626, 356)], (44, 48, 78, 255), 8)

# belly bursting out of the tower's middle, stripes still showing at the sides
ell([424, 448, 600, 700], fill=(30, 34, 56, 255))
ell([456, 482, 570, 694], fill=(255, 252, 244, 255))
# cracked tower plaster either side of the belly
for pts in [[(420, 500), (398, 540), (416, 584)], [(604, 500), (626, 542), (608, 586)]]:
    line(pts, (120, 70, 60, 255), 5)

# flippers: one shielding the lamp, one gripping the gallery rail
poly([(548, 436), (648, 348), (688, 382), (598, 506), (554, 496)],
     fill=(30, 34, 56, 255))
poly([(452, 456), (356, 400), (330, 442), (424, 532), (456, 506)],
     fill=(30, 34, 56, 255))
# scarf tails flying
poly([(456, 394), (366, 432), (382, 470), (464, 438)], fill=(216, 72, 64, 255))
poly([(464, 424), (392, 490), (426, 516), (486, 452)], fill=(196, 56, 58, 255))
rrect([446, 370, 578, 412], 18, fill=(216, 72, 64, 255))

# feet sticking out of the door at the base
rrect([462, 676, 562, 752], 26, fill=(70, 44, 52, 255))
ell([448, 724, 522, 762], fill=(245, 150, 52, 255))
ell([512, 724, 586, 762], fill=(245, 150, 52, 255))
for x in (468, 490, 532, 554):
    line([(x, 742), (x, 758)], (190, 105, 34, 255), 4)
# one more foot poking from a side window
rrect([606, 540, 656, 606], 14, fill=(70, 44, 52, 255))
ell([632, 566, 706, 604], fill=(245, 150, 52, 255))
# small lit window on the other side of the tower
rrect([372, 540, 420, 606], 14, fill=(255, 214, 120, 255))
rrect([372, 540, 420, 606], 14, outline=(70, 44, 52, 255), width=5 * F)


def boat(cx, cy, s, hull, sail):
    poly([(cx - 74 * s, cy), (cx + 74 * s, cy), (cx + 48 * s, cy + 40 * s),
          (cx - 48 * s, cy + 40 * s)], fill=hull)
    line([(cx, cy), (cx, cy - 104 * s)], (90, 60, 44, 255), 6)
    poly([(cx + 6 * s, cy - 100 * s), (cx + 6 * s, cy - 12 * s),
          (cx + 58 * s, cy - 12 * s)], fill=sail)
    poly([(cx - 6 * s, cy - 88 * s), (cx - 6 * s, cy - 12 * s),
          (cx - 46 * s, cy - 12 * s)], fill=(250, 238, 214, 255))
    # closed sleepy eye on the hull + nightcap on the mast
    arc([cx - 30 * s, cy + 8 * s, cx + 2 * s, cy + 30 * s], 15, 165,
        (255, 240, 210, 255), 4)
    poly([(cx - 16 * s, cy - 104 * s), (cx + 22 * s, cy - 122 * s),
          (cx + 16 * s, cy - 96 * s)], fill=(64, 110, 190, 255))
    ell([cx + 14 * s, cy - 130 * s, cx + 34 * s, cy - 110 * s],
        fill=(250, 238, 214, 255))


boat(838, 800, 1.05, (150, 74, 58, 255), (250, 214, 150, 255))
boat(168, 838, 0.8, (74, 104, 150, 255), (250, 238, 214, 255))

# Zzz drifting from the boats
try:
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44 * F)
    font_s = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30 * F)
except OSError:
    font = font_s = ImageFont.load_default()
d.text((905 * F, 640 * F), "Z", font=font, fill=(190, 216, 255, 235))
d.text((940 * F, 606 * F), "z", font=font_s, fill=(190, 216, 255, 200))
d.text((86 * F, 706 * F), "Z", font=font_s, fill=(190, 216, 255, 220))

out = img.resize((W, W), Image.LANCZOS)
out.save("penguin.png", optimize=True)
print("wrote penguin.png", out.size)
