#!/usr/bin/env python3
"""Loaf Achieved — a tiny kitchen robot hoists its first sourdough.

The whole scene is drawn with layered PIL shapes: soft gradients for the
warm peach kitchen, blurred ellipses for flour clouds, and hard-edged
shapes for the robot and the lopsided loaf it is so proud of. Rendering
at 2x and downscaling keeps every edge film-smooth.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersampling factor; final frame is 1024x1024
W = H = 1024 * S
random.seed(20261214)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(top, bottom):
    img = Image.new("RGB", (1, H))
    px = img.load()
    for y in range(H):
        px[0, y] = lerp(top, bottom, y / H)
    return img.resize((W, H))


def soft_ellipse(base, box, color, blur):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse([c * S for c in box], fill=color)
    base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur * S)))


def blob(draw, cx, cy, rx, ry, wobble, phase, fill):
    """A slightly irregular closed shape — bread, not a billiard ball."""
    pts = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 1 + wobble * math.sin(3 * a + phase) + 0.5 * wobble * math.sin(5 * a)
        pts.append(((cx + rx * r * math.cos(a)) * S,
                    (cy + ry * r * math.sin(a)) * S))
    draw.polygon(pts, fill=fill)
    return pts


def draw_background(img):
    d = ImageDraw.Draw(img, "RGBA")
    # window light, left
    soft_ellipse(img, (-260, 60, 420, 760), (255, 236, 196, 120), 90)
    # shelf with three jars, right — background element 1
    d.rounded_rectangle([700 * S, 238 * S, 990 * S, 256 * S], 8 * S,
                        fill=(150, 98, 62, 255))
    for x, h, c in ((726, 96, (222, 180, 128)), (806, 128, (196, 140, 96)),
                    (892, 84, (232, 198, 148))):
        d.rounded_rectangle([x * S, (238 - h) * S, (x + 62) * S, 238 * S],
                            14 * S, fill=c + (255,))
        d.rectangle([x * S, (238 - h) * S, (x + 62) * S, (252 - h) * S],
                    fill=(120, 76, 46, 255))
    # hanging ladle + whisk, left — elements 2 and 3
    d.line([118 * S, 70 * S, 118 * S, 210 * S], fill=(110, 78, 52, 255),
           width=7 * S)
    d.ellipse([86 * S, 206 * S, 150 * S, 274 * S], fill=(178, 168, 156, 255))
    d.ellipse([96 * S, 214 * S, 140 * S, 262 * S], fill=(150, 140, 128, 255))
    d.line([196 * S, 70 * S, 196 * S, 168 * S], fill=(110, 78, 52, 255),
           width=7 * S)
    for k in (-26, -13, 0, 13, 26):
        d.arc([(196 + k - 22) * S, 160 * S, (196 + k + 22) * S, 286 * S],
              300, 240, fill=(168, 158, 146, 255), width=5 * S)
    # counter + wooden board — element 4
    d.rectangle([0, 884 * S, W, H], fill=(172, 112, 70, 255))
    d.rectangle([0, 884 * S, W, 902 * S], fill=(196, 134, 86, 255))
    d.rounded_rectangle([196 * S, 896 * S, 836 * S, 946 * S], 24 * S,
                        fill=(214, 162, 104, 255))
    for y in (912, 928):
        d.line([216 * S, y * S, 816 * S, y * S], fill=(188, 138, 84, 160),
               width=4 * S)
    # robot's ground shadow
    soft_ellipse(img, (300, 884, 724, 952), (90, 48, 26, 110), 26)


def draw_robot(img):
    d = ImageDraw.Draw(img, "RGBA")
    cx = 512
    # stubby legs + feet
    for x in (452, 540):
        d.rounded_rectangle([x * S, 826 * S, (x + 34) * S, 902 * S], 14 * S,
                            fill=(96, 104, 116, 255))
        d.rounded_rectangle([(x - 14) * S, 892 * S, (x + 52) * S, 922 * S],
                            14 * S, fill=(70, 76, 88, 255))
    # round body, warm enamel teal
    blob(d, cx, 706, 168, 158, 0.012, 0.7, (86, 150, 146, 255))
    soft_ellipse(img, (cx - 150, 576, cx - 10, 760), (150, 205, 196, 90), 40)
    soft_ellipse(img, (cx + 40, 700, cx + 168, 862), (48, 104, 102, 110), 42)
    # cream apron
    d.polygon([(cx - 104) * S, 648 * S, (cx + 104) * S, 648 * S,
               (cx + 128) * S, 838 * S, (cx - 128) * S, 838 * S],
              fill=(250, 240, 220, 255))
    d.rounded_rectangle([(cx - 104) * S, 634 * S, (cx + 104) * S, 664 * S],
                        12 * S, fill=(244, 230, 204, 255))
    # apron pocket with a tiny wheat stitch
    d.rounded_rectangle([(cx - 52) * S, 742 * S, (cx + 52) * S, 816 * S],
                        12 * S, outline=(216, 192, 152, 255), width=5 * S)
    d.line([cx * S, 800 * S, cx * S, 758 * S], fill=(206, 164, 92, 255),
           width=5 * S)
    for k in range(3):
        y = 766 + k * 12
        d.line([cx * S, y * S, (cx - 18) * S, (y - 12) * S],
               fill=(206, 164, 92, 255), width=5 * S)
        d.line([cx * S, y * S, (cx + 18) * S, (y - 12) * S],
               fill=(206, 164, 92, 255), width=5 * S)
    # arms raised, straining under the loaf
    for side in (-1, 1):
        sx, sy = cx + side * 146, 640
        # the loaf leans left, so the right arm reaches higher to meet it
        hx, hy = cx + side * 222, 456 if side < 0 else 402
        d.line([sx * S, sy * S, hx * S, hy * S], fill=(76, 132, 128, 255),
               width=52 * S)
        d.line([sx * S, sy * S, hx * S, hy * S], fill=(96, 156, 150, 255),
               width=36 * S)
        # mitten hand gripping from below
        d.ellipse([(hx - 40) * S, (hy - 34) * S, (hx + 40) * S, (hy + 34) * S],
                  fill=(250, 240, 220, 255))
        for f in (-22, 0, 22):
            d.ellipse([(hx + f - 13) * S, (hy - 52) * S, (hx + f + 13) * S,
                       (hy - 18) * S], fill=(250, 240, 220, 255))
    # head: cream dome, flour-dusted
    blob(d, cx, 512, 148, 128, 0.01, 2.1, (252, 244, 226, 255))
    soft_ellipse(img, (cx - 140, 410, cx - 20, 560), (255, 252, 244, 110), 36)
    soft_ellipse(img, (cx + 30, 520, cx + 148, 640), (232, 210, 182, 120), 38)
    # ear caps + antenna with a wheat bobble
    for side in (-1, 1):
        d.ellipse([(cx + side * 148 - 26) * S, 492 * S,
                   (cx + side * 148 + 26) * S, 556 * S], fill=(226, 120, 84, 255))
    d.line([cx * S, 392 * S, (cx - 8) * S, 344 * S], fill=(96, 104, 116, 255),
           width=9 * S)
    d.ellipse([(cx - 26) * S, 316 * S, (cx + 10) * S, 352 * S],
              fill=(240, 178, 84, 255))
    # one big amber eye, squinting proudly (happy arc lid)
    soft_ellipse(img, (cx - 96, 428, cx + 96, 620), (255, 190, 92, 90), 44)
    d.ellipse([(cx - 72) * S, 452 * S, (cx + 72) * S, 596 * S],
              fill=(66, 44, 34, 255))
    d.ellipse([(cx - 58) * S, 466 * S, (cx + 58) * S, 582 * S],
              fill=(244, 166, 60, 255))
    d.ellipse([(cx - 30) * S, 494 * S, (cx + 30) * S, 554 * S],
              fill=(58, 36, 26, 255))
    d.ellipse([(cx - 44) * S, 480 * S, (cx - 12) * S, 512 * S],
              fill=(255, 248, 232, 255))
    d.ellipse([(cx + 16) * S, 536 * S, (cx + 34) * S, 554 * S],
              fill=(255, 236, 196, 220))
    # proud squint: a curved lid sweeping down over the top of the eye
    lid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lid)
    ld.ellipse([(cx - 86) * S, 420 * S, (cx + 86) * S, 528 * S],
               fill=(252, 244, 226, 255))
    ld.rectangle([(cx - 86) * S, 420 * S, (cx + 86) * S, 470 * S],
                 fill=(252, 244, 226, 255))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([(cx - 74) * S, 450 * S, (cx + 74) * S, 598 * S],
                                 fill=255)
    img.paste(lid, (0, 0), Image.composite(lid.split()[3],
                                           Image.new("L", (W, H), 0), mask))
    d = ImageDraw.Draw(img, "RGBA")
    d.arc([(cx - 86) * S, 420 * S, (cx + 86) * S, 528 * S], 18, 162,
          fill=(196, 160, 124, 255), width=7 * S)
    # rosy cheeks + tiny determined smile
    soft_ellipse(img, (cx - 142, 556, cx - 66, 612), (244, 150, 118, 150), 18)
    soft_ellipse(img, (cx + 66, 556, cx + 142, 612), (244, 150, 118, 150), 18)
    d.arc([(cx - 34) * S, 584 * S, (cx + 34) * S, 640 * S], 25, 155,
          fill=(150, 96, 66, 255), width=8 * S)
    # flour dusting on face and apron
    for _ in range(120):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(0.62, 1.0)
        x, y = cx + 146 * r * math.cos(a), 512 + 126 * r * math.sin(a)
        s = random.uniform(2, 5)
        d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S],
                  fill=(255, 255, 255, random.randint(120, 220)))
    for _ in range(90):
        x = random.uniform(cx - 118, cx + 118)
        y = random.uniform(656, 832)
        s = random.uniform(2, 6)
        d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S],
                  fill=(255, 255, 255, random.randint(110, 210)))


def draw_loaf(img):
    """Huge lopsided sourdough, leaning hard left, scored crust."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer, "RGBA")
    cx, cy, rx, ry = 492, 262, 296, 196
    # crust body with baked gradient bands
    blob(d, cx, cy, rx, ry, 0.03, 1.2, (196, 122, 52, 255))
    blob(d, cx - 6, cy - 16, rx - 26, ry - 30, 0.03, 1.2, (222, 152, 74, 255))
    blob(d, cx - 14, cy - 34, rx - 74, ry - 62, 0.035, 1.2, (240, 182, 102, 255))
    # darker toasted patches
    for x, y, r in ((300, 236, 74), (612, 210, 60), (700, 322, 66),
                    (404, 384, 58)):
        soft_ellipse(layer, (x - r, y - r * 0.6, x + r, y + r * 0.6),
                     (166, 92, 38, 90), 30)
    # scored slashes: curved, tapered, opening pale
    for x, y, ang in ((318, 226, -26), (472, 182, -18), (618, 214, -10)):
        for t in range(21):
            u = t / 20 - 0.5
            px = x + 150 * u * math.cos(math.radians(ang))
            py = y + 150 * u * math.sin(math.radians(ang)) + 26 * (u * u)
            r = 17 * (1 - (2 * u) ** 2) + 3
            d.ellipse([(px - r) * S, (py - r * 0.62) * S, (px + r) * S,
                       (py + r * 0.62) * S], fill=(252, 234, 196, 255))
    # flour handprint pressed into the crust, soft-edged
    hand = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hand)
    hx, hy = 572, 330
    hd.ellipse([(hx - 30) * S, (hy - 22) * S, (hx + 30) * S, (hy + 36) * S],
               fill=(255, 250, 238, 190))
    for fx, fy, fr in ((-36, -46, 11), (-12, -58, 12), (13, -56, 12),
                       (36, -42, 10), (47, -4, 10)):
        hd.ellipse([(hx + fx - fr) * S, (hy + fy - fr * 1.8) * S,
                    (hx + fx + fr) * S, (hy + fy + fr * 1.8) * S],
                   fill=(255, 250, 238, 190))
    layer.alpha_composite(hand.filter(ImageFilter.GaussianBlur(3 * S)))
    d = ImageDraw.Draw(layer, "RGBA")
    # loose flour dust on top
    for _ in range(170):
        a = random.uniform(math.pi, 2 * math.pi)
        r = random.uniform(0.35, 0.98)
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
        s = random.uniform(2, 6)
        d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S],
                  fill=(255, 252, 244, random.randint(70, 180)))
    # lean the whole loaf left, sagging over the robot's head
    layer = layer.rotate(9, resample=Image.BICUBIC, center=(500 * S, 420 * S))
    img.alpha_composite(layer)


