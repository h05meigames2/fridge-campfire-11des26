#!/usr/bin/env python3
"""Procedurally draw 'Campfire Stories' — foods roasting marshmallows
around a glowing hot-sauce bottle inside a fridge at 3 a.m.
Rendered at 2x and downscaled for smooth edges. Output: entry.png 1024x1024.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pt(x, y):
    return (sc(x), sc(y))


img = Image.new("RGB", (W, H), (8, 22, 48))
d = ImageDraw.Draw(img, "RGBA")

# ---------- background gradient (night fridge blue) ----------
for y in range(H):
    t = y / H
    r = int(10 + 18 * t)
    g = int(28 + 34 * t)
    b = int(62 + 52 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# fridge interior frame
d.rounded_rectangle(box(38, 34, 986, 990), radius=sc(46),
                    fill=(24, 58, 104, 255), outline=(150, 200, 235, 255),
                    width=sc(10))
d.rounded_rectangle(box(62, 58, 962, 966), radius=sc(36),
                    fill=(18, 46, 88, 255))

# frost speckles / cold sparkles
import random
random.seed(7)
for _ in range(90):
    x, y = random.uniform(90, 934), random.uniform(90, 940)
    r = random.uniform(2, 5)
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(200, 230, 255, 90))

# ---------- shelves ----------
def shelf(y):
    d.rounded_rectangle(box(78, y, 946, y + 22), radius=sc(10),
                        fill=(140, 195, 230, 255))
    d.rounded_rectangle(box(78, y, 946, y + 9), radius=sc(5),
                        fill=(205, 235, 255, 255))

# top shelf with sleepy jars / bottles silhouettes
shelf(238)
def jar(cx, base, w, h, body, lid):
    d.rounded_rectangle(box(cx - w/2, base - h, cx + w/2, base),
                        radius=sc(16), fill=body)
    d.rounded_rectangle(box(cx - w/2 + 6, base - h - 20, cx + w/2 - 6, base - h + 4),
                        radius=sc(8), fill=lid)
    # sleepy closed eyes
    for ex in (-w*0.2, w*0.2):
        d.arc(box(cx + ex - 13, base - h*0.62, cx + ex + 13, base - h*0.62 + 18),
              start=15, end=165, fill=(20, 30, 50, 255), width=sc(5))

jar(150, 238, 92, 128, (120, 180, 120, 255), (70, 110, 70, 255))
jar(268, 238, 76, 104, (215, 160, 90, 255), (150, 95, 50, 255))
jar(760, 238, 84, 118, (190, 120, 150, 255), (130, 70, 100, 255))
# milk carton top-left-ish
d.polygon([pt(352, 238), pt(352, 150), pt(388, 118), pt(424, 150), pt(424, 238)],
          fill=(225, 235, 245, 255))
d.polygon([pt(352, 150), pt(388, 118), pt(424, 150)], fill=(120, 180, 230, 255))
for ex in (372, 404):
    d.arc(box(ex - 11, 178, ex + 11, 194), start=15, end=165,
          fill=(30, 50, 80, 255), width=sc(5))

# clock showing 3:00 (top right, no text)
cx, cy, cr = 884, 150, 58
d.ellipse(box(cx - cr, cy - cr, cx + cr, cy + cr), fill=(240, 246, 252, 255),
          outline=(40, 70, 110, 255), width=sc(8))
for ang in range(0, 360, 90):
    a = math.radians(ang)
    d.line([pt(cx + 42*math.sin(a), cy - 42*math.cos(a)),
            pt(cx + 50*math.sin(a), cy - 50*math.cos(a))],
           fill=(40, 70, 110, 255), width=sc(6))
d.line([pt(cx, cy), pt(cx, cy - 40)], fill=(30, 40, 60, 255), width=sc(8))   # minute -> 12
d.line([pt(cx, cy), pt(cx + 30, cy)], fill=(220, 60, 50, 255), width=sc(10))  # hour -> 3
d.ellipse(box(cx - 7, cy - 7, cx + 7, cy + 7), fill=(30, 40, 60, 255))

# bottom shelf (the "ground" they sit on)
shelf(884)

# ---------- campfire glow (behind everything central) ----------
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r, a in [(460, 42), (375, 60), (290, 85), (205, 115), (135, 150)]:
    gd.ellipse(box(512 - r, 560 - r, 512 + r, 560 + r), fill=(255, 140, 30, a))
glow = glow.filter(ImageFilter.GaussianBlur(sc(38)))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# warm pool of light on the shelf floor
d.ellipse(box(190, 800, 834, 920), fill=(255, 150, 50, 70))

# ---------- logs under the bottle ----------
def log(x0, y0, x1, y1):
    d.line([pt(x0, y0), pt(x1, y1)], fill=(110, 66, 34, 255), width=sc(34))
    d.line([pt(x0, y0), pt(x1, y1)], fill=(140, 88, 46, 255), width=sc(22))
    d.ellipse(box(x1 - 17, y1 - 17, x1 + 17, y1 + 17), fill=(205, 160, 105, 255))
    d.ellipse(box(x1 - 9, y1 - 9, x1 + 9, y1 + 9), outline=(150, 105, 60, 255), width=sc(4))

log(512, 782, 398, 830)
log(512, 782, 626, 830)
log(512, 800, 430, 848)
log(512, 800, 596, 848)

# ---------- flames around bottle base ----------
def flame(cx, base, w, h, col, lean=0):
    """Teardrop flame: wide base, curving to a tip offset by `lean`."""
    pts = []
    for i in range(21):  # left side, base -> tip
        t = i / 20
        x = cx - w * (1 - t) ** 0.75 * (0.55 + 0.45 * math.sin(math.pi * min(t * 1.6, 1))) + lean * t * t
        y = base - h * t
        pts.append(pt(x, y))
    for i in range(20, -1, -1):  # right side, tip -> base
        t = i / 20
        x = cx + w * (1 - t) ** 0.75 * (0.55 + 0.45 * math.sin(math.pi * min(t * 1.6, 1))) + lean * t * t
        y = base - h * t
        pts.append(pt(x, y))
    d.polygon(pts, fill=col)

flame(408, 812, 62, 250, (255, 96, 16, 240), lean=-26)
flame(616, 812, 62, 250, (255, 96, 16, 240), lean=26)
flame(448, 812, 48, 190, (255, 150, 24, 240), lean=-14)
flame(576, 812, 48, 190, (255, 150, 24, 240), lean=14)

# ---------- hot sauce bottle (the campfire itself) ----------
bx = 512
# body
d.rounded_rectangle(box(bx - 80, 486, bx + 80, 792), radius=sc(42),
                    fill=(216, 32, 26, 255), outline=(120, 12, 10, 255), width=sc(6))
# shoulders + neck
d.polygon([pt(bx - 80, 526), pt(bx - 34, 448), pt(bx + 34, 448), pt(bx + 80, 526)],
          fill=(216, 32, 26, 255))
d.rectangle(box(bx - 34, 416, bx + 34, 456), fill=(216, 32, 26, 255))
# cap (pointed nozzle, like a flame tip base)
d.rounded_rectangle(box(bx - 40, 372, bx + 40, 420), radius=sc(12),
                    fill=(46, 160, 74, 255), outline=(28, 110, 48, 255), width=sc(5))
for gx in range(-28, 29, 14):
    d.line([pt(bx + gx, 380), pt(bx + gx, 412)], fill=(28, 110, 48, 255), width=sc(5))
# little flame dancing on the cap
flame(bx, 374, 30, 92, (255, 130, 20, 255), lean=10)
flame(bx, 372, 16, 58, (255, 215, 90, 255), lean=7)
# label with a chili-flame emblem (no text)
d.rounded_rectangle(box(bx - 56, 576, bx + 56, 700), radius=sc(20),
                    fill=(255, 240, 205, 255))
flame(bx, 688, 32, 88, (230, 60, 24, 255))
flame(bx, 686, 17, 54, (255, 170, 40, 255))
# glossy highlight
d.rounded_rectangle(box(bx - 64, 508, bx - 42, 760), radius=sc(10),
                    fill=(255, 255, 255, 90))
# front flame tongues licking up the bottle base
flame(452, 820, 52, 168, (255, 110, 18, 245), lean=-16)
flame(572, 820, 52, 168, (255, 110, 18, 245), lean=16)
flame(512, 826, 58, 138, (255, 160, 28, 245))
flame(512, 822, 30, 88, (255, 222, 96, 255))
# sparks rising
for (sx, sy, sr) in [(452, 300, 7), (566, 262, 6), (512, 208, 5), (606, 340, 5),
                     (418, 372, 5), (548, 150, 4)]:
    d.ellipse(box(sx - sr, sy - sr, sx + sr, sy + sr), fill=(255, 190, 70, 255))

# ---------- helpers for characters ----------
def eye(cx, cy, r=17, look=(0, 0), happy=False):
    if happy:
        d.arc(box(cx - r, cy - r*0.7, cx + r, cy + r*0.9), start=190, end=350,
              fill=(25, 25, 35, 255), width=sc(8))
        return
    d.ellipse(box(cx - r, cy - r*1.15, cx + r, cy + r*1.15), fill=(255, 255, 255, 255))
    d.ellipse(box(cx + look[0] - r*0.48, cy + look[1] - r*0.55,
                  cx + look[0] + r*0.48, cy + look[1] + r*0.55),
              fill=(25, 25, 35, 255))
    d.ellipse(box(cx + look[0] - 4, cy + look[1] - 9,
                  cx + look[0] + 5, cy + look[1]), fill=(255, 255, 255, 255))

def mouth_open(cx, cy, w=26, h=30):
    d.pieslice(box(cx - w, cy - h*0.4, cx + w, cy + h), start=0, end=180,
               fill=(90, 30, 30, 255))
    d.pieslice(box(cx - w*0.55, cy + h*0.28, cx + w*0.55, cy + h*0.92),
               start=0, end=180, fill=(235, 110, 120, 255))

def smile(cx, cy, w=26):
    d.arc(box(cx - w, cy - w*0.75, cx + w, cy + w*0.75), start=15, end=165,
          fill=(25, 25, 35, 255), width=sc(8))

def cheek(cx, cy, r=17):
    d.ellipse(box(cx - r, cy - r*0.65, cx + r, cy + r*0.65), fill=(255, 120, 110, 130))

def stick(x0, y0, x1, y1):
    d.line([pt(x0, y0), pt(x1, y1)], fill=(160, 110, 64, 255), width=sc(9))

def marshmallow(cx, cy, ang_deg, burnt=False):
    """Rounded marshmallow rotated toward the fire."""
    a = math.radians(ang_deg)
    # draw on its own tile then rotate
    tile = Image.new("RGBA", (sc(120), sc(120)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    body = (52, 44, 42, 255) if burnt else (255, 248, 238, 255)
    edge = (25, 20, 18, 255) if burnt else (205, 180, 150, 255)
    td.rounded_rectangle([sc(28), sc(38), sc(92), sc(82)], radius=sc(20),
                         fill=body, outline=edge, width=sc(4))
    td.rounded_rectangle([sc(28), sc(38), sc(92), sc(56)], radius=sc(16),
                         fill=(90, 78, 72, 255) if burnt else (255, 232, 200, 255))
    tile = tile.rotate(-ang_deg, resample=Image.BICUBIC, center=(sc(60), sc(60)))
    img.paste(tile, (int(sc(cx) - sc(60)), int(sc(cy) - sc(60))), tile)
    if burnt:
        # smoke curls
        for i, (ox, oy, r) in enumerate([(6, -46, 10), (20, -72, 13), (12, -100, 16)]):
            d.ellipse(box(cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r),
                      fill=(200, 210, 225, 120 - i * 30))

# ---------- PICKLE (left) ----------
px, py = 218, 640
d.rounded_rectangle(box(px - 66, py - 190, px + 66, py + 215), radius=sc(66),
                    fill=(74, 168, 66, 255), outline=(38, 105, 40, 255), width=sc(7))
for (bxp, byp) in [(px - 34, py - 130), (px + 30, py - 96), (px - 26, py + 60),
                   (px + 34, py + 120), (px - 38, py + 160)]:
    d.ellipse(box(bxp - 11, byp - 11, bxp + 11, byp + 11), fill=(120, 205, 100, 255))
eye(px - 28, py - 108, 19, look=(7, 2))
eye(px + 30, py - 108, 19, look=(7, 2))
d.ellipse(box(px - 17, py - 78, px + 21, py - 30), fill=(90, 30, 30, 255))
d.ellipse(box(px - 8, py - 52, px + 12, py - 34), fill=(235, 110, 120, 255))
cheek(px - 46, py - 58)
cheek(px + 50, py - 58)
d.line([pt(px - 56, py + 6), pt(px - 104, py - 74)], fill=(38, 105, 40, 255), width=sc(20))
d.ellipse(box(px - 120, py - 94, px - 88, py - 62), fill=(74, 168, 66, 255))
# arm + stick to fire
d.line([pt(px + 56, py + 30), pt(px + 118, py + 6)], fill=(38, 105, 40, 255), width=sc(20))
stick(px + 108, py + 8, 392, 600)
marshmallow(400, 596, -8)

# ---------- CARROT (right) ----------
kx, ky = 806, 640
d.polygon([pt(kx - 62, ky - 120), pt(kx + 62, ky - 120), pt(kx + 6, ky + 222)],
          fill=(246, 128, 32, 255), outline=(190, 88, 18, 255), width=sc(7))
for (lx, ly, lw) in [(kx - 34, ky + 18, 34), (kx + 8, ky + 78, 30), (kx - 18, ky + 132, 22)]:
    d.line([pt(lx, ly), pt(lx + lw, ly + 6)], fill=(200, 92, 20, 255), width=sc(8))
# leafy top
for ang, ln in [(-38, 92), (-12, 112), (16, 104), (40, 84)]:
    a = math.radians(ang)
    ex, ey = kx + ln * math.sin(a), ky - 118 - ln * math.cos(a)
    d.line([pt(kx, ky - 116), pt(ex, ey)], fill=(52, 160, 70, 255), width=sc(17))
    d.ellipse(box(ex - 17, ey - 17, ex + 17, ey + 17), fill=(74, 185, 88, 255))
eye(kx - 27, ky - 58, 18, look=(-7, 2))
eye(kx + 29, ky - 58, 18, look=(-7, 2))
smile(kx + 1, ky - 6, 24)
cheek(kx - 45, ky - 12)
cheek(kx + 47, ky - 12)
d.line([pt(kx - 52, ky + 30), pt(kx - 118, ky - 2)], fill=(200, 92, 20, 255), width=sc(20))
# burnt marshmallow punchline on carrot's stick
stick(kx - 108, ky, 640, 588)
marshmallow(632, 584, 10, burnt=True)

# ---------- CHEESE (bottom left) ----------
hx, hy = 322, 800
d.polygon([pt(hx - 122, hy + 78), pt(hx + 122, hy + 78), pt(hx + 122, hy - 96)],
          fill=(252, 196, 52, 255), outline=(205, 150, 26, 255), width=sc(7))
for (ox, oy, r) in [(-52, 34, 19), (52, 8, 15), (84, 44, 12), (8, 48, 11)]:
    d.ellipse(box(hx + ox - r, hy + oy - r, hx + ox + r, hy + oy + r),
              fill=(232, 168, 36, 255))
eye(hx + 40, hy - 22, 16, look=(6, -3))
eye(hx + 88, hy - 22, 16, look=(6, -3))
mouth_open(hx + 64, hy + 22, 19, 26)         # amazed
cheek(hx + 22, hy + 16, 14)
stick(hx + 96, hy - 44, 414, 700)
marshmallow(422, 694, -32)

# ---------- EGG in sleeping bag (bottom right) ----------
ex, ey = 694, 806
# sleeping bag
d.rounded_rectangle(box(ex - 108, ey - 34, ex + 108, ey + 74), radius=sc(52),
                    fill=(96, 110, 205, 255), outline=(58, 70, 150, 255), width=sc(7))
d.rounded_rectangle(box(ex - 108, ey - 34, ex + 108, ey + 8), radius=sc(20),
                    fill=(130, 144, 232, 255))
for i in range(3):
    yy = ey + 22 + i * 20
    d.line([pt(ex - 92, yy), pt(ex + 92, yy)], fill=(70, 84, 175, 255), width=sc(6))
# egg head poking out, sleepy-happy
d.ellipse(box(ex - 58, ey - 138, ex + 58, ey - 6), fill=(255, 252, 244, 255),
          outline=(215, 200, 175, 255), width=sc(6))
eye(ex - 26, ey - 82, 16, happy=True)
eye(ex + 27, ey - 82, 16, happy=True)
smile(ex + 1, ey - 52, 20)
cheek(ex - 42, ey - 56, 15)
cheek(ex + 44, ey - 56, 15)
# tiny nightcap
d.pieslice(box(ex - 58, ey - 152, ex + 58, ey - 52), start=180, end=360,
           fill=(96, 110, 205, 255))
d.polygon([pt(ex - 30, ey - 140), pt(ex + 6, ey - 148), pt(ex - 74, ey - 196)],
          fill=(96, 110, 205, 255))
d.rounded_rectangle(box(ex - 58, ey - 116, ex + 58, ey - 96), radius=sc(10),
                    fill=(130, 144, 232, 255))
d.ellipse(box(ex - 92, ey - 210, ex - 60, ey - 178), fill=(255, 240, 200, 255))
stick(ex - 92, ey - 30, 610, 700)
marshmallow(602, 694, 32)

# ---------- cold mist at the bottom + vignette ----------
mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
md = ImageDraw.Draw(mist)
for (mx, my, mr) in [(220, 936, 150), (520, 956, 190), (820, 936, 150)]:
    md.ellipse(box(mx - mr, my - 44, mx + mr, my + 44), fill=(190, 220, 250, 60))
mist = mist.filter(ImageFilter.GaussianBlur(sc(26)))
img = Image.alpha_composite(img.convert("RGBA"), mist).convert("RGB")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
