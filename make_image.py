#!/usr/bin/env python3
"""Render entry.png: the inside of a fridge at 3 a.m.

One frame, one joke: the leftovers are holding a secret midnight
meeting around a tiny table on the middle shelf - one of them stands
on a chair presenting a pie chart - while the milk carton stands
guard at the door like a bouncer, and the cake in the corner
pretends it was never touched (a slice is clearly missing).

Drawn at 2x and downscaled for smooth edges. Deterministic: no
randomness, no timestamps, fixed palette.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersample factor
W = H = 1024 * S

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(FONT, int(size * S))


def text(d, x, y, s, size, **kw):
    d.text((x * S, y * S), s, font=font(size), **kw)


def rr(d, box, radius, **kw):
    d.rounded_rectangle([v * S for v in box], radius=radius * S, **kw)


def ell(d, box, **kw):
    d.ellipse([v * S for v in box], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(d, pts, width, **kw):
    d.line([(x * S, y * S) for x, y in pts], width=int(width * S), **kw)


def arc(d, box, start, end, width, **kw):
    d.arc([v * S for v in box], start, end, width=int(width * S), **kw)


def face(d, cx, cy, r, look="happy", flip=False):
    """Simple cartoon face: two eyes + a mouth. r = face radius."""
    s = -1 if flip else 1
    # eyes
    for dx in (-0.38 * r, 0.38 * r):
        ell(d, (cx + dx - 0.16 * r, cy - 0.25 * r, cx + dx + 0.16 * r, cy + 0.07 * r),
            fill=(255, 255, 255))
        ell(d, (cx + dx - 0.08 * r, cy - 0.15 * r, cx + dx + 0.08 * r, cy + 0.01 * r),
            fill=(20, 20, 30))
    if look == "happy":
        arc(d, (cx - 0.42 * r, cy + 0.05 * r, cx + 0.42 * r, cy + 0.75 * r),
            15, 165, 0.09 * r, fill=(20, 20, 30))
    elif look == "nervous":  # wavy little mouth
        pts = []
        for i in range(9):
            t = i / 8
            pts.append((cx - 0.35 * r + 0.7 * r * t,
                        cy + 0.35 * r + (0.08 * r if i % 2 else -0.08 * r)))
        line(d, pts, 0.08 * r, fill=(20, 20, 30), joint="curve")
    elif look == "serious":
        line(d, [(cx - 0.35 * r, cy + 0.42 * r), (cx + 0.35 * r, cy + 0.42 * r)],
             0.09 * r, fill=(20, 20, 30))
    elif look == "asleep":
        for dx in (-0.38 * r, 0.38 * r):
            arc(d, (cx + dx - 0.16 * r, cy - 0.28 * r, cx + dx + 0.16 * r, cy + 0.05 * r),
                200, 340, 0.08 * r, fill=(20, 20, 30))
        # little "z"
        text(d, cx + 0.55 * r, cy - 0.75 * r, "z", 0.45 * r, fill=(180, 200, 230))


def container(d, x, y, w, h, body, lid, look="happy"):
    """A leftover tub with a lid and a face. (x, y) = top-left."""
    rr(d, (x, y + h * 0.12, x + w, y + h), 14, fill=body, outline=(15, 20, 35), width=3)
    rr(d, (x - 4, y, x + w + 4, y + h * 0.26), 10, fill=lid, outline=(15, 20, 35), width=3)
    face(d, x + w / 2, y + h * 0.58, w * 0.34, look)


def draw():
    img = Image.new("RGB", (W, H), (8, 14, 26))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- fridge interior: vertical gradient, cold blue ----
    for yy in range(H):
        t = yy / H
        r = int(10 + 22 * t)
        g = int(20 + 34 * t)
        b = int(38 + 52 * t)
        d.line([(0, yy), (W, yy)], fill=(r, g, b))

    # ---- back wall panels + side walls (darker edges) ----
    d.rectangle([0, 0, 70 * S, H], fill=(6, 11, 22))
    d.rectangle([W - 70 * S, 0, W, H], fill=(6, 11, 22))
    for x in (300, 700):
        d.line([(x * S, 0), (x * S, H)], fill=(30, 48, 74), width=3 * S)

    # ---- cold light from the bulb, top centre ----
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(60):
        a = int(46 * (1 - i / 60))
        rad = (60 + i * 13) * S
        gd.ellipse([512 * S - rad, 92 * S - rad * 0.75, 512 * S + rad, 92 * S + rad * 0.75],
                   fill=(190, 220, 255, a))
    img = Image.alpha_composite(img.convert("RGBA"), glow)
    d = ImageDraw.Draw(img, "RGBA")
    # light cone down to the table
    poly(d, [(448, 100), (576, 100), (720, 640), (304, 640)],
         fill=(190, 220, 255, 16))
    # bulb fixture + bulb
    rr(d, (452, 62, 572, 96), 10, fill=(40, 58, 86), outline=(120, 150, 190), width=3)
    ell(d, (482, 78, 542, 140), fill=(255, 246, 200))
    ell(d, (496, 92, 528, 124), fill=(255, 255, 240))

    # ---- wall clock: 3:00 ----
    ell(d, (108, 96, 212, 200), fill=(235, 240, 248), outline=(15, 20, 35), width=4)
    for ang, ln in ((0, 12), (90, 12), (180, 12), (270, 12)):
        a = math.radians(ang)
        x1 = 160 + math.cos(a) * 40
        y1 = 148 + math.sin(a) * 40
        x2 = 160 + math.cos(a) * (40 + ln)
        y2 = 148 + math.sin(a) * (40 + ln)
        line(d, [(x1, y1), (x2, y2)], 4, fill=(20, 25, 40))
    # hands: 3 o'clock
    line(d, [(160, 148), (160, 116)], 5, fill=(20, 25, 40))   # to 12
    line(d, [(160, 148), (192, 148)], 5, fill=(20, 25, 40))   # to 3
    ell(d, (154, 142, 166, 154), fill=(20, 25, 40))
    text(d, 140, 204, "3 AM", 26, fill=(200, 215, 240))

    # ---- top shelf: sleepy jars ----
    shelf_y = 268
    d.rectangle([70 * S, shelf_y * S, (W - 70 * S), (shelf_y + 14) * S], fill=(52, 70, 102))
    d.rectangle([70 * S, (shelf_y + 14) * S, (W - 70 * S), (shelf_y + 20) * S], fill=(30, 44, 70))
    # jam jar (asleep), pickle jar (asleep), bottle
    rr(d, (300, 178, 380, 268), 16, fill=(150, 60, 70), outline=(15, 20, 35), width=3)
    rr(d, (312, 164, 368, 182), 8, fill=(220, 200, 120), outline=(15, 20, 35), width=3)
    face(d, 340, 222, 30, "asleep")
    rr(d, (640, 168, 730, 268), 16, fill=(90, 140, 70), outline=(15, 20, 35), width=3)
    rr(d, (656, 152, 714, 170), 8, fill=(200, 200, 200), outline=(15, 20, 35), width=3)
    face(d, 685, 218, 32, "asleep")
    # tall bottle leaning, asleep
    poly(d, [(800, 268), (796, 190), (812, 168), (828, 168), (844, 190), (840, 268)],
         fill=(70, 110, 160))
    ell(d, (800, 262, 840, 276), fill=(50, 85, 130))
    face(d, 820, 228, 22, "asleep")

    # ---- middle shelf: the meeting ----
    mid_y = 640
    d.rectangle([70 * S, mid_y * S, (W - 70 * S), (mid_y + 14) * S], fill=(52, 70, 102))
    d.rectangle([70 * S, (mid_y + 14) * S, (W - 70 * S), (mid_y + 20) * S], fill=(30, 44, 70))

    # chart easel (right of table): pie chart, one slice pulled out
    line(d, [(700, 470), (676, 640)], 6, fill=(150, 120, 80))
    line(d, [(780, 470), (804, 640)], 6, fill=(150, 120, 80))
    rr(d, (668, 330, 812, 480), 8, fill=(240, 238, 225), outline=(15, 20, 35), width=4)
    cx, cy, cr = 740, 405, 52
    ell(d, (cx - cr, cy - cr, cx + cr, cy + cr), fill=(230, 90, 90))
    d.pieslice([ (cx - cr) * S, (cy - cr) * S, (cx + cr) * S, (cy + cr) * S],
               0, 120, fill=(90, 180, 90))
    d.pieslice([ (cx - cr) * S, (cy - cr) * S, (cx + cr) * S, (cy + cr) * S],
               120, 240, fill=(240, 200, 60))
    # pulled-out slice (kept inside the board)
    d.pieslice([ (cx - cr + 14) * S, (cy - cr - 10) * S, (cx + cr + 14) * S, (cy + cr - 10) * S],
               240, 360, fill=(90, 140, 230))

    # the presenter: small red tub standing on a chair, pointing at the chart
    # chair
    d.rectangle([600 * S, 560 * S, 612 * S, 640 * S], fill=(150, 120, 80))
    d.rectangle([648 * S, 560 * S, 660 * S, 640 * S], fill=(150, 120, 80))
    d.rectangle([596 * S, 556 * S, 664 * S, 570 * S], fill=(150, 120, 80))
    d.rectangle([596 * S, 470 * S, 608 * S, 560 * S], fill=(150, 120, 80))
    # presenter tub
    container(d, 606, 478, 52, 78, (200, 70, 60), (240, 120, 90), "happy")
    # pointing arm toward the chart
    line(d, [(656, 516), (700, 470)], 7, fill=(200, 70, 60))
    ell(d, (696, 464, 710, 478), fill=(240, 120, 90))

    # seated leftovers around the table (tall, faces above the table edge)
    container(d, 300, 510, 76, 130, (90, 170, 110), (200, 230, 140), "happy")   # green pasta tub
    container(d, 388, 522, 66, 118, (230, 150, 60), (250, 200, 90), "happy")    # orange tub
    container(d, 520, 522, 66, 118, (150, 120, 200), (200, 170, 240), "serious") # purple tub, taking notes

    # round table, drawn in front of the seated tubs
    ell(d, (310, 598, 650, 636), fill=(120, 82, 50), outline=(15, 20, 35), width=4)
    d.rectangle([462 * S, 626 * S, 488 * S, 640 * S], fill=(90, 60, 36))
    # tiny plate + crumbs on the table
    ell(d, (448, 604, 502, 622), fill=(235, 235, 225), outline=(15, 20, 35), width=2)
    for (px, py) in ((520, 608), (540, 612), (420, 610)):
        ell(d, (px, py, px + 7, py + 7), fill=(220, 190, 120))
    # the purple tub's notepad, on the table in front of it
    rr(d, (556, 606, 592, 630), 3, fill=(245, 245, 235), outline=(15, 20, 35), width=2)
    line(d, [(562, 614), (586, 614)], 2, fill=(40, 40, 60))
    line(d, [(562, 622), (586, 622)], 2, fill=(40, 40, 60))

    # ---- milk carton guard at the door (right side, backlit) ----
    # doorway glow behind the carton
    poly(d, [(852, 300), (984, 300), (984, 900), (852, 900)], fill=(200, 225, 255, 40))
    # carton body
    poly(d, [(872, 470), (872, 820), (968, 820), (968, 470)], fill=(245, 247, 250))
    poly(d, [(872, 470), (896, 420), (944, 420), (968, 470)], fill=(225, 230, 238))
    rr(d, (908, 402, 932, 424), 4, fill=(60, 110, 200))
    # label stripe (below the crossed arms), text centred on the carton
    d.rectangle([872 * S, 660 * S, 968 * S, 740 * S], fill=(60, 110, 200))
    _f = font(36)
    _w = d.textlength("MILK", font=_f) / S
    d.text(((920 - _w / 2) * S, 682 * S), "MILK", font=_f, fill=(255, 255, 255))
    # crossed arms (bouncer pose)
    line(d, [(878, 520), (962, 600)], 14, fill=(225, 230, 238))
    line(d, [(962, 520), (878, 600)], 14, fill=(225, 230, 238))
    # sunglasses
    rr(d, (884, 478, 922, 504), 6, fill=(15, 15, 25))
    rr(d, (934, 478, 972, 504), 6, fill=(15, 15, 25))
    line(d, [(922, 490), (934, 490)], 4, fill=(15, 15, 25))
    # stern mouth
    line(d, [(908, 532), (948, 532)], 6, fill=(30, 30, 40))
    # carton outline + feet
    line(d, [(872, 470), (872, 820), (968, 820), (968, 470)], 4, fill=(15, 20, 35))
    ell(d, (878, 812, 912, 830), fill=(20, 25, 35))
    ell(d, (928, 812, 962, 830), fill=(20, 25, 35))

    # ---- bottom shelf: the cake pretending it was never touched ----
    bot_y = 880
    d.rectangle([70 * S, bot_y * S, (W - 70 * S), (bot_y + 14) * S], fill=(52, 70, 102))
    d.rectangle([70 * S, (bot_y + 14) * S, (W - 70 * S), (bot_y + 20) * S], fill=(30, 44, 70))
    # plate
    ell(d, (150, 830, 400, 880), fill=(235, 235, 225), outline=(15, 20, 35), width=3)
    # cake body (round, pink frosting) with a wedge missing
    ell(d, (180, 700, 370, 830), fill=(240, 170, 190), outline=(15, 20, 35), width=4)
    # missing wedge: cut a slice out of the front-right, showing pale sponge
    poly(d, [(282, 768), (352, 736), (358, 812), (300, 826)], fill=(242, 216, 154),
         outline=(180, 150, 90))
    line(d, [(282, 768), (352, 736)], 3, fill=(180, 150, 90))
    line(d, [(282, 768), (300, 826)], 3, fill=(180, 150, 90))
    # frosting drips hanging just below the top edge
    for (dx, dy, w2, h2) in ((200, 714, 20, 24), (240, 712, 18, 30), (304, 712, 18, 24), (338, 716, 16, 28)):
        ell(d, (dx, dy, dx + w2, dy + h2), fill=(250, 210, 225))
    # cherry on top
    ell(d, (258, 668, 292, 700), fill=(200, 30, 50), outline=(15, 20, 35), width=3)
    line(d, [(275, 668), (288, 648)], 4, fill=(60, 140, 70))
    # nervous face on the cake (kept clear of the cut wedge)
    face(d, 248, 762, 38, "nervous")
    # sweat drop
    ell(d, (314, 726, 328, 746), fill=(170, 210, 255))
    poly(d, [(314, 726), (328, 726), (321, 712)], fill=(170, 210, 255))
    # tiny "DO NOT EAT" sign on a stick
    line(d, [(392, 760), (392, 700)], 4, fill=(120, 90, 60))
    rr(d, (398, 664, 502, 720), 6, fill=(250, 245, 220), outline=(15, 20, 35), width=3)
    text(d, 408, 672, "DO NOT", 19, fill=(180, 30, 30))
    text(d, 416, 692, "EAT", 19, fill=(180, 30, 30))

    # egg carton, bottom right (one egg peeking out, awake)
    rr(d, (700, 800, 830, 880), 10, fill=(210, 190, 150), outline=(15, 20, 35), width=3)
    for ex in (716, 752, 788):
        ell(d, (ex, 782, ex + 30, 812), fill=(250, 244, 225), outline=(15, 20, 35), width=2)
    face(d, 767, 792, 12, "happy")

    # ---- vignette: darken corners for the 3 a.m. mood ----
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-W * 0.25, -H * 0.25, W * 1.25, H * 1.25], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180 * S))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    img = Image.composite(img, black, vig.point(lambda p: 255 - int(p * 0.42)))

    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = draw()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print(f"wrote {path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
