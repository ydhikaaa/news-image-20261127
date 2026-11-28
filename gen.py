#!/usr/bin/env python3
"""NI27 entry image generator — 'THE WORLD IN ONE DAY', Friday 27 Nov 2026.

Draws a one-page illustrated news sheet (1024x1024) with PIL only.
All scenes are procedural flat illustrations (no photographs).
Local build tool only; the submitted runner (main.py) is stdlib-only.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 1024
MARGIN = 10
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
NOTO = "/usr/share/fonts/truetype/noto"
SERIF_I = os.path.join(NOTO, "NotoSerif-Italic.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
SANS_I = os.path.join(NOTO, "NotoSans-Italic.ttf")

NAVY = (13, 36, 64)
NAVY2 = (18, 50, 88)
GOLD = (242, 183, 5)
RED = (163, 22, 33)
PAPER = (250, 248, 242)
INK = (24, 28, 34)
GRAY = (88, 94, 102)
TEAL = (168, 216, 210)

REGION_COLORS = {
    "EUROPE": (38, 92, 158),
    "ASIA": (190, 60, 40),
    "NORTH AMERICA": (30, 130, 110),
    "AFRICA": (196, 128, 20),
    "MIDDLE EAST": (120, 70, 160),
    "OCEANIA": (20, 120, 170),
    "SOUTH AMERICA": (70, 140, 60),
    "GLOBAL": (90, 96, 110),
}

STATUS_COLORS = {
    "OFFICIAL": (20, 110, 60),
    "REPORTED": (38, 92, 158),
    "CLAIM": (178, 34, 34),
    "ON RECORD": (120, 70, 160),
}


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def cloud(draw, cx, cy, s, color=(255, 255, 255)):
    draw.ellipse([cx - s, cy - s * 0.32, cx + s, cy + s * 0.32], fill=color)
    draw.ellipse([cx - s * 0.55, cy - s * 0.55, cx + s * 0.25, cy + s * 0.25], fill=color)


def sun(draw, cx, cy, r, color=(255, 205, 60)):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def person(draw, cx, cy, s, color=(40, 44, 60)):
    draw.ellipse([cx - s * 0.32, cy - s, cx + s * 0.32, cy - s * 0.36], fill=color)
    draw.polygon([(cx - s * 0.5, cy + s), (cx + s * 0.5, cy + s),
                  (cx + s * 0.28, cy - s * 0.3), (cx - s * 0.28, cy - s * 0.3)], fill=color)


# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x, y, w, h). Palette: gradient sky + subject.

def scene_base(draw, box, top, bottom):
    vgrad(draw, box, top, bottom)


def sc_parliament(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (170, 205, 235), (225, 238, 248))
    sun(draw, x + w * 0.85, y + h * 0.22, 7)
    cloud(draw, x + w * 0.2, y + h * 0.2, 13)
    bx, bw = x + w * 0.18, w * 0.64
    base = y + h * 0.92
    draw.polygon([(bx + bw / 2, y + h * 0.12), (bx - 4, y + h * 0.34), (bx + bw + 4, y + h * 0.34)], fill=(70, 84, 110))
    draw.rectangle([bx, y + h * 0.34, bx + bw, y + h * 0.4], fill=(96, 110, 134))
    for i in range(5):
        cx = bx + bw * (0.1 + 0.2 * i)
        draw.rectangle([cx - 3, y + h * 0.42, cx + 3, base - 4], fill=(240, 240, 235))
    draw.rectangle([bx - 6, base - 4, bx + bw + 6, base + 2], fill=(70, 84, 110))


def sc_ship(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (150, 195, 230), (205, 232, 245))
    sun(draw, x + w * 0.12, y + h * 0.2, 7)
    sea = y + h * 0.62
    draw.rectangle([x, sea, x + w, y + h], fill=(28, 96, 140))
    for i in range(4):
        wy = sea + 4 + i * (h * 0.09)
        draw.arc([x + 8 + i * 30, wy, x + 40 + i * 30, wy + 7], 0, 180, fill=(170, 215, 235), width=2)
    hx, hy = x + w * 0.16, sea - h * 0.16
    draw.polygon([(hx, hy), (hx + w * 0.62, hy), (hx + w * 0.54, sea + 2), (hx + w * 0.08, sea + 2)], fill=(52, 58, 68))
    cols = [(200, 70, 50), (240, 160, 40), (60, 130, 90), (70, 110, 190)]
    for r in range(2):
        for c in range(4):
            cx = hx + 8 + c * (w * 0.115)
            draw.rectangle([cx, hy - 12 - r * 11, cx + w * 0.105, hy - 2 - r * 11], fill=cols[(r * 4 + c) % 4])
    draw.rectangle([hx + w * 0.52, hy - 30, hx + w * 0.6, hy - 2], fill=(225, 228, 230))


def sc_chart(draw, x, y, w, h, city=False):
    scene_base(draw, (x, y, x + w, y + h), (225, 240, 228), (245, 250, 244))
    if city:
        for i, bh in enumerate([0.34, 0.5, 0.28, 0.58, 0.4, 0.46]):
            bx = x + 6 + i * (w / 6)
            draw.rectangle([bx, y + h - h * bh - 8, bx + w / 6 - 8, y + h - 8], fill=(168, 182, 198))
    draw.line([(x + 8, y + 6), (x + 8, y + h - 8)], fill=(120, 128, 138), width=2)
    draw.line([(x + 8, y + h - 8), (x + w - 6, y + h - 8)], fill=(120, 128, 138), width=2)
    pts = [(x + w * (0.08 + 0.16 * i), y + h * (0.78 - 0.13 * i)) for i in range(6)]
    draw.line(pts, fill=(20, 140, 70), width=3)
    for px, py in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(20, 140, 70))
    ax, ay = pts[-1]
    draw.polygon([(ax, ay - 8), (ax + 11, ay - 1), (ax + 1, ay + 2)], fill=(20, 140, 70))


def sc_cyber(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (36, 48, 74), (58, 74, 106))
    for r in range(2):
        for c in range(3):
            rx = x + 14 + c * (w * 0.24)
            ry = y + 8 + r * (h * 0.42)
            draw.rectangle([rx, ry, rx + w * 0.19, ry + h * 0.34], fill=(24, 32, 48), outline=(110, 200, 160), width=1)
            for d in range(3):
                draw.ellipse([rx + 4, ry + 4 + d * 5, rx + 7, ry + 7 + d * 5], fill=(110, 230, 170))
    lx, ly = x + w * 0.66, y + h * 0.34
    draw.rounded_rectangle([lx, ly + 12, lx + 34, ly + 40], 5, fill=GOLD)
    draw.arc([lx + 5, ly - 4, lx + 29, ly + 22], 180, 360, fill=GOLD, width=4)
    draw.ellipse([lx + 14, ly + 21, lx + 20, ly + 27], fill=NAVY)
    draw.rectangle([lx + 16, ly + 25, lx + 18, ly + 33], fill=NAVY)


def sc_scales(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (238, 230, 210), (248, 244, 230))
    cx = x + w / 2
    draw.rectangle([cx - 3, y + h * 0.16, cx + 3, y + h * 0.82], fill=(120, 92, 40))
    draw.rectangle([cx - w * 0.3, y + h * 0.2, cx + w * 0.3, y + h * 0.24], fill=(120, 92, 40))
    for sgn in (-1, 1):
        px = cx + sgn * w * 0.3
        draw.line([(px, y + h * 0.22), (px - 12, y + h * 0.52)], fill=(120, 92, 40), width=2)
        draw.line([(px, y + h * 0.22), (px + 12, y + h * 0.52)], fill=(120, 92, 40), width=2)
        draw.arc([px - 15, y + h * 0.44, px + 15, y + h * 0.66], 0, 180, fill=(160, 124, 52), width=3)
    draw.rectangle([cx - w * 0.16, y + h * 0.82, cx + w * 0.16, y + h * 0.88], fill=(120, 92, 40))
    draw.ellipse([cx - 5, y + h * 0.08, cx + 5, y + h * 0.08 + 10], fill=(160, 124, 52))


def sc_court_flag(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (175, 208, 235), (228, 240, 248))
    cloud(draw, x + w * 0.78, y + h * 0.18, 12)
    bx, bw = x + w * 0.3, w * 0.6
    base = y + h * 0.92
    draw.rectangle([bx, y + h * 0.3, bx + bw, y + h * 0.38], fill=(105, 116, 136))
    for i in range(4):
        cx = bx + bw * (0.12 + 0.25 * i)
        draw.rectangle([cx - 3, y + h * 0.4, cx + 3, base - 4], fill=(238, 238, 232))
    draw.rectangle([bx - 5, base - 4, bx + bw + 5, base + 2], fill=(105, 116, 136))
    fx = x + w * 0.1
    draw.line([(fx, y + h * 0.14), (fx, base)], fill=(70, 70, 70), width=2)
    draw.rectangle([fx, y + h * 0.14, fx + w * 0.16, y + h * 0.36], fill=(255, 255, 255), outline=(180, 40, 40))
    draw.rectangle([fx, y + h * 0.14, fx + 5, y + h * 0.36], fill=(205, 40, 45))
    draw.rectangle([fx + w * 0.16 - 5, y + h * 0.14, fx + w * 0.16, y + h * 0.36], fill=(205, 40, 45))
    draw.ellipse([fx + w * 0.06, y + h * 0.21, fx + w * 0.1, y + h * 0.29], fill=(205, 40, 45))


def sc_skater(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (196, 224, 244), (232, 244, 252))
    draw.rectangle([x, y + h * 0.68, x + w, y + h], fill=(238, 248, 252))
    draw.line([(x, y + h * 0.68), (x + w, y + h * 0.68)], fill=(170, 200, 220), width=2)
    cx, cy = x + w * 0.5, y + h * 0.4
    person(draw, cx, cy, 15, (30, 60, 130))
    draw.line([(cx, cy + 12), (cx - 16, cy + 26)], fill=(30, 60, 130), width=4)
    draw.line([(cx, cy + 12), (cx + 18, cy + 22)], fill=(30, 60, 130), width=4)
    draw.line([(cx - 16, cy + 28), (cx - 6, cy + 28)], fill=(90, 90, 90), width=2)
    draw.line([(cx + 18, cy + 24), (cx + 28, cy + 24)], fill=(90, 90, 90), width=2)
    draw.line([(cx - 3, cy + 2), (cx - 20, cy - 6)], fill=(30, 60, 130), width=4)
    draw.line([(cx + 3, cy + 2), (cx + 20, cy - 10)], fill=(30, 60, 130), width=4)


def sc_strikes(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (96, 88, 96), (150, 138, 140))
    for i, bh in enumerate([0.4, 0.55, 0.34, 0.48, 0.3]):
        bx = x + 6 + i * (w / 5)
        draw.rectangle([bx, y + h - h * bh - 4, bx + w / 5 - 10, y + h - 4], fill=(52, 50, 58))
    for ex, ey, r in [(0.3, 0.3, 13), (0.62, 0.2, 10), (0.8, 0.38, 8)]:
        cx, cy = x + w * ex, y + h * ey
        for a in range(0, 360, 30):
            dx = math.cos(math.radians(a)) * r
            dy = math.sin(math.radians(a)) * r
            draw.line([(cx, cy), (cx + dx, cy + dy)], fill=(255, 150, 60), width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 205, 80))


def sc_protest(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (215, 226, 238), (238, 243, 248))
    sx, sy = x + w * 0.56, y + h * 0.1
    draw.rectangle([sx, sy, sx + w * 0.36, sy + h * 0.34], fill=(250, 250, 246), outline=(150, 60, 50), width=2)
    draw.line([(sx + 6, sy + 8), (sx + w * 0.3, sy + 8)], fill=(178, 34, 34), width=3)
    draw.line([(sx + 6, sy + 16), (sx + w * 0.24, sy + 16)], fill=(90, 90, 90), width=3)
    draw.line([(sx + 8, sy + h * 0.34), (sx + 4, sy + h * 0.6)], fill=(110, 84, 50), width=3)
    for i in range(5):
        person(draw, x + w * (0.12 + 0.17 * i), y + h * 0.66, 13, (52, 58, 80) if i % 2 else (96, 66, 52))


def sc_vial(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (205, 236, 226), (238, 250, 244))
    vx, vy = x + w * 0.3, y + h * 0.3
    draw.rectangle([vx, vy, vx + 26, vy + h * 0.52], fill=(225, 240, 245), outline=(90, 130, 140), width=2)
    draw.rectangle([vx + 3, vy + h * 0.2, vx + 23, vy + h * 0.52 - 3], fill=(90, 190, 150))
    draw.rectangle([vx + 4, vy - 8, vx + 22, vy], fill=(150, 160, 168))
    draw.line([(x + w * 0.62, y + h * 0.16), (x + w * 0.5, y + h * 0.44)], fill=(120, 128, 136), width=4)
    draw.polygon([(x + w * 0.5, y + h * 0.44), (x + w * 0.46, y + h * 0.52), (x + w * 0.54, y + h * 0.5)], fill=(120, 128, 136))
    draw.rectangle([x + w * 0.6, y + h * 0.1, x + w * 0.78, y + h * 0.2], fill=(200, 210, 218), outline=(120, 128, 136))


def sc_moto(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (240, 224, 196), (250, 242, 226))
    draw.rectangle([x, y + h * 0.84, x + w, y + h], fill=(120, 116, 110))
    for wx in (0.28, 0.74):
        cx, cy = x + w * wx, y + h * 0.72
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=(40, 40, 44), width=4)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(40, 40, 44))
    draw.line([(x + w * 0.28, y + h * 0.72), (x + w * 0.46, y + h * 0.4)], fill=(190, 40, 40), width=5)
    draw.line([(x + w * 0.46, y + h * 0.4), (x + w * 0.74, y + h * 0.72)], fill=(190, 40, 40), width=5)
    draw.line([(x + w * 0.46, y + h * 0.4), (x + w * 0.6, y + h * 0.34)], fill=(60, 60, 64), width=4)
    person(draw, x + w * 0.52, y + h * 0.3, 12, (44, 48, 60))


def sc_ballot(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (226, 232, 240), (244, 246, 250))
    bx, by = x + w * 0.28, y + h * 0.46
    draw.rectangle([bx, by, bx + w * 0.44, by + h * 0.42], fill=(70, 92, 130))
    draw.rectangle([bx + 6, by + 8, bx + w * 0.44 - 6, by + 13], fill=(30, 44, 70))
    px, py = x + w * 0.4, y + h * 0.1
    draw.rectangle([px, py, px + w * 0.2, py + h * 0.36], fill=(255, 255, 252), outline=(140, 146, 156))
    draw.line([(px + 5, py + h * 0.2), (px + 10, py + h * 0.27), (px + w * 0.16, py + h * 0.1)], fill=(20, 140, 70), width=3)


def sc_desert(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (250, 214, 150), (252, 232, 190))
    sun(draw, x + w * 0.8, y + h * 0.24, 10, (255, 170, 40))
    draw.polygon([(x, y + h * 0.66), (x + w * 0.4, y + h * 0.5), (x + w, y + h * 0.7), (x + w, y + h), (x, y + h)], fill=(226, 178, 110))
    draw.polygon([(x, y + h * 0.82), (x + w * 0.55, y + h * 0.68), (x + w, y + h * 0.86), (x + w, y + h), (x, y + h)], fill=(214, 160, 92))
    px = x + w * 0.2
    draw.rectangle([px, y + h * 0.4, px + 4, y + h * 0.66], fill=(110, 80, 40))
    for a in (-40, -15, 15, 40):
        ex = px + 2 + math.sin(math.radians(a)) * 16
        ey = y + h * 0.4 - math.cos(math.radians(a)) * 10
        draw.line([(px + 2, y + h * 0.42), (ex, ey)], fill=(60, 130, 60), width=3)


def sc_flood(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (186, 205, 200), (226, 236, 226))
    draw.polygon([(x, y + h * 0.55), (x + w * 0.45, y + h * 0.16), (x + w, y + h * 0.5), (x + w, y + h * 0.62), (x, y + h * 0.68)], fill=(96, 128, 84))
    draw.polygon([(x + w * 0.34, y + h * 0.3), (x + w * 0.45, y + h * 0.16), (x + w * 0.56, y + h * 0.3)], fill=(240, 244, 246))
    wy = y + h * 0.6
    draw.rectangle([x, wy, x + w, y + h], fill=(52, 110, 150))
    for r in range(3):
        for i in range(5):
            ax = x + 6 + i * (w / 5) + (r % 2) * 10
            draw.arc([ax, wy + 4 + r * 9, ax + 26, wy + 12 + r * 9], 0, 180, fill=(180, 220, 240), width=2)
    hx, hy = x + w * 0.62, y + h * 0.44
    draw.rectangle([hx, hy, hx + 26, hy + 16], fill=(238, 232, 220))
    draw.polygon([(hx - 3, hy), (hx + 13, hy - 9), (hx + 29, hy)], fill=(170, 60, 40))


def sc_trench(draw, x, y, w, h):
    scene_base(draw, (x, y, x + w, y + h), (70, 150, 200), (8, 40, 92))
    for i in range(4):
        wy = y + 3 + i * 4
        draw.arc([x + 6 + i * 22, wy, x + 34 + i * 22, wy + 6], 0, 180, fill=(220, 242, 250), width=2)
    for lx in (0.3, 0.55, 0.78):
        draw.polygon([(x + w * lx, y + 10), (x + w * lx - 7, y + h), (x + w * lx + 9, y + h)], fill=(120, 190, 230))
    for fx, fy, fs in [(0.24, 0.62, 7), (0.66, 0.78, 9), (0.44, 0.86, 6)]:
        cx, cy = x + w * fx, y + h * fy
        draw.ellipse([cx - fs, cy - fs * 0.5, cx + fs, cy + fs * 0.5], fill=(240, 150, 70))
        draw.polygon([(cx + fs, cy), (cx + fs + 6, cy - 4), (cx + fs + 6, cy + 4)], fill=(240, 150, 70))


SCENES = [sc_parliament, sc_ship, sc_chart, lambda d, x, y, w, h: sc_chart(d, x, y, w, h, city=True),
          sc_cyber, sc_scales, sc_court_flag, sc_skater, sc_strikes, sc_protest, sc_vial,
          sc_moto, sc_ballot, sc_desert, sc_flood, sc_trench]


# ---------------------------------------------------------------- data
# (location, region, headline, summary, source, status, badge)
STORIES = [
    ("WELLINGTON, NEW ZEALAND", "OCEANIA", "NZ final count: coalition holds 65 of 130 seats",
     "Final count leaves the coalition one short of the 66 needed; the Opportunity Party becomes kingmaker.",
     "Reuters / AP", "OFFICIAL", "65/130"),
    ("GULF OF OMAN", "MIDDLE EAST", "US disables the Pacific Archer blockade runner",
     "CENTCOM said Friday the ship was disabled; 158 vessels diverted and 6 disabled in the operation.",
     "Reuters / AP", "OFFICIAL", "6 SHIPS"),
    ("SEOUL / SHANGHAI", "ASIA", "Asian stocks surge: Kospi +4.34%, CSI 300 +4.15%",
     "Kospi closed at 4,915.68 and the Nikkei added 2.11% as chip shares led a broad regional rally.",
     "Reuters", "REPORTED", "+4.34%"),
    ("NEW YORK", "NORTH AMERICA", "Wall Street: S&P 500 jumps 1.60% to 7,297.49",
     "The index logged its best week in more than a year as buyers returned after the holiday break.",
     "Reuters / AP", "REPORTED", "+1.60%"),
    ("LONDON", "EUROPE", "UK DWP takes benefit and pension services offline",
     "The department called it a cyber incident and a precaution, with no evidence of data loss so far.",
     "Computer Weekly", "OFFICIAL", "OFFLINE"),
    ("MOMBASA, KENYA", "AFRICA", "Cult leader Mackenzie guilty over 123 deaths",
     "A court convicted the Kenyan preacher of manslaughter after 123 followers died in the Shakahola case.",
     "AP", "REPORTED", "123"),
    ("OTTAWA", "NORTH AMERICA", "Top court upholds Quebec's Bill 21 secularism law",
     "Canada's Supreme Court upheld the law barring some public servants from wearing religious symbols.",
     "BBC / DW", "REPORTED", "UPHELD"),
    ("TOKYO", "ASIA", "Malinin breaks short-program world record: 114.81",
     "The US skater set a new world best at the NHK Trophy, extending his unbeaten run this season.",
     "Reuters / AP", "REPORTED", "114.81"),
    ("GAZA", "MIDDLE EAST", "Israeli strikes kill at least four in Gaza",
     "Hamas claimed its leader Hayya survived; the toll and the claim are one side's account, labelled as such.",
     "Al Jazeera", "CLAIM", "4 KILLED"),
    ("MEXICO CITY", "SOUTH AMERICA", "Mexico files complaint over US DEA tip line",
     "Mexico protested a DEA tip line operating in the country, calling it a breach of sovereignty.",
     "AP", "REPORTED", "COMPLAINT"),
    ("KAMPALA, UGANDA", "AFRICA", "Uganda starts first mRNA Ebola trial in Africa",
     "224 volunteers joined the first African trial of an mRNA vaccine candidate against Ebola.",
     "Reuters", "REPORTED", "224"),
    ("VALENCIA, SPAIN", "EUROPE", "Marc Marquez says he will retire after 2026",
     "The eight-time world champion told reporters in Valencia that 2026 will be his final MotoGP season.",
     "MotoGP.com / Autosport", "ON RECORD", "8 TITLES"),
    ("BELGRADE, SERBIA", "EUROPE", "Student List names Saicic its presidential candidate",
     "Serbia's Student List formally presented Radomir Saicic as its candidate on Friday.",
     "Balkan Insight / EPA", "REPORTED", "CANDIDATE"),
    ("DARFUR, SUDAN", "AFRICA", "RSF attacks kill at least 14, rights groups say",
     "Rights groups reported Friday that RSF attacks hit East Darfur and West Kordofan areas.",
     "AnewZ", "CLAIM", "14+"),
    ("BOGOR, INDONESIA", "ASIA", "Bogor mine flood: 13 bodies identified, 13 missing",
     "Floods hit the illegal Pongkor gold mine; 13 bodies were handed to families Friday, search continues.",
     "AP / CNN Indonesia", "REPORTED", "13 + 13"),
    ("MARIANA TRENCH", "GLOBAL", "Deepest explosive eruption evidence found",
     "A Reuters wire dated Friday reported evidence of the deepest explosive volcanic eruption on record.",
     "Reuters", "REPORTED", "6,500 M"),
]

ALSO = [
    "17 Germany: Bundestag passes EUR 556bn budget, 317-260",
    "18 Norse Atlantic files for bankruptcy (Reuters)",
    "19 Zelenskyy to BBC: offers Black Sea ceasefire",
    "20 US Thanksgiving storm: 800k+ homes lose power",
    "21 US storm: around 400 flights cancelled",
    "22 Spain heads into snap election night (BBC)",
    "23 DR Congo Ebola: 12,000 cases, 5,900 deaths",
    "24 UN flags 16 hunger hotspots (FAO / WFP)",
    "25 Mecca pact states condemn Houthi attacks",
    "26 Ukraine energy sites hit; power exports halted",
    "27 Eisenkot: Likud delaying coalition talks",
    "28 ECB's Hernandez de Cos speaks (CNBC)",
    "29 Brazil names Trabuco finance minister; real +4%",
    "30 Brazil: Alckmin becomes security minister",
    "31 India cabinet clears delimitation bill (PTI)",
    "32 India-US close to a trade deal (IANS)",
    "33 Sensex falls 989 points on weak cues",
    "34 India: Tunnel-14 breakthrough, 6.59 km (IANS)",
    "35 Rohit Sharma back as Mumbai Indians captain",
    "36 India women beat Malaysia 6-2, reach ACT final",
    "37 Australia passes 20% gas reservation scheme",
    "38 UK-Australia online-safety partnership agreed",
    "39 North Melbourne completes AFLW three-peat",
    "40 ICC: Duterte hearing opens Monday (reported Fri)",
    "41 Black Friday shopping begins across the US",
    "42 Srinagar coldest night of season: -2C (IANS)",
    "43 Swiggy Instamart cuts about 340 jobs (IANS)",
    "44 Karachi building collapse: toll rises to 6 (IANS)",
]

NUMBERS = [
    ("65/130", "seats held by NZ's coalition - one short of 66"),
    ("+4.34%", "Kospi close, leading Asia's stock surge"),
    ("114.81", "Malinin's short-program world record"),
    ("224", "volunteers in Uganda's mRNA Ebola trial"),
    ("800,000", "US homes without power in the storm"),
    ("EUR 556bn", "German 2027 budget passed 317-260"),
]

CHIPS = [("EUROPE", 12), ("ASIA", 10), ("NORTH AMERICA", 6), ("AFRICA", 5),
         ("MIDDLE EAST", 4), ("OCEANIA", 3), ("SOUTH AMERICA", 2), ("GLOBAL", 2)]

# map pins: (story number, lon, lat)
PINS = [(1, 174, -42), (2, 58, 24), (3, 121, 33), (4, -74, 41), (5, 0, 51),
        (6, 39, -4), (7, -75, 45), (8, 139, 36), (9, 34, 31), (10, -99, 19),
        (11, 32, 0), (12, 0, 39), (13, 20, 45), (14, 24, 13), (15, 106, -6),
        (16, 142, 11)]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80), (-85, 70), (-80, 73),
     (-75, 62), (-80, 58), (-76, 45), (-70, 42), (-74, 38), (-80, 32), (-81, 26),
     (-90, 21), (-97, 16), (-105, 20), (-110, 24), (-114, 29), (-122, 37),
     (-124, 46), (-132, 55), (-152, 60), (-165, 60)],
    [(-78, 7), (-72, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-39, -13), (-40, -20), (-48, -26), (-56, -33), (-62, -39), (-65, -45),
     (-67, -52), (-71, -54), (-74, -50), (-73, -44), (-73, -37), (-70, -30),
     (-70, -20), (-75, -15), (-79, -8), (-80, -4), (-77, 3)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53), (8, 55),
     (8, 57), (12, 56), (18, 56), (21, 60), (25, 60), (30, 62), (30, 70), (45, 68),
     (60, 69), (70, 72), (90, 75), (110, 74), (130, 72), (150, 70), (170, 66),
     (178, 65), (170, 60), (158, 52), (142, 50), (140, 40), (135, 35), (129, 33),
     (122, 31), (120, 25), (108, 20), (106, 9), (103, 5), (100, 8), (98, 14),
     (92, 16), (89, 22), (86, 20), (80, 15), (77, 8), (73, 16), (66, 25),
     (57, 26), (52, 28), (50, 29), (48, 30), (50, 24), (55, 24), (58, 22),
     (55, 17), (52, 15), (44, 12), (43, 12), (40, 15), (38, 20), (35, 28),
     (34, 31), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38),
     (12, 42), (10, 44), (3, 43)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31),
     (35, 28), (38, 22), (40, 15), (43, 12), (48, 11), (51, 11), (44, 11),
     (41, 2), (40, -5), (39, -12), (37, -18), (35, -24), (32, -28), (26, -33),
     (20, -35), (18, -33), (15, -27), (13, -18), (12, -10), (9, -2), (9, 4),
     (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15), (-16, 20),
     (-13, 28), (-10, 31)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -30),
     (153, -26), (151, -24), (146, -19), (145, -15), (142, -11), (142, -14),
     (140, -18), (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
     (122, -17), (118, -20)],
    [(167, -45), (172, -41), (174, -39), (176, -38), (174, -41), (169, -46),
     (167, -45)],
    [(95, 5), (100, 6), (103, 10), (105, 16), (107, 20), (110, 21), (108, 15),
     (106, 9), (103, 5), (100, 2), (98, 8), (95, 5)],
    [(129, 32), (130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (141, 44),
     (140, 40), (139, 37), (135, 34), (131, 33)],
]


def lonlat(lon, lat, box):
    x0, y0, x1, y1 = box
    return (x0 + (lon + 180) / 360.0 * (x1 - x0), y0 + (90 - lat) / 180.0 * (y1 - y0))


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 30], fill=NAVY)
    d.text((12, 7), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=(255, 255, 255))
    right = "44 STORIES \u00b7 8 REGIONS \u00b7 EVERY ONE FROM THIS ONE DAY"
    rf = font(SANS_B, 11)
    d.text((W - 12 - d.textlength(right, font=rf), 9), right, font=rf, fill=GOLD)

    # date headline
    d.text((W / 2, 36), "FRIDAY 27 NOVEMBER 2026", font=font(SERIF_B, 45),
           fill=NAVY, anchor="ma")
    d.rectangle([12, 88, W - 12, 90], fill=GOLD)

    # sub-headline
    sub = ("NZ coalition one seat short \u00b7 US disables Gulf blockade runner \u00b7 "
           "Asia stocks surge \u00b7 Kenya cult leader guilty")
    sf = font(SERIF_I, 14)
    d.text((W / 2, 95), sub, font=sf, fill=RED, anchor="ma")

    # region chips
    cx = MARGIN
    cf = font(SANS_B, 10)
    for name, count in CHIPS:
        label = "%s %d" % (name, count)
        tw = d.textlength(label, font=cf)
        d.rounded_rectangle([cx, 116, cx + tw + 14, 134], 5, fill=REGION_COLORS[name])
        d.text((cx + 7, 120), label, font=cf, fill=(255, 255, 255))
        cx += tw + 20

    # timeline strip
    d.rectangle([MARGIN, 140, W - MARGIN, 160], fill=(238, 241, 244))
    d.text((MARGIN + 6, 145), "WIRE TIMES (UTC)", font=font(SANS_B, 9), fill=NAVY)
    tl = ("00:40 Wellington count final \u00b7 03:15 CENTCOM statement \u00b7 07:30 Asia close \u00b7 "
          "09:05 London DWP alert \u00b7 13:20 Mombasa verdict \u00b7 16:45 Ottawa ruling \u00b7 21:30 Wall St close")
    d.text((MARGIN + 108, 145), tl, font=font(SANS, 9), fill=INK)

    # story panels: 4 x 4
    grid_top, row_h, gap = 166, 137, 5
    col_w = (W - 2 * MARGIN - 3 * gap) // 4
    head_f, sum_f, src_f = font(SERIF_B, 10), font(SANS, 8), font(SANS_I, 7)
    bar_f = font(SANS_B, 8)
    for i, (loc, region, head, summ, src, status, badge) in enumerate(STORIES):
        r, c = divmod(i, 4)
        px = MARGIN + c * (col_w + gap)
        py = grid_top + r * (row_h + gap)
        d.rectangle([px, py, px + col_w, py + row_h], fill=(255, 255, 255), outline=(196, 200, 206))
        d.rectangle([px, py, px + col_w, py + 15], fill=REGION_COLORS[region])
        d.text((px + 5, py + 3), "%d \u00b7 %s" % (i + 1, loc), font=bar_f, fill=(255, 255, 255))
        sc_col = STATUS_COLORS[status]
        stw = d.textlength(status, font=bar_f)
        d.rounded_rectangle([px + col_w - stw - 11, py + 2, px + col_w - 3, py + 13], 3, fill=sc_col)
        d.text((px + col_w - stw - 7, py + 3), status, font=bar_f, fill=(255, 255, 255))
        # scene
        sx, sy, sw, sh = px + 2, py + 17, col_w - 4, 52
        SCENES[i](d, sx, sy, sw, sh)
        # badge
        bf = font(SANS_B, 11)
        bw_ = d.textlength(badge, font=bf)
        d.rounded_rectangle([px + col_w - bw_ - 16, sy + sh - 19, px + col_w - 5, sy + sh - 3], 4, fill=GOLD)
        d.text((px + col_w - bw_ - 10, sy + sh - 17), badge, font=bf, fill=NAVY)
        # headline / summary / source
        ty = sy + sh + 4
        for ln in wrap(d, head, head_f, col_w - 10)[:2]:
            d.text((px + 5, ty), ln, font=head_f, fill=INK)
            ty += 12
        ty += 1
        for ln in wrap(d, summ, sum_f, col_w - 10)[:2]:
            d.text((px + 5, ty), ln, font=sum_f, fill=(52, 58, 66))
            ty += 10
        d.text((px + 5, py + row_h - 11), src, font=src_f, fill=GRAY)

    band_y = grid_top + 4 * row_h + 3 * gap + 6  # 735
    # numbers panel
    nw = 540
    d.rectangle([MARGIN, band_y, MARGIN + nw, band_y + 124], fill=NAVY)
    d.text((MARGIN + 10, band_y + 7), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=GOLD)
    num_f, lab_f = font(SERIF_B, 19), font(SANS, 8)
    for k, (num, lab) in enumerate(NUMBERS):
        r, c = divmod(k, 3)
        nx = MARGIN + 12 + c * (nw // 3)
        ny = band_y + 30 + r * 48
        d.text((nx, ny), num, font=num_f, fill=(255, 255, 255))
        for j, ln in enumerate(wrap(d, lab, lab_f, nw // 3 - 14)[:2]):
            d.text((nx, ny + 25 + j * 9), ln, font=lab_f, fill=(196, 210, 228))

    # world map
    mx0, my0, mx1, my1 = MARGIN + nw + 14, band_y, W - MARGIN, band_y + 124
    d.rectangle([mx0, my0, mx1, my1], fill=(188, 224, 220))
    land = (122, 168, 116)
    for poly in CONTINENTS:
        pts = [lonlat(lon, lat, (mx0, my0 + 14, mx1, my1)) for lon, lat in poly]
        d.polygon(pts, fill=land)
    d.rectangle([mx0, my0, mx1, my0 + 14], fill=NAVY2)
    d.text((mx0 + 6, my0 + 3), "WHERE IT HAPPENED", font=font(SANS_B, 9), fill=(255, 255, 255))
    pin_f = font(SANS_B, 8)
    for num, lon, lat in PINS:
        px_, py_ = lonlat(lon, lat, (mx0, my0 + 14, mx1, my1))
        d.ellipse([px_ - 6, py_ - 6, px_ + 6, py_ + 6], fill=RED, outline=(255, 255, 255))
        t = str(num)
        d.text((px_ - d.textlength(t, font=pin_f) / 2, py_ - 4), t, font=pin_f, fill=(255, 255, 255))

    # ALSO list
    ay = band_y + 132
    d.rectangle([MARGIN, ay, W - MARGIN, ay + 15], fill=NAVY2)
    d.text((MARGIN + 6, ay + 3), "ALSO ON FRIDAY 27 NOVEMBER", font=font(SANS_B, 10), fill=(255, 255, 255))
    also_f = font(SANS, 8)
    colw = (W - 2 * MARGIN) // 4
    for k, item in enumerate(ALSO):
        r, c = divmod(k, 7)
        d.text((MARGIN + 4 + r * colw, ay + 20 + c * 11), item, font=also_f, fill=INK)

    # footer: date check + legend
    fy = ay + 104
    d.rectangle([MARGIN, fy, 700, H - MARGIN], outline=RED, width=1)
    dc_f = font(SANS, 8)
    dc = ("DATE CHECK - Every story above happened or was first reported on Friday 27 Nov 2026 (UTC). "
          "LEFT OUT, NOT ON THIS PAGE: Kuwait drone strike (Thu 26 Nov) \u00b7 Ibiza tanker capsize (Thu 26 Nov) \u00b7 "
          "Guinea-Bissau vote delay (Thu 26 Nov) \u00b7 EU budget summit (Thu 26 Nov) \u00b7 Cairo tanker fire (Wed 25 Nov).")
    ty = fy + 4
    for ln in wrap(d, dc, dc_f, 700 - MARGIN - 10)[:5]:
        d.text((MARGIN + 5, ty), ln, font=dc_f, fill=(120, 26, 32))
        ty += 10
    lg = ("HOW SURE - OFFICIAL: the authority's own words \u00b7 REPORTED: wires and officials carried it \u00b7 "
          "CLAIM: one side's account \u00b7 ON RECORD: said publicly. "
          "All scenes are drawn illustrations, not photographs.")
    ty = fy + 4
    for ln in wrap(d, lg, dc_f, W - 712 - 6)[:5]:
        d.text((712, ty), ln, font=dc_f, fill=GRAY)
        ty += 10

    # subtle grain for print texture / richer file
    noise = Image.effect_noise((W, H), 20).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.028)
    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
