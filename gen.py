#!/usr/bin/env python3
"""NI27 entry image generator, round 3 — 'THE WORLD IN ONE DAY', Fri 27 Nov 2026.

One-page illustrated news sheet (1024x1024), PIL only. Round 3 keeps the
winners' geometry (13 pictured: 3 large + 2 rows of 5) and the round-2
content set, and rebuilds the panels the way the live top 3 present them:
no header bar, taller full-bleed saturated scenes with a bold banner strip
inside each scene, the number badge overlapping the scene corner, kicker +
status chip under the scene, bigger type throughout, a status letter on
every ALSO item, six DAY IN NUMBERS stats, and the field count computed
from the story data itself. Local build tool only; the submitted runner
(main.py) is stdlib-only.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 10
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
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

REGION_COLORS = {
    "EUROPE": (38, 92, 158),
    "S. ASIA": (196, 90, 30),
    "N. AMERICA": (30, 130, 110),
    "MID EAST": (120, 70, 160),
    "AFRICA": (196, 128, 20),
    "OCEANIA": (20, 120, 170),
    "LATAM": (70, 140, 60),
    "E. EUROPE": (110, 60, 130),
    "E. ASIA": (190, 60, 40),
    "SE ASIA": (16, 150, 130),
    "WORLD": (90, 96, 110),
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


def starburst(draw, cx, cy, r, color=(255, 150, 60)):
    for a in range(0, 360, 30):
        dx = math.cos(math.radians(a)) * r
        dy = math.sin(math.radians(a)) * r
        draw.line([(cx, cy), (cx + dx, cy + dy)], fill=color, width=2)
    draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 205, 80))


# ---------------------------------------------------------------- scenes
# Each scene draws inside box (x, y, w, h) and must fill it edge to edge.

def sc_ship(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (146, 192, 228), (208, 233, 246))
    sun(draw, x + w * 0.1, y + h * 0.18, max(4, h // 11))
    # jet silhouette with contrail
    jx, jy = x + w * 0.74, y + h * 0.16
    draw.line([(x + w * 0.3, jy + h * 0.1), (jx - 6, jy + 2)], fill=(255, 255, 255), width=2)
    draw.polygon([(jx, jy), (jx + w * 0.13, jy + h * 0.05), (jx + w * 0.03, jy + h * 0.09),
                  (jx - w * 0.02, jy + h * 0.05)], fill=(52, 62, 78))
    draw.polygon([(jx + w * 0.015, jy - h * 0.07), (jx + w * 0.05, jy + h * 0.02),
                  (jx - w * 0.01, jy + h * 0.02)], fill=(52, 62, 78))
    sea = y + h * 0.6
    draw.rectangle([x, sea, x + w, y + h], fill=(27, 94, 138))
    for i in range(5):
        wy = sea + 3 + i * (h * 0.085)
        draw.arc([x + 6 + (i % 3) * 26, wy, x + 34 + (i % 3) * 26, wy + 6], 0, 180,
                 fill=(170, 215, 235), width=2)
    # distant second vessel on the horizon
    draw.polygon([(x + w * 0.52, sea - 3), (x + w * 0.66, sea - 3), (x + w * 0.63, sea + 1),
                  (x + w * 0.55, sea + 1)], fill=(70, 84, 102))
    draw.rectangle([x + w * 0.57, sea - 8, x + w * 0.62, sea - 3], fill=(90, 102, 120))
    hx, hy = x + w * 0.1, sea - h * 0.14
    hw = w * 0.72
    cols = [(200, 70, 50), (240, 160, 40), (60, 130, 90), (70, 110, 190), (150, 80, 160)]
    for r in range(2):
        for c in range(5):
            cx = hx + 6 + c * (hw * 0.115)
            draw.rectangle([cx, hy - 11 - r * 10, cx + hw * 0.105, hy - 2 - r * 10],
                           fill=cols[(r * 5 + c) % 5])
    draw.rectangle([hx + hw * 0.66, hy - 30, hx + hw * 0.76, hy - 2], fill=(228, 230, 232))
    draw.rectangle([hx + hw * 0.68, hy - 26, hx + hw * 0.74, hy - 20], fill=(90, 120, 150))
    draw.polygon([(hx, hy), (hx + hw, hy), (hx + hw * 0.9, sea + 2), (hx + hw * 0.08, sea + 2)],
                 fill=(48, 54, 64))
    if w > 200:
        tf = font(SANS_B, 8)
        draw.text((hx + hw * 0.3, hy + 3), "PACIFIC ARCHER", font=tf, fill=(235, 238, 240))


def sc_candles(draw, x, y, w, h):
    # deep-navy trading screen: glowing candles over a dark skyline
    vgrad(draw, (x, y, x + w, y + h), (10, 26, 52), (16, 44, 78))
    for i, bh in enumerate([0.3, 0.46, 0.26, 0.54, 0.38, 0.44, 0.3, 0.5]):
        bx = x + 4 + i * (w / 8)
        draw.rectangle([bx, y + h - h * bh - 4, bx + w / 8 - 7, y + h - 4], fill=(24, 52, 88))
        for r in range(3):
            for c in range(2):
                if (i + r + c) % 3:
                    draw.rectangle([bx + 3 + c * 5, y + h - h * bh + 2 + r * 6,
                                    bx + 5 + c * 5, y + h - h * bh + 4 + r * 6],
                                   fill=(250, 205, 90))
    for gy in (0.3, 0.55, 0.8):
        draw.line([(x + 4, y + h * gy), (x + w - 4, y + h * gy)], fill=(38, 74, 116), width=1)
    base = y + h - 6
    n = 7
    for i in range(n):
        cx = x + w * (0.13 + 0.115 * i)
        top = y + h * (0.6 - 0.07 * i)
        bot = top + h * 0.19
        cw = max(5, w * 0.05)
        draw.line([(cx, top - 4), (cx, bot + 4)], fill=(52, 230, 130), width=2)
        draw.rectangle([cx - cw / 2, top, cx + cw / 2, bot], fill=(34, 197, 94))
    pts = [(x + w * (0.13 + 0.115 * i), y + h * (0.55 - 0.07 * i)) for i in range(n)]
    draw.line(pts, fill=(250, 205, 90), width=2)
    ax, ay = x + w * 0.87, y + h * 0.08
    draw.polygon([(ax, ay), (ax + 14, ay + 6), (ax + 2, ay + 9)], fill=(250, 205, 90))


def sc_hemicycle(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (206, 220, 238), (240, 244, 249))
    draw.rectangle([x, y + h * 0.8, x + w, y + h], fill=(172, 150, 118))
    cx, base = x + w / 2, y + h * 0.94
    blues = [(30, 76, 138), (52, 108, 178), (94, 150, 208)]
    others = [(188, 58, 48), (232, 148, 52), (138, 143, 150), (96, 160, 90)]
    idx = 0
    rows = 6
    unit = min(w, h * 1.95)  # keep the outermost arc inside the scene box
    for r in range(rows):
        rad = unit * (0.13 + 0.062 * r)
        cnt = 13 + r * 4
        for i in range(cnt):
            a = math.pi * (i / (cnt - 1))
            px = cx - math.cos(a) * rad
            py = base - math.sin(a) * rad * 0.92
            col = blues[(idx // 22) % 3] if idx < 65 else others[(idx - 65) % 4]
            dr = max(2.2, w * 0.011)
            draw.ellipse([px - dr, py - dr, px + dr, py + dr], fill=col)
            idx += 1
    draw.rectangle([cx - w * 0.09, base - 2, cx + w * 0.09, base + 2], fill=(70, 84, 110))


def sc_cyber(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (34, 46, 72), (56, 72, 104))
    wx, wy, ww, wh = x + w * 0.07, y + h * 0.12, w * 0.52, h * 0.72
    draw.rounded_rectangle([wx, wy, wx + ww, wy + wh], 4, fill=(238, 242, 246))
    draw.rectangle([wx, wy, wx + ww, wy + wh * 0.24], fill=(196, 204, 214))
    for i in range(3):
        draw.ellipse([wx + 4 + i * 9, wy + 3, wx + 10 + i * 9, wy + 9],
                     fill=(200, 90, 80) if i == 0 else (150, 158, 168))
    draw.rectangle([wx + 6, wy + wh * 0.36, wx + ww - 6, wy + wh * 0.5], fill=(214, 220, 228))
    draw.rectangle([wx + 6, wy + wh * 0.58, wx + ww - 20, wy + wh * 0.7], fill=(214, 220, 228))
    cx, cy = wx + ww * 0.5, wy + wh * 0.62
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=RED, width=3)
    draw.line([(cx - 8, cy + 8), (cx + 8, cy - 8)], fill=RED, width=3)
    lx, ly = x + w * 0.66, y + h * 0.26
    draw.arc([lx + 5, ly - 6, lx + 29, ly + 20], 180, 360, fill=GOLD, width=4)
    draw.rounded_rectangle([lx, ly + 10, lx + 34, ly + 38], 5, fill=GOLD)
    draw.ellipse([lx + 14, ly + 19, lx + 20, ly + 25], fill=NAVY)
    draw.rectangle([lx + 16, ly + 23, lx + 18, ly + 31], fill=NAVY)
    # server rack with blinking rows, right edge
    rx, ry, rw, rh = x + w * 0.86, y + h * 0.14, w * 0.1, h * 0.68
    draw.rectangle([rx, ry, rx + rw, ry + rh], fill=(22, 32, 52), outline=(90, 110, 140))
    for i in range(5):
        draw.rectangle([rx + 3, ry + 4 + i * (rh / 5), rx + rw - 3, ry + rh / 5 - 2 + i * (rh / 5)],
                       fill=(36, 54, 84))
        draw.ellipse([rx + rw - 8, ry + 7 + i * (rh / 5), rx + rw - 5, ry + 10 + i * (rh / 5)],
                     fill=(240, 90, 70) if i % 2 else (90, 220, 130))
    # warning triangle as an alert badge on the browser window's corner
    tx, ty = wx + ww - 2, wy + 4
    draw.polygon([(tx, ty - 8), (tx + 8, ty + 6), (tx - 8, ty + 6)], fill=(245, 180, 40),
                 outline=(20, 24, 34))
    draw.text((tx - 1.5, ty - 4), "!", font=font(SANS_B, 9), fill=(20, 24, 34))


def sc_scales(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (214, 200, 172), (240, 232, 214))
    # courthouse silhouette behind the scales
    draw.polygon([(x + w * 0.3, y + h * 0.06), (x + w * 0.7, y + h * 0.06),
                  (x + w * 0.76, y + h * 0.16), (x + w * 0.24, y + h * 0.16)],
                 fill=(168, 156, 138))
    for i in range(4):
        cx = x + w * (0.34 + 0.11 * i)
        draw.rectangle([cx - 2, y + h * 0.18, cx + 2, y + h * 0.3], fill=(178, 166, 148))
    bx, bw = x + w * 0.08, w * 0.84
    base = y + h * 0.96
    draw.polygon([(bx + bw / 2, y + h * 0.04), (bx, y + h * 0.2), (bx + bw, y + h * 0.2)],
                 fill=(104, 112, 128))
    for i in range(5):
        cx = bx + bw * (0.08 + 0.21 * i)
        draw.rectangle([cx - 2, y + h * 0.22, cx + 2, base - 6], fill=(226, 224, 216))
    draw.rectangle([bx - 3, base - 6, bx + bw + 3, base], fill=(104, 112, 128))
    cx = x + w / 2
    draw.rectangle([cx - 2, y + h * 0.3, cx + 2, y + h * 0.8], fill=(118, 90, 38))
    draw.rectangle([cx - w * 0.2, y + h * 0.34, cx + w * 0.2, y + h * 0.38], fill=(118, 90, 38))
    for sgn in (-1, 1):
        px = cx + sgn * w * 0.2
        draw.line([(px, y + h * 0.36), (px - 9, y + h * 0.62)], fill=(118, 90, 38), width=2)
        draw.line([(px, y + h * 0.36), (px + 9, y + h * 0.62)], fill=(118, 90, 38), width=2)
        draw.arc([px - 12, y + h * 0.54, px + 12, y + h * 0.76], 0, 180, fill=(158, 122, 50), width=3)
    draw.rectangle([cx - w * 0.1, y + h * 0.8, cx + w * 0.1, y + h * 0.85], fill=(118, 90, 38))


def sc_bill21(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (172, 206, 234), (228, 240, 248))
    cloud(draw, x + w * 0.8, y + h * 0.16, 11)
    bx, bw = x + w * 0.3, w * 0.64
    base = y + h * 0.94
    draw.polygon([(bx + bw / 2, y + h * 0.1), (bx - 3, y + h * 0.3), (bx + bw + 3, y + h * 0.3)],
                 fill=(96, 108, 130))
    draw.rectangle([bx, y + h * 0.3, bx + bw, y + h * 0.37], fill=(110, 122, 142))
    for i in range(4):
        cx = bx + bw * (0.13 + 0.25 * i)
        draw.rectangle([cx - 3, y + h * 0.39, cx + 3, base - 4], fill=(240, 240, 234))
    draw.rectangle([bx - 5, base - 4, bx + bw + 5, base + 2], fill=(96, 108, 130))
    fx = x + w * 0.09
    draw.line([(fx, y + h * 0.12), (fx, base)], fill=(70, 70, 70), width=2)
    fw, fh = w * 0.17, h * 0.3
    draw.rectangle([fx, y + h * 0.12, fx + fw, y + h * 0.12 + fh], fill=(255, 255, 255),
                   outline=(170, 170, 170))
    draw.rectangle([fx, y + h * 0.12, fx + fw * 0.26, y + h * 0.12 + fh], fill=(206, 40, 46))
    draw.rectangle([fx + fw * 0.74, y + h * 0.12, fx + fw, y + h * 0.12 + fh], fill=(206, 40, 46))
    mx, my = fx + fw * 0.5, y + h * 0.12 + fh * 0.5
    draw.polygon([(mx, my - 5), (mx + 2, my - 1), (mx + 5, my - 2), (mx + 3, my + 1),
                  (mx + 5, my + 3), (mx + 1, my + 3), (mx, my + 6), (mx - 1, my + 3),
                  (mx - 5, my + 3), (mx - 3, my + 1), (mx - 5, my - 2), (mx - 2, my - 1)],
                 fill=(206, 40, 46))
    # Quebec flag (blue, white cross, fleurs) under the Canada flag
    qx, qy = x + w * 0.2, y + h * 0.52
    qw, qh = w * 0.09, h * 0.22
    draw.line([(qx, y + h * 0.46), (qx, base)], fill=(70, 70, 70), width=2)
    draw.rectangle([qx, qy, qx + qw, qy + qh], fill=(0, 82, 160))
    draw.rectangle([qx + qw * 0.42, qy, qx + qw * 0.58, qy + qh], fill=(255, 255, 255))
    draw.rectangle([qx, qy + qh * 0.42, qx + qw, qy + qh * 0.58], fill=(255, 255, 255))
    for fx_, fy_ in [(0.2, 0.2), (0.8, 0.2), (0.2, 0.8), (0.8, 0.8)]:
        draw.ellipse([qx + qw * fx_ - 1.5, qy + qh * fy_ - 1.5,
                      qx + qw * fx_ + 1.5, qy + qh * fy_ + 1.5], fill=(255, 255, 255))


def sc_bundestag(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (178, 208, 232), (230, 240, 248))
    bx, bw = x + w * 0.14, w * 0.72
    base = y + h * 0.95
    # glass dome
    dcx, dby = bx + bw / 2, y + h * 0.34
    draw.pieslice([dcx - bw * 0.16, dby - h * 0.3, dcx + bw * 0.16, dby + h * 0.06], 180, 360,
                  fill=(168, 204, 228))
    draw.arc([dcx - bw * 0.16, dby - h * 0.3, dcx + bw * 0.16, dby + h * 0.06], 180, 360,
             fill=(90, 140, 170), width=3)
    for k in (-0.1, -0.04, 0.04, 0.1):
        draw.line([(dcx + bw * k, dby - h * 0.28 + abs(k) * h), (dcx + bw * k * 1.4, dby)],
                  fill=(90, 140, 170), width=1)
    draw.rectangle([bx, y + h * 0.34, bx + bw, y + h * 0.42], fill=(104, 114, 132))
    for i in range(6):
        cx = bx + bw * (0.07 + 0.155 * i)
        draw.rectangle([cx - 3, y + h * 0.44, cx + 3, base - 5], fill=(238, 238, 232))
    draw.rectangle([bx - 5, base - 5, bx + bw + 5, base + 1], fill=(104, 114, 132))
    # plaza: trees + tiny figures in front of the parliament
    for tx in (0.05, 0.9):
        px = x + w * tx
        draw.rectangle([px - 1, base - 9, px + 1, base - 3], fill=(110, 84, 50))
        draw.ellipse([px - 6, base - 19, px + 6, base - 8], fill=(74, 130, 74))
    for i, pc in enumerate([(52, 58, 80), (150, 60, 40), (40, 90, 130)]):
        person(draw, x + w * (0.34 + 0.14 * i), base - 3, max(5, h // 13), pc)
    # german flag on top
    fx, fy = dcx, y + h * 0.02
    draw.line([(fx, fy), (fx, dby - h * 0.3)], fill=(70, 70, 70), width=2)
    fw, fh = w * 0.11, h * 0.16
    draw.rectangle([fx, fy, fx + fw, fy + fh / 3], fill=(30, 30, 30))
    draw.rectangle([fx, fy + fh / 3, fx + fw, fy + 2 * fh / 3], fill=(206, 40, 46))
    draw.rectangle([fx, fy + 2 * fh / 3, fx + fw, fy + fh], fill=(240, 190, 40))


def sc_gaza(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (104, 92, 100), (156, 142, 142))
    # smoke plume
    for i in range(4):
        sx, sy = x + w * (0.6 + 0.05 * i), y + h * (0.3 - 0.05 * i)
        draw.ellipse([sx - 9 - i * 2, sy - 6, sx + 9 + i * 2, sy + 6], fill=(120, 114, 118))
    for i, bh in enumerate([0.42, 0.58, 0.36, 0.5, 0.32, 0.46]):
        bx = x + 3 + i * (w / 6)
        draw.rectangle([bx, y + h - h * bh - 3, bx + w / 6 - 6, y + h - 3], fill=(50, 48, 56))
        for r in range(3):
            for c in range(2):
                if (i + r + c) % 3:
                    draw.rectangle([bx + 3 + c * 6, y + h - h * bh + 3 + r * 7,
                                    bx + 6 + c * 6, y + h - h * bh + 6 + r * 7], fill=(240, 200, 110))
    starburst(draw, x + w * 0.3, y + h * 0.26, 11)
    starburst(draw, x + w * 0.82, y + h * 0.42, 8)


def sc_flags(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (212, 224, 238), (238, 243, 248))
    base = y + h * 0.97
    # Mexico flag (vertical stripes)
    fx1 = x + w * 0.14
    draw.line([(fx1, y + h * 0.08), (fx1, base)], fill=(70, 70, 70), width=2)
    fw, fh = w * 0.2, h * 0.34
    fy = y + h * 0.08
    draw.rectangle([fx1, fy, fx1 + fw / 3, fy + fh], fill=(30, 130, 76))
    draw.rectangle([fx1 + fw / 3, fy, fx1 + 2 * fw / 3, fy + fh], fill=(252, 252, 250))
    draw.rectangle([fx1 + 2 * fw / 3, fy, fx1 + fw, fy + fh], fill=(206, 40, 46))
    draw.ellipse([fx1 + fw / 2 - 3, fy + fh / 2 - 3, fx1 + fw / 2 + 3, fy + fh / 2 + 3],
                 fill=(160, 110, 40))
    # US flag (stripes + canton)
    fx2 = x + w * 0.56
    draw.line([(fx2, y + h * 0.08), (fx2, base)], fill=(70, 70, 70), width=2)
    for i in range(7):
        col = (206, 40, 46) if i % 2 == 0 else (252, 252, 250)
        draw.rectangle([fx2, fy + i * fh / 7, fx2 + fw, fy + (i + 1) * fh / 7], fill=col)
    draw.rectangle([fx2, fy, fx2 + fw * 0.45, fy + fh * 4 / 7], fill=(40, 60, 130))
    for r in range(3):
        for c in range(4):
            draw.ellipse([fx2 + 2 + c * 5, fy + 2 + r * 5, fx2 + 4 + c * 5, fy + 4 + r * 5],
                         fill=(255, 255, 255))
    # crowd + sign
    sx, sy = x + w * 0.34, y + h * 0.52
    draw.rectangle([sx, sy, sx + w * 0.3, sy + h * 0.2], fill=(250, 250, 246),
                   outline=(150, 60, 50), width=2)
    draw.line([(sx + 5, sy + 5), (sx + w * 0.24, sy + 5)], fill=(178, 34, 34), width=3)
    draw.line([(sx + 5, sy + 11), (sx + w * 0.18, sy + 11)], fill=(90, 90, 90), width=3)
    for i in range(5):
        person(draw, x + w * (0.14 + 0.18 * i), y + h * 0.82, max(8, h // 7),
               (52, 58, 80) if i % 2 else (96, 66, 52))


def sc_vial(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (204, 234, 224), (238, 250, 244))
    vx, vy = x + w * 0.24, y + h * 0.3
    vw, vh = w * 0.17, h * 0.6
    draw.rectangle([vx + 3, vy - 7, vx + vw - 3, vy], fill=(150, 160, 168))
    draw.rectangle([vx, vy, vx + vw, vy + vh], fill=(228, 242, 246), outline=(90, 130, 140), width=2)
    draw.rectangle([vx + 3, vy + vh * 0.35, vx + vw - 3, vy + vh - 3], fill=(88, 188, 148))
    draw.rectangle([vx + 4, vy + vh * 0.08, vx + vw - 4, vy + vh * 0.26], fill=(255, 255, 255))
    # second smaller vial + red-cross trial sign
    vx2, vy2 = x + w * 0.44, y + h * 0.52
    vw2, vh2 = w * 0.1, h * 0.38
    draw.rectangle([vx2 + 2, vy2 - 5, vx2 + vw2 - 2, vy2], fill=(150, 160, 168))
    draw.rectangle([vx2, vy2, vx2 + vw2, vy2 + vh2], fill=(228, 242, 246), outline=(90, 130, 140), width=2)
    draw.rectangle([vx2 + 2, vy2 + vh2 * 0.4, vx2 + vw2 - 2, vy2 + vh2 - 2], fill=(88, 188, 148))
    sx, sy = x + w * 0.1, y + h * 0.16
    draw.rectangle([sx - 8, sy - 8, sx + 8, sy + 8], fill=(255, 255, 255), outline=(190, 60, 60))
    draw.rectangle([sx - 2, sy - 6, sx + 2, sy + 6], fill=(206, 40, 46))
    draw.rectangle([sx - 6, sy - 2, sx + 6, sy + 2], fill=(206, 40, 46))
    # syringe
    draw.line([(x + w * 0.66, y + h * 0.14), (x + w * 0.5, y + h * 0.46)], fill=(110, 120, 130), width=5)
    draw.polygon([(x + w * 0.5, y + h * 0.46), (x + w * 0.45, y + h * 0.56),
                  (x + w * 0.55, y + h * 0.53)], fill=(110, 120, 130))
    draw.rectangle([x + w * 0.62, y + h * 0.08, x + w * 0.8, y + h * 0.2], fill=(202, 212, 220),
                   outline=(110, 120, 130))
    # virus dots
    for cx, cy, r in [(0.82, 0.55, 8), (0.68, 0.78, 6), (0.88, 0.85, 5)]:
        px, py = x + w * cx, y + h * cy
        for a in range(0, 360, 45):
            dx = math.cos(math.radians(a)) * (r + 3)
            dy = math.sin(math.radians(a)) * (r + 3)
            draw.line([(px, py), (px + dx, py + dy)], fill=(190, 90, 70), width=2)
        draw.ellipse([px - r, py - r, px + r, py + r], fill=(214, 110, 84))


def sc_skater(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (120, 168, 216), (196, 226, 246))
    # crowd band + rink boards behind the ice
    for i in range(14):
        for j in range(2):
            px = x + 6 + i * (w - 12) / 13
            py = y + h * (0.1 + 0.09 * j)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2],
                         fill=[(214, 90, 80), (250, 205, 90), (90, 160, 90),
                               (240, 240, 240)][(i + j) % 4])
    draw.rectangle([x, y + h * 0.26, x + w, y + h * 0.34], fill=(240, 244, 248))
    draw.rectangle([x, y + h * 0.31, x + w, y + h * 0.34], fill=(206, 40, 46))
    draw.rectangle([x, y + h * 0.7, x + w, y + h], fill=(240, 249, 253))
    draw.line([(x, y + h * 0.7), (x + w, y + h * 0.7)], fill=(170, 200, 220), width=2)
    # spiral motion arc
    draw.arc([x + w * 0.18, y + h * 0.08, x + w * 0.86, y + h * 0.95], 300, 160,
             fill=(120, 170, 215), width=2)
    draw.arc([x + w * 0.26, y + h * 0.16, x + w * 0.8, y + h * 0.9], 300, 150,
             fill=(160, 200, 232), width=1)
    cx, cy = x + w * 0.5, y + h * 0.38
    s = max(11, h // 5)
    person(draw, cx, cy, s, (30, 60, 130))
    draw.line([(cx, cy + s * 0.8), (cx - s * 1.1, cy + s * 1.7)], fill=(30, 60, 130), width=4)
    draw.line([(cx, cy + s * 0.8), (cx + s * 1.2, cy + s * 1.4)], fill=(30, 60, 130), width=4)
    draw.line([(cx - s * 1.1, cy + s * 1.85), (cx - s * 0.4, cy + s * 1.85)], fill=(90, 90, 90), width=2)
    draw.line([(cx + s * 1.2, cy + s * 1.55), (cx + s * 1.9, cy + s * 1.55)], fill=(90, 90, 90), width=2)
    draw.line([(cx - 3, cy), (cx - s * 1.3, cy - s * 0.5)], fill=(30, 60, 130), width=4)
    draw.line([(cx + 3, cy), (cx + s * 1.3, cy - s * 0.7)], fill=(30, 60, 130), width=4)
    for sx, sy in [(0.2, 0.2), (0.84, 0.3), (0.7, 0.12)]:
        px, py = x + w * sx, y + h * sy
        draw.line([(px - 3, py), (px + 3, py)], fill=(255, 255, 255), width=1)
        draw.line([(px, py - 3), (px, py + 3)], fill=(255, 255, 255), width=1)


def sc_moto(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (238, 168, 96), (250, 226, 180))
    sun(draw, x + w * 0.84, y + h * 0.24, max(5, h // 8), (255, 170, 60))
    # grandstand with crowd dots, left
    draw.rectangle([x + 2, y + h * 0.3, x + w * 0.3, y + h * 0.62], fill=(96, 104, 120))
    draw.polygon([(x + 2, y + h * 0.3), (x + w * 0.3, y + h * 0.3), (x + w * 0.26, y + h * 0.22),
                  (x + 6, y + h * 0.22)], fill=(70, 78, 94))
    for i in range(6):
        for j in range(3):
            px = x + 8 + i * (w * 0.045)
            py = y + h * (0.38 + 0.08 * j)
            draw.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5],
                         fill=[(214, 90, 80), (250, 205, 90), (240, 240, 240)][(i + j) % 3])
    draw.rectangle([x, y + h * 0.84, x + w, y + h], fill=(116, 112, 106))
    # red-white kerb along the track edge
    for i in range(8):
        kx = x + i * (w / 8)
        draw.rectangle([kx, y + h * 0.8, kx + w / 16, y + h * 0.84],
                       fill=(206, 40, 46) if i % 2 == 0 else (245, 245, 240))
    draw.line([(x, y + h * 0.84), (x + w, y + h * 0.84)], fill=(240, 240, 235), width=2)
    for i in range(3):  # speed lines
        ly = y + h * (0.3 + 0.14 * i)
        draw.line([(x + w * 0.04, ly), (x + w * (0.2 + 0.05 * i), ly)], fill=(200, 170, 130), width=2)
    for wx in (0.3, 0.72):
        cx, cy = x + w * wx, y + h * 0.72
        draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(38, 38, 42), width=4)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(38, 38, 42))
    draw.line([(x + w * 0.3, y + h * 0.72), (x + w * 0.47, y + h * 0.38)], fill=(192, 38, 38), width=5)
    draw.line([(x + w * 0.47, y + h * 0.38), (x + w * 0.72, y + h * 0.72)], fill=(192, 38, 38), width=5)
    draw.line([(x + w * 0.47, y + h * 0.38), (x + w * 0.62, y + h * 0.3)], fill=(58, 58, 62), width=4)
    person(draw, x + w * 0.53, y + h * 0.28, max(9, h // 7), (44, 48, 60))
    nx, ny = x + w * 0.56, y + h * 0.52
    draw.ellipse([nx - 8, ny - 8, nx + 8, ny + 8], fill=(250, 250, 246), outline=(150, 50, 40))
    tf = font(SANS_B, 9)
    draw.text((nx - draw.textlength("93", font=tf) / 2, ny - 5), "93", font=tf, fill=(150, 40, 36))


def sc_flood(draw, x, y, w, h):
    vgrad(draw, (x, y, x + w, y + h), (188, 206, 200), (228, 236, 226))
    # terraced mine pit (left) and hill (right)
    for i, tw in enumerate([0.52, 0.42, 0.32]):
        ty = y + h * (0.18 + 0.13 * i)
        draw.rectangle([x, ty, x + w * tw, ty + h * 0.12], fill=(168, 128, 74) if i % 2 else (188, 148, 88))
    # dark mine entrances cut into the terraces
    for ex, ey in [(0.1, 0.22), (0.3, 0.35), (0.16, 0.48)]:
        draw.rectangle([x + w * ex, y + h * ey, x + w * ex + w * 0.07, y + h * ey + h * 0.09],
                       fill=(30, 24, 18))
        draw.rectangle([x + w * ex - 1, y + h * ey - 2, x + w * ex + w * 0.07 + 1, y + h * ey],
                       fill=(110, 84, 50))
    draw.polygon([(x + w * 0.55, y + h * 0.55), (x + w * 0.78, y + h * 0.2), (x + w, y + h * 0.5),
                  (x + w, y + h * 0.6), (x + w * 0.55, y + h * 0.64)], fill=(96, 128, 84))
    # rain
    for i in range(7):
        rx = x + w * (0.08 + 0.13 * i)
        draw.line([(rx, y + 2), (rx - 3, y + h * 0.14)], fill=(150, 180, 200), width=1)
    wy = y + h * 0.62
    draw.rectangle([x, wy, x + w, y + h], fill=(50, 108, 148))
    for r in range(2):
        for i in range(6):
            ax = x + 5 + i * (w / 6) + (r % 2) * 9
            draw.arc([ax, wy + 3 + r * 10, ax + 24, wy + 10 + r * 10], 0, 180,
                     fill=(180, 220, 240), width=2)
    # house on stilts
    hx, hy = x + w * 0.6, y + h * 0.42
    draw.line([(hx + 3, hy + 14), (hx + 3, wy)], fill=(110, 84, 50), width=2)
    draw.line([(hx + 21, hy + 14), (hx + 21, wy)], fill=(110, 84, 50), width=2)
    draw.rectangle([hx, hy, hx + 24, hy + 14], fill=(238, 232, 220))
    draw.polygon([(hx - 3, hy), (hx + 12, hy - 8), (hx + 27, hy)], fill=(170, 60, 40))
    # rescue boat with crew in orange
    bx, by = x + w * 0.18, wy + h * 0.1
    draw.polygon([(bx, by), (bx + w * 0.2, by), (bx + w * 0.16, by + h * 0.09),
                  (bx + w * 0.04, by + h * 0.09)], fill=(220, 120, 40))
    person(draw, bx + w * 0.08, by - 4, max(6, h // 11), (240, 110, 20))
    person(draw, bx + w * 0.14, by - 4, max(6, h // 11), (240, 110, 20))
    # two rescuers on the bank with a rope line to the water
    person(draw, x + w * 0.62, wy - h * 0.02, max(6, h // 11), (240, 110, 20))
    person(draw, x + w * 0.7, wy - h * 0.02, max(6, h // 11), (30, 60, 110))
    draw.line([(x + w * 0.64, wy + h * 0.02), (x + w * 0.4, wy + h * 0.12)],
              fill=(240, 220, 160), width=1)


# ---------------------------------------------------------------- data
# (kicker, field, region, headline, summary, why, source, status, badge, scene)
STORIES = [
    ("GULF OF OMAN", "IRAN WAR", "MID EAST", "US disables Pacific Archer blockade runner",
     "CENTCOM said Friday an aircraft disabled the ship out of Bandar Abbas; its crew is unharmed.",
     "158 vessels diverted - Hormuz traffic squeezed.",
     "Reuters / AP", "OFFICIAL", "SHIP DISABLED", sc_ship),
    ("SHANGHAI \u00b7 SEOUL", "MARKETS", "E. ASIA", "Asian stocks surge as Beijing pledges support",
     "CSI 300 +4.15% and Kospi +4.34% to 4,915.68; the chip index jumped 17.6%, a record day.",
     "State backing lifted shares across the region.",
     "Reuters", "REPORTED", "KOSPI +4.34%", sc_candles),
    ("WELLINGTON", "ELECTION", "OCEANIA", "NZ final count: coalition holds 65 of 130 seats",
     "The final count leaves National, ACT and NZ First one short of the 66 seats needed.",
     "7 Opportunity MPs now hold the balance.",
     "Reuters / AP", "OFFICIAL", "65 OF 130", sc_hemicycle),
    ("LONDON", "CYBER", "EUROPE", "Cyber incident takes UK benefit sites offline",
     "The DWP pulled benefit and pension services offline as a precaution after an incident.",
     None, "Computer Weekly", "OFFICIAL", "SITES OFFLINE", sc_cyber),
    ("MOMBASA", "JUSTICE", "AFRICA", "Cult leader Mackenzie guilty over 123 deaths",
     "A Kenyan court convicted the preacher of manslaughter after 123 followers died.",
     None, "AP", "REPORTED", "123 DEATHS", sc_scales),
    ("OTTAWA", "RIGHTS", "N. AMERICA", "Top court upholds Quebec's Bill 21 law",
     "Canada's Supreme Court upheld the ban on some public servants wearing religious symbols.",
     None, "BBC / DW", "REPORTED", "BILL 21 UPHELD", sc_bill21),
    ("BERLIN", "BUDGET", "EUROPE", "Bundestag passes \u20ac556bn budget, 317-260",
     "Germany's parliament backed the 2027 budget; new borrowing is second only to 2021's.",
     None, "Reuters", "REPORTED", "317-260", sc_bundestag),
    ("GAZA CITY", "WAR", "MID EAST", "Israeli strikes kill at least four in Gaza",
     "Hamas claimed leader Hayya survived; the toll and claim are one side's account, labelled.",
     None, "Al Jazeera", "CLAIM", "AT LEAST 4 KILLED", sc_gaza),
    ("MEXICO CITY", "DIPLOMACY", "LATAM", "Mexico files complaint over US DEA tip line",
     "Mexico protested a DEA tip line operating in the country, calling it a breach of sovereignty.",
     None, "AP", "REPORTED", "FORMAL COMPLAINT", sc_flags),
    ("KAMPALA", "HEALTH", "AFRICA", "Uganda starts first mRNA Ebola trial in Africa",
     "224 volunteers joined the first African trial of an mRNA vaccine candidate against Ebola.",
     None, "Reuters", "REPORTED", "224 VOLUNTEERS", sc_vial),
    ("TOKYO", "SPORT", "E. ASIA", "Malinin breaks short-program record: 114.81",
     "The US skater set a new world best at the NHK Trophy, extending his unbeaten run.",
     None, "Reuters / AP", "REPORTED", "RECORD 114.81", sc_skater),
    ("VALENCIA", "SPORT", "EUROPE", "Marc M\u00e1rquez says he will retire after 2026",
     "The eight-time champion told reporters in Valencia 2026 will be his final MotoGP season.",
     None, "MotoGP.com / Autosport", "ON RECORD", "8 TITLES", sc_moto),
    ("BOGOR, INDONESIA", "DISASTER", "SE ASIA", "Bogor mine flood: 13 bodies identified, 13 missing",
     "Floods hit the illegal Pongkor gold mine; 13 bodies were handed to families Friday.",
     None, "AP / CNN Indonesia", "REPORTED", "13 + 13", sc_flood),
]

# (number, region, text, source, status letter, field)
# Status letters: O = official word/count, R = reported by outlets,
# CL = one side's claim. Fields feed the masthead's computed field count.
ALSO = [
    (14, "N. AMERICA", "Wall St: S&P 500 +1.60% to 7,297.49 - best week in a year", "Reuters/AP", "R", "MARKETS"),
    (15, "EUROPE", "Belgrade: Student List names Sai\u010di\u0107 its candidate", "Balkan Insight", "R", "POLITICS"),
    (16, "AFRICA", "Darfur: RSF attacks kill at least 14 - CLAIM", "AnewZ", "CL", "WAR"),
    (17, "WORLD", "Mariana Trench: deepest explosive eruption evidence", "Reuters", "R", "SCIENCE"),
    (18, "EUROPE", "Norse Atlantic files for bankruptcy", "Reuters", "R", "BUSINESS"),
    (19, "E. EUROPE", "Zelenskyy to BBC: offers Black Sea ceasefire", "BBC", "R", "DIPLOMACY"),
    (20, "N. AMERICA", "US Thanksgiving storm: 800,000+ homes lose power", "", "R", "WEATHER"),
    (21, "N. AMERICA", "US storm: around 400 flights cancelled", "", "R", "WEATHER"),
    (22, "EUROPE", "Spain: final rallies before Sunday's snap vote", "BBC", "R", "ELECTION"),
    (23, "AFRICA", "DR Congo Ebola: 12,000 cases, 5,900 deaths", "", "R", "HEALTH"),
    (24, "WORLD", "UN flags 16 hunger hotspots", "FAO/WFP", "O", "HUNGER"),
    (25, "MID EAST", "Mecca pact states condemn Houthi attacks", "", "R", "DIPLOMACY"),
    (26, "E. EUROPE", "Ukraine energy sites hit; power exports halted", "", "R", "ENERGY"),
    (27, "MID EAST", "Eisenkot: Likud delaying coalition talks", "", "R", "POLITICS"),
    (28, "EUROPE", "ECB's Hern\u00e1ndez de Cos speaks", "CNBC", "R", "ECONOMY"),
    (29, "LATAM", "Brazil names Trabuco finance minister; real +4%", "AP/Reuters", "R", "ECONOMY"),
    (30, "LATAM", "Brazil: Alckmin becomes security minister", "Reuters", "R", "POLITICS"),
    (31, "S. ASIA", "India cabinet clears delimitation bill", "PTI", "R", "POLITICS"),
    (32, "S. ASIA", "India-US close to a trade deal", "IANS", "R", "TRADE"),
    (33, "S. ASIA", "Sensex falls 989 points on weak cues", "", "R", "MARKETS"),
    (34, "S. ASIA", "India: Tunnel-14 breakthrough, 6.59 km", "IANS", "R", "INFRASTRUCTURE"),
    (35, "S. ASIA", "Rohit Sharma back as Mumbai Indians captain", "", "R", "SPORT"),
    (36, "S. ASIA", "India women beat Malaysia 6-2, reach ACT final", "", "R", "SPORT"),
    (37, "OCEANIA", "Australia passes 20% gas reservation scheme", "Guardian AU", "R", "ENERGY"),
    (38, "EUROPE", "UK-Australia online-safety partnership agreed", "", "R", "TECHNOLOGY"),
    (39, "OCEANIA", "North Melbourne completes AFLW three-peat", "", "R", "SPORT"),
    (40, "SE ASIA", "ICC: Duterte hearing opens Monday (reported Fri)", "", "R", "JUSTICE"),
    (41, "N. AMERICA", "Black Friday shopping begins across the US", "TODAY", "R", "RETAIL"),
    (42, "S. ASIA", "Srinagar coldest night of season: -2\u00b0C", "IANS", "R", "WEATHER"),
    (43, "S. ASIA", "Swiggy Instamart cuts about 340 jobs", "IANS", "R", "JOBS"),
    (44, "S. ASIA", "Karachi building collapse: toll rises to 6", "IANS", "R", "DISASTER"),
]

# distinct fields across pictured + also stories, counted from the data
FIELD_COUNT = len({s[1] for s in STORIES} | {a[5] for a in ALSO})

NUMBERS = [
    ("65/130", "NZ coalition seats; 66 needed"),
    ("+4.34%", "Kospi close, leading Asia's surge"),
    ("114.81", "Malinin's short-program world record"),
    ("\u20ac556bn", "German 2027 budget, passed 317-260"),
    ("800,000", "US homes without power in the storm"),
    ("224", "volunteers in Africa's first mRNA Ebola trial"),
]

CHIPS = [("EUROPE", 8), ("S. ASIA", 9), ("N. AMERICA", 5), ("MID EAST", 4),
         ("AFRICA", 4), ("OCEANIA", 3), ("LATAM", 3), ("E. EUROPE", 2),
         ("E. ASIA", 2), ("SE ASIA", 2), ("WORLD", 2)]

# map pins for the 13 pictured stories: (story number, lon, lat)
PINS = [(1, 58, 24), (2, 121, 33), (3, 174, -42), (4, 0, 51), (5, 39, -4),
        (6, -75, 45), (7, 13, 52), (8, 34, 31), (9, -99, 19), (10, 32, 0),
        (11, 139, 36), (12, 0, 39), (13, 106, -6)]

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

def panel(d, px, py, pw, ph, num, story, large):
    kicker, field, region, head, summ, why, src, status, badge, scene = story
    d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255), outline=(196, 200, 206))
    # scene at the very top of the panel, full bleed inside the frame
    sx, sy = px + 3, py + 3
    sw, sh = pw - 6, (92 if large else 64)
    scene(d, sx, sy, sw, sh)
    d.rectangle([sx, sy, sx + sw, sy + sh], outline=(150, 158, 168))
    # banner strip inside the scene's bottom edge (the winners' signature)
    bh = 17 if large else 14
    d.rectangle([sx, sy + sh - bh, sx + sw, sy + sh], fill=NAVY)
    bf = font(SANS_B, 11 if large else 9)
    d.text((sx + 6, sy + sh - bh + (3 if large else 2)), badge, font=bf,
           fill=(255, 255, 255))
    # number badge overlapping the scene's top-left corner
    r = 10 if large else 9
    d.ellipse([sx + 3, sy + 3, sx + 3 + 2 * r, sy + 3 + 2 * r], fill=RED,
              outline=(255, 255, 255), width=2)
    nf = font(SANS_B, 10 if large else 9)
    t = str(num)
    d.text((sx + 3 + r - d.textlength(t, font=nf) / 2, sy + 3 + r - (6 if large else 5)),
           t, font=nf, fill=(255, 255, 255))
    # kicker row under the scene: location/field + status chip
    ky = sy + sh + 4
    kf = font(SANS_B, 9 if large else 8)
    d.text((px + 5, ky), "%s \u00b7 %s" % (kicker, field), font=kf,
           fill=REGION_COLORS[region])
    sf = font(SANS_B, 8 if large else 7)
    stw = d.textlength(status, font=sf)
    d.rounded_rectangle([px + pw - stw - 13, ky - 1, px + pw - 4, ky + 10], 3,
                        fill=STATUS_COLORS[status])
    d.text((px + pw - stw - 8, ky), status, font=sf, fill=(255, 255, 255))
    # headline / summary / why / source
    ty = ky + 13
    hf = font(SERIF_B, 15 if large else 12)
    hlh = 18 if large else 15
    for ln in wrap(d, head, hf, pw - 10)[:2]:
        d.text((px + 5, ty), ln, font=hf, fill=INK)
        ty += hlh
    ty += 1
    uf = font(SANS, 9 if large else 8)
    ulh = 11 if large else 10
    for ln in wrap(d, summ, uf, pw - 10)[:2]:
        d.text((px + 5, ty), ln, font=uf, fill=(52, 58, 66))
        ty += ulh
    if why:
        ty += 2
        wf = font(SANS, 8)
        wbf = font(SANS_B, 8)
        pre = "WHY IT MATTERS "
        pw_ = d.textlength(pre, font=wbf)
        # the first line shares its row with the red prefix, so wrap it
        # narrower; the remainder continues on a full-width second line
        words = why.split()
        line1, used = "", 0
        for wd in words:
            trial = (line1 + " " + wd).strip()
            if d.textlength(trial, font=wf) <= pw - 10 - pw_ or not line1:
                line1, used = trial, used + 1
            else:
                break
        rest = " ".join(words[used:])
        d.text((px + 5, ty), pre, font=wbf, fill=RED)
        d.text((px + 5 + pw_, ty), line1, font=wf, fill=INK)
        ty += 10
        if rest:
            d.text((px + 5, ty), wrap(d, rest, wf, pw - 10)[0], font=wf, fill=INK)
            ty += 10
    d.text((px + 5, py + ph - 11), src, font=font(SANS_I, 7), fill=GRAY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 28], fill=NAVY)
    d.text((12, 6), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=(255, 255, 255))
    right = ("44 STORIES \u00b7 11 REGIONS \u00b7 %d FIELDS \u00b7 EVERY ONE FROM "
             "FRIDAY 27 NOVEMBER 2026" % FIELD_COUNT)
    rf = font(SANS_B, 10)
    d.text((W - 12 - d.textlength(right, font=rf), 8), right, font=rf, fill=GOLD)

    # date headline + sub-headline (title case, newspaper nameplate style)
    d.text((W / 2, 30), "Friday 27 November 2026", font=font(SERIF_B, 50),
           fill=NAVY, anchor="ma")
    d.rectangle([12, 84, W - 12, 86], fill=GOLD)
    sub = ("US disables Gulf blockade runner \u00b7 NZ coalition one seat short \u00b7 "
           "Asia stocks surge \u00b7 Cult leader guilty over 123 deaths")
    sf = font(SERIF_I, 15)
    d.text((W / 2, 90), sub, font=sf, fill=RED, anchor="ma")

    # region chips
    cx = MARGIN
    cf = font(SANS_B, 8)
    for name, count in CHIPS:
        label = "%s %d" % (name, count)
        tw = d.textlength(label, font=cf)
        d.rounded_rectangle([cx, 112, cx + tw + 12, 129], 5, fill=REGION_COLORS[name])
        d.text((cx + 6, 116), label, font=cf, fill=(255, 255, 255))
        cx += tw + 17

    # timeline strip: bold hour + label segments
    d.rectangle([MARGIN, 136, W - MARGIN, 154], fill=(238, 241, 244))
    d.text((MARGIN + 6, 141), "FRIDAY IN UTC", font=font(SANS_B, 9), fill=NAVY)
    tx = MARGIN + 96
    hbf, lbf = font(SANS_B, 9), font(SANS, 9)
    stops = [("01:00", "NZ final count"), ("03:15", "CENTCOM statement"),
             ("07:30", "Asia close"), ("09:05", "London DWP alert"),
             ("13:20", "Mombasa verdict"), ("16:45", "Ottawa ruling"),
             ("21:30", "Wall St close")]
    for i, (hr, lab) in enumerate(stops):
        if i:
            d.text((tx, 141), "\u00b7 ", font=lbf, fill=GRAY)
            tx += d.textlength("\u00b7 ", font=lbf)
        d.text((tx, 141), hr + " ", font=hbf, fill=NAVY)
        tx += d.textlength(hr + " ", font=hbf)
        d.text((tx, 141), lab + " ", font=lbf, fill=INK)
        tx += d.textlength(lab + " ", font=lbf)

    # pictured grid: row A (3 large + numbers), rows B/C (5 each)
    grid_top = 160
    rowA_h, row_h, gap = 204, 144, 6
    large_w = 245
    for i in range(3):
        panel(d, MARGIN + i * (large_w + gap), grid_top, large_w, rowA_h, i + 1,
              STORIES[i], large=True)
    # numbers panel
    nx, nw = MARGIN + 3 * (large_w + gap), W - MARGIN - (MARGIN + 3 * (large_w + gap))
    d.rectangle([nx, grid_top, nx + nw, grid_top + rowA_h], fill=NAVY)
    d.text((nx + 10, grid_top + 7), "THE DAY IN NUMBERS", font=font(SANS_B, 11), fill=GOLD)
    num_f, cap_f = font(SERIF_B, 20), font(SANS, 7)
    for k, (num, cap) in enumerate(NUMBERS):
        ry = grid_top + 29 + k * 28
        d.text((nx + 10, ry), num, font=num_f, fill=(255, 255, 255))
        nwid = d.textlength(num, font=num_f)
        for j, ln in enumerate(wrap(d, cap, cap_f, nw - nwid - 26)[:2]):
            d.text((nx + 16 + nwid, ry + 3 + j * 9), ln, font=cap_f, fill=(196, 210, 228))
    small_w = (W - 2 * MARGIN - 4 * gap) // 5
    for k in range(10):
        r, c = divmod(k, 5)
        py = grid_top + rowA_h + gap + r * (row_h + gap)
        panel(d, MARGIN + c * (small_w + gap), py, small_w, row_h, k + 4,
              STORIES[3 + k], large=False)

    band_y = grid_top + rowA_h + row_h * 2 + gap * 3 + 4  # 676
    # ALSO list (3 columns, numbers run down each column)
    d.rectangle([MARGIN, band_y, 724, band_y + 17], fill=NAVY2)
    d.text((MARGIN + 6, band_y + 4), "ALSO ON FRIDAY 27 NOVEMBER - 31 MORE STORIES",
           font=font(SANS_B, 9), fill=(255, 255, 255))
    numf, txf = font(SANS_B, 8), font(SANS, 7)
    badf = font(SANS_B, 6)
    bad_cols = {"O": (20, 110, 60), "R": (38, 92, 158), "CL": (178, 34, 34)}
    colw, item_h = 238, 24
    for k, (num, region, text, src, slet, fld) in enumerate(ALSO):
        c, r = divmod(k, 11)
        ix = MARGIN + 2 + c * colw
        iy = band_y + 22 + r * item_h
        d.text((ix, iy), str(num), font=numf, fill=NAVY)
        d.ellipse([ix + 17, iy + 2, ix + 23, iy + 8], fill=REGION_COLORS[region])
        full = text + (" (%s)" % src if src else "")
        for j, ln in enumerate(wrap(d, full, txf, colw - 48)[:2]):
            d.text((ix + 27, iy + j * 9), ln, font=txf, fill=INK)
        # circled status letter at the item's right edge
        bcx, bcy = ix + colw - 13, iy + 5
        d.ellipse([bcx - 6, bcy - 6, bcx + 6, bcy + 6], outline=bad_cols[slet], width=1)
        d.text((bcx - d.textlength(slet, font=badf) / 2, bcy - 3), slet, font=badf,
               fill=bad_cols[slet])

    # world map
    mx0, my0, mx1, my1 = 732, band_y, W - MARGIN, band_y + 150
    d.rectangle([mx0, my0, mx1, my0 + 14], fill=NAVY2)
    d.text((mx0 + 6, my0 + 3), "WHERE IT HAPPENED - pins = pictured stories",
           font=font(SANS_B, 8), fill=(255, 255, 255))
    d.rectangle([mx0, my0 + 14, mx1, my1], fill=(188, 224, 220))
    for poly in CONTINENTS:
        pts = [lonlat(lon, lat, (mx0, my0 + 14, mx1, my1)) for lon, lat in poly]
        d.polygon(pts, fill=(122, 168, 116))
    pin_f = font(SANS_B, 7)
    for num, lon, lat in PINS:
        px_, py_ = lonlat(lon, lat, (mx0, my0 + 14, mx1, my1))
        d.ellipse([px_ - 6, py_ - 6, px_ + 6, py_ + 6], fill=RED, outline=(255, 255, 255))
        t = str(num)
        d.text((px_ - d.textlength(t, font=pin_f) / 2, py_ - 4), t, font=pin_f,
               fill=(255, 255, 255))

    # date check (two-way)
    fy = my1 + 8
    d.rectangle([mx0, fy, mx1, band_y + 286], outline=RED, width=1)
    d.text((mx0 + 6, fy + 4), "DATE CHECK", font=font(SANS_B, 9), fill=RED)
    dc = ("Every story above happened or was first reported on Friday 27 Nov 2026 (UTC). "
          "LEFT OUT, from an earlier day: Kuwait drone strike (Thu 26) \u00b7 Ibiza tanker "
          "capsize (Thu 26) \u00b7 Guinea-Bissau vote delay (Thu 26) \u00b7 EU budget summit "
          "(Thu 26) \u00b7 Cairo tanker fire (Wed 25). NOT YET HAPPENED: Spain's general "
          "election (Sun 29) \u00b7 Taiwan local elections (Sat 28) \u00b7 Victoria state "
          "election (Sat 28).")
    ty = fy + 16
    for ln in wrap(d, dc, font(SANS, 7), mx1 - mx0 - 12):
        d.text((mx0 + 6, ty), ln, font=font(SANS, 7), fill=(120, 26, 32))
        ty += 9

    # legend
    ly = band_y + 292
    lg = ("HOW SURE - OFFICIAL: an authority's own word or count \u00b7 REPORTED: carried by "
          "named outlets \u00b7 ON RECORD: a named person said it \u00b7 CLAIM: one side's word, "
          "unverified. ALSO badges: O official \u00b7 R reported \u00b7 CL one side's claim. "
          "All scenes are drawn illustrations, not photographs.")
    for ln in wrap(d, lg, font(SANS, 7), W - 2 * MARGIN):
        d.text((MARGIN, ly), ln, font=font(SANS, 7), fill=GRAY)
        ly += 9

    # light grain for print texture
    noise = Image.effect_noise((W, H), 9).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.012)
    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
