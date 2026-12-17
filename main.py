#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat -- entry.

Draws one caption-free 1024x1024 PNG with pure stdlib raster code
(no PIL in the grading sandbox): a frantic twin-bell alarm clock
rings, sweats and blasts a trumpet at a huge orange cat that sleeps
through all of it, one paw draped over its ear. The joke is scale
and futility -- maximum effort, zero effect.
Writes entry.png under MAKEFUN_OUTPUT_DIR (default /output).
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)


def ring(cx, cy, r, thick, c, a0=0, a1=360):
    steps = int(r * 8) + 40
    for s in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * s / steps)
        for t in range(-thick // 2, thick // 2 + 1):
            put(int(cx + (r + t) * math.cos(a)), int(cy + (r + t) * math.sin(a)), c)


def line(x0, y0, x1, y1, thick, c):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for s in range(n + 1):
        x = x0 + (x1 - x0) * s / n
        y = y0 + (y1 - y0) * s / n
        ellipse(x, y, thick / 2, thick / 2, c)


def tri(p, q, r, c):
    minx, maxx = int(min(p[0], q[0], r[0])), int(max(p[0], q[0], r[0]))
    miny, maxy = int(min(p[1], q[1], r[1])), int(max(p[1], q[1], r[1]))
    d = (q[1] - r[1]) * (p[0] - r[0]) + (r[0] - q[0]) * (p[1] - r[1])
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((q[1] - r[1]) * (x - r[0]) + (r[0] - q[0]) * (y - r[1])) / d
            b = ((r[1] - p[1]) * (x - r[0]) + (p[0] - r[0]) * (y - r[1])) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            put(x, y, c)


# palette
WALL = (250, 238, 214); FLOOR = (222, 184, 138); RUG = (178, 84, 72)
RUG2 = (196, 108, 92); CAT = (240, 140, 44); CATD = (214, 104, 28)
CREAM = (255, 240, 214); RED = (206, 48, 44); DARK = (52, 40, 36)
GOLD = (244, 190, 60); BLUE = (90, 160, 220); WHITE = (255, 255, 250)

# room: wall, floor, rug, window with morning sun
rect(0, 0, W, 700, WALL)
rect(0, 700, W, H, FLOOR)
ellipse(540, 880, 470, 120, RUG)
ellipse(540, 880, 400, 92, RUG2)
rect(742, 70, 972, 330, (190, 224, 245))
rect(742, 70, 972, 92, (150, 110, 80)); rect(742, 308, 972, 330, (150, 110, 80))
rect(742, 70, 764, 330, (150, 110, 80)); rect(950, 70, 972, 330, (150, 110, 80))
rect(846, 70, 868, 330, (150, 110, 80))
ellipse(915, 140, 42, 42, GOLD)

# --- the cat: huge, curled, dead asleep (right side) ---
ellipse(700, 800, 285, 130, CAT)                 # body loaf
ellipse(700, 845, 250, 85, CATD)                 # belly shade
for i, dx in enumerate((-150, -70, 20, 110)):    # back stripes
    ring(700 + dx, 800, 118 - i * 6, 16, CATD, 200, 320)
ellipse(478, 768, 108, 92, CAT)                  # head
tri((404, 716), (392, 620), (468, 676), CAT)     # ear L
tri((492, 676), (556, 612), (562, 714), CAT)     # ear R
tri((416, 700), (410, 648), (450, 682), (250, 180, 170))
tri((512, 680), (544, 640), (546, 700), (250, 180, 170))
ellipse(478, 806, 58, 40, CREAM)                 # muzzle
ring(428, 756, 26, 9, DARK, 15, 165)             # closed eye L (arc)
ring(524, 756, 26, 9, DARK, 15, 165)             # closed eye R
tri((466, 786), (490, 786), (478, 800), (226, 110, 120))  # nose
ring(478, 806, 20, 7, DARK, 20, 160)             # content mouth
for s in (-1, 1):                                # whiskers
    for dy in (-12, 0, 12):
        line(478 + s * 44, 796 + dy, 478 + s * 140, 790 + dy * 2, 5, (120, 90, 70))
ellipse(560, 884, 96, 40, CAT)                   # front paw stretched
ellipse(620, 884, 40, 34, CREAM)
# tail curling around, tip twitching (the only sign of life)
ring(880, 830, 105, 44, CAT, -40, 190)
ring(880, 830, 105, 16, CATD, 120, 190)
# paw draped over ear: the punchline
line(600, 760, 520, 690, 52, CAT)
ellipse(512, 686, 44, 36, CREAM)

# --- the alarm clock: small, frantic (left side) ---
cx, cy, r = 205, 700, 128
line(cx - 70, cy + 105, cx - 105, cy + 185, 20, DARK)   # legs
line(cx + 70, cy + 105, cx + 105, cy + 185, 20, DARK)
ellipse(cx - 112, cy + 192, 34, 14, DARK)
ellipse(cx + 112, cy + 192, 34, 14, DARK)
ellipse(cx - 105, cy - 128, 58, 42, GOLD)               # bells
ellipse(cx + 105, cy - 128, 58, 42, GOLD)
line(cx - 60, cy - 105, cx - 95, cy - 140, 16, DARK)
line(cx + 60, cy - 105, cx + 95, cy - 140, 16, DARK)
ellipse(cx, cy - 150, 18, 18, RED)                      # hammer knob
ellipse(cx, cy, r, r, RED)                              # case
ellipse(cx, cy, r - 22, r - 22, WHITE)                  # face
for k in range(12):                                     # hour ticks
    a = math.radians(k * 30)
    line(cx + 82 * math.cos(a), cy + 82 * math.sin(a),
         cx + 96 * math.cos(a), cy + 96 * math.sin(a), 8, DARK)
line(cx, cy, cx + 8, cy - 78, 13, DARK)                 # minute hand up
line(cx, cy, cx + 62, cy + 30, 13, DARK)                # hour hand
ellipse(cx, cy, 13, 13, RED)
# panicked eyes above the hands, open shouting mouth below
ellipse(cx - 38, cy - 34, 17, 21, DARK)
ellipse(cx + 38, cy - 34, 17, 21, DARK)
ellipse(cx - 32, cy - 42, 6, 7, WHITE)
ellipse(cx + 44, cy - 42, 6, 7, WHITE)
ellipse(cx, cy + 58, 26, 32, (120, 30, 30))              # screaming mouth
ellipse(cx, cy + 76, 16, 12, (240, 130, 140))
# arms: one waving a tiny flag of surrender-red, one holding trumpet
line(cx - 118, cy + 30, cx - 185, cy - 60, 22, RED)
line(cx - 185, cy - 60, cx - 185, cy - 150, 10, DARK)
tri((cx - 185, cy - 150), (cx - 185, cy - 100), (cx - 118, cy - 125), RED)
line(cx + 118, cy + 20, cx + 185, cy - 10, 22, RED)
tri((cx + 185, cy - 34), (cx + 185, cy + 16), (cx + 285, cy - 9), GOLD)  # trumpet cone
rect(cx + 150, cy - 16, cx + 200, cy - 2, GOLD)
# sound arcs blasting toward the cat, sweat flying
for rr in (60, 105, 150):
    ring(cx + 300, cy - 9, rr, 13, BLUE, -48, 48)
for (sx, sy) in ((60, 480), (330, 470), (105, 430), (300, 420)):
    ellipse(sx, sy, 13, 20, BLUE)
    tri((sx - 12, sy - 8), (sx + 12, sy - 8), (sx, sy - 38), BLUE)
# motion ticks around bells
for (mx, my, a) in ((52, 540, -30), (360, 540, 30), (70, 620, -60), (345, 625, 60)):
    line(mx, my, mx + 44 * math.cos(math.radians(a)), my + 44 * math.sin(math.radians(a)), 10, DARK)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    n = write_png(os.path.join(out_dir, "entry.png"))
    print(f"entry.png {W}x{H} {n} bytes")


if __name__ == "__main__":
    main()
