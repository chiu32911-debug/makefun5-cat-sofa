"""Draw a 1024x1024 PNG: an innocent cat beside a sofa it definitely didn't touch.

The cushion carries a cat-shaped dent, claw marks and orange fur; the cat,
halo on and eyes wide, has clearly never met this sofa. Pure standard
library. Writes /output/entry.png.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)


def ring(cx, cy, rx, ry, thick, c):
    for y in range(int(cy - ry - thick), int(cy + ry + thick) + 1):
        for x in range(int(cx - rx - thick), int(cx + rx + thick) + 1):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if 1 - thick / min(rx, ry) <= d <= 1 + thick / min(rx, ry):
                set_px(x, y, c)


def line(x0, y0, x1, y1, thick, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, thick, thick, c)


def tri(p1, p2, p3, c):
    minx = min(p1[0], p2[0], p3[0]); maxx = max(p1[0], p2[0], p3[0])
    miny = min(p1[1], p2[1], p3[1]); maxy = max(p1[1], p2[1], p3[1])
    def sign(a, b, p):
        return (p[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (p[1] - b[1])
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            d1, d2, d3 = sign(p1, p2, (x, y)), sign(p2, p3, (x, y)), sign(p3, p1, (x, y))
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)):
                set_px(x, y, c)


# room
rect(0, 0, W, 760, (238, 228, 210))
rect(0, 760, W, H, (176, 138, 102))
for x in range(0, W, 128):
    line(x, 760, x - 60, H, 2, (150, 114, 80))
ellipse(512, 900, 430, 80, (196, 90, 80))          # rug
ellipse(512, 900, 380, 62, (214, 120, 104))

# sofa (left/centre): back, arms, seat cushions
rect(90, 330, 700, 640, (86, 118, 140))            # back
rect(90, 330, 700, 380, (74, 104, 126))
rect(70, 470, 190, 760, (74, 104, 126))            # left arm
rect(600, 470, 720, 760, (74, 104, 126))           # right arm
rect(190, 560, 395, 745, (102, 138, 160))          # left seat cushion
rect(400, 560, 600, 745, (96, 130, 152))           # right seat cushion (the crime scene)
rect(110, 740, 680, 780, (64, 92, 112))            # base
rect(130, 780, 170, 830, (70, 50, 36)); rect(620, 780, 660, 830, (70, 50, 36))

# evidence on right cushion: cat-shaped dent (darker), claw marks, fur tufts
ellipse(500, 625, 78, 42, (70, 98, 120))           # dent body
ellipse(545, 590, 34, 30, (70, 98, 120))           # dent head
tri((522, 568), (530, 540), (542, 564), (70, 98, 120))
tri((548, 562), (562, 538), (566, 568), (70, 98, 120))
for i in range(4):                                  # claw scratches on arm + cushion
    line(612 + i * 16, 500, 600 + i * 16, 580, 3, (225, 232, 238))
    line(430 + i * 14, 655, 420 + i * 14, 695, 2, (225, 232, 238))
import random
random.seed(7)
for _ in range(150):                                # orange fur everywhere on sofa
    x = random.randint(200, 690); y = random.randint(480, 700)
    line(x, y, x + random.randint(-14, 14), y + random.randint(-4, 4), 1, (232, 150, 70))
# toppled cushion on floor
rect(300, 820, 520, 880, (102, 138, 160))
line(300, 820, 520, 880, 3, (74, 104, 126))

# cat sitting upright at right, halo, huge innocent eyes, paws together
cx = 830
line(cx + 90, 880, cx + 170, 760, 16, (232, 150, 70))   # tail up
ellipse(cx, 790, 105, 120, (240, 164, 84))              # body
ellipse(cx, 820, 62, 82, (250, 226, 196))               # belly
ellipse(cx - 38, 905, 34, 16, (240, 164, 84))           # paws
ellipse(cx + 38, 905, 34, 16, (240, 164, 84))
for i in range(5):                                       # stripes
    line(cx - 80 + i * 8, 720 + i * 26, cx - 40, 730 + i * 26, 4, (206, 120, 52))
ellipse(cx, 600, 105, 92, (244, 172, 92))               # head
tri((cx - 88, 548), (cx - 78, 452), (cx - 28, 522), (244, 172, 92))   # ears
tri((cx + 88, 548), (cx + 78, 452), (cx + 28, 522), (244, 172, 92))
tri((cx - 76, 532), (cx - 70, 478), (cx - 42, 516), (246, 180, 180))
tri((cx + 76, 532), (cx + 70, 478), (cx + 42, 516), (246, 180, 180))
ellipse(cx - 40, 596, 27, 34, (255, 255, 255))          # big innocent eyes
ellipse(cx + 40, 596, 27, 34, (255, 255, 255))
ellipse(cx - 40, 604, 13, 18, (40, 36, 34))
ellipse(cx + 40, 604, 13, 18, (40, 36, 34))
ellipse(cx - 46, 592, 5, 6, (255, 255, 255))
ellipse(cx + 34, 592, 5, 6, (255, 255, 255))
# raised innocent brows
line(cx - 66, 548, cx - 18, 538, 4, (160, 92, 40))
line(cx + 66, 548, cx + 18, 538, 4, (160, 92, 40))
tri((cx - 10, 632), (cx + 10, 632), (cx, 644), (224, 110, 120))       # nose
line(cx, 644, cx, 654, 3, (120, 70, 40))
line(cx, 654, cx - 16, 664, 3, (120, 70, 40))           # tiny o-mouth
line(cx, 654, cx + 16, 664, 3, (120, 70, 40))
for s in (-1, 1):                                        # whiskers
    for dy in (-8, 4, 16):
        line(cx + s * 55, 636 + dy, cx + s * 140, 626 + dy * 2, 2, (120, 110, 100))
ring(cx, 428, 72, 20, 7, (250, 204, 60))                # halo


def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(png)
    print("innocent cat, guilty cushion:", len(png), "bytes")


if __name__ == "__main__":
    main()