def draw_flour_puffs(img):
    for x, y, r in ((238, 906, 86), (330, 928, 64), (700, 922, 78),
                    (792, 900, 58), (512, 940, 96)):
        soft_ellipse(img, (x - r, y - r * 0.42, x + r, y + r * 0.42),
                     (255, 250, 240, 150), 22)
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(140):  # drifting motes in the window light
        x, y = random.uniform(40, 760), random.uniform(120, 860)
        s = random.uniform(1.5, 4)
        d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S],
                  fill=(255, 246, 226, random.randint(60, 150)))


def render():
    img = vertical_gradient((255, 214, 170), (248, 176, 128)).convert("RGBA")
    draw_background(img)
    draw_robot(img)      # arms up first…
    draw_loaf(img)       # …so the loaf rests on the mittens
    draw_flour_puffs(img)
    # warm vignette to close the frame
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(vig).ellipse([-260 * S, -200 * S, (1024 + 260) * S,
                                 (1024 + 200) * S], fill=(0, 0, 0, 0))
    edge = Image.new("RGBA", (W, H), (120, 56, 28, 90))
    edge.paste(vig, (0, 0), vig)
    img.alpha_composite(edge.filter(ImageFilter.GaussianBlur(120 * S)))
    return img.convert("RGB").resize((1024, 1024), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    image = render()
    assert image.size == (1024, 1024), image.size
    image.save(path, "PNG", optimize=True)
    size = os.path.getsize(path)
    assert size <= 1024 * 1024, f"entry.png is {size} bytes, over the 1 MiB gate"
    print(f"wrote {path} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
