# Draw the Cutest Puppy — make.fun entry
# Revised on 2026-12-06: a butterfly hovers over the raised paw and both
# pupils slide after it - a caught moment, not just a portrait.
# Pure procedural drawing with PIL. Deterministic: no random, no time, no network.
# Run: python3 main.py  -> writes /output/entry.png (1024x1024)
"""Draw the Cutest Puppy - entry program.

Draws one original illustration, procedurally, with PIL: a golden
puppy caught mid-moment as a butterfly hovers over its raised front
paw. Both pupils slide after the butterfly; that single caught
instant, rather than a static portrait, is the whole idea.

Scene inventory (back to front):
  * warm cream gradient sky and a soft sun in the top-left corner,
  * soft polka dots and a green grass strip along the bottom,
  * small five-petal flowers scattered on the grass,
  * the puppy: a light-tipped tail behind the body, a round body
    with a pale belly patch, big front paws with toe lines,
  * long floppy ears in a darker gold, a round head with a
    three-lobe forehead tuft and darker patches around the eyes,
  * huge glossy eyes with two highlights each, pink blush,
  * a pale muzzle, dark nose, smiling mouth and a pink tongue,
  * a red collar with a round gold bone tag,
  * the butterfly itself, plus two sparkles beside it,
  * floating hearts and two paw prints in the air.

Determinism: no randomness, no clock, no network, no input files.
The picture is rendered at 2x and downscaled with LANCZOS, so two
runs of this program write byte-identical PNG files.
"""
import os
from PIL import Image, ImageDraw

S = 2  # supersampling factor (rendered at 2x, downscaled at the end)
W = H = 1024
OUT = "/output/entry.png"

def sc(v):
    return int(round(v * S))

def xy(box):
    out = []
    for v in box:
        if isinstance(v, (tuple, list)):
            out.extend(sc(x) for x in v)
        else:
            out.append(sc(v))
    return out

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def main():
    img = Image.new("RGB", (W * S, H * S))
    d = ImageDraw.Draw(img, "RGBA")

    # ---- background: warm cream vertical gradient ----
    top = (255, 233, 201)
    bot = (255, 205, 158)
    for y in range(H * S):
        d.line([(0, y), (W * S, y)], fill=lerp(top, bot, y / (H * S)))

    # ---- soft sun, top left ----
    d.ellipse(xy([60, 60, 260, 260]), fill=(255, 214, 130, 255))
    d.ellipse(xy([88, 88, 232, 232]), fill=(255, 226, 160, 255))

    # ---- polka dots ----
    dot = (255, 255, 255, 90)
    for (cx, cy, r) in [(140, 330, 16), (880, 180, 20), (930, 420, 14),
                        (90, 620, 18), (920, 660, 16), (180, 880, 14),
                        (850, 880, 18), (700, 120, 12), (330, 90, 12)]:
        d.ellipse(xy([cx - r, cy - r, cx + r, cy + r]), fill=dot)

    # ---- grass strip at the bottom ----
    d.ellipse(xy([-80, 880, 1104, 1080]), fill=(168, 214, 141, 255))
    d.ellipse(xy([-80, 920, 1104, 1120]), fill=(146, 200, 120, 255))

    # ---- small flowers on the grass ----
    def flower(cx, cy, r, petal, center):
        for ang in range(0, 360, 72):
            import math
            px = cx + r * 0.95 * math.cos(math.radians(ang))
            py = cy + r * 0.95 * math.sin(math.radians(ang))
            d.ellipse(xy([px - r * 0.55, py - r * 0.55, px + r * 0.55, py + r * 0.55]),
                      fill=petal)
        d.ellipse(xy([cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5]),
                  fill=center)

    flower(150, 940, 22, (255, 255, 255, 255), (255, 205, 90, 255))
    flower(880, 950, 24, (255, 255, 255, 255), (255, 205, 90, 255))
    flower(700, 985, 18, (255, 183, 197, 255), (255, 205, 90, 255))
    flower(330, 990, 18, (255, 183, 197, 255), (255, 205, 90, 255))

    # ---- puppy colours ----
    fur = (244, 196, 128, 255)      # golden cream
    fur_dark = (214, 158, 92, 255)  # floppy ears
    fur_light = (255, 228, 178, 255)
    dark = (62, 44, 34, 255)
    pink = (255, 150, 168, 255)
    blush = (255, 143, 157, 160)

    # ---- tail (behind body, right side, overlapping body edge) ----
    d.ellipse(xy([640, 700, 780, 830]), fill=fur)
    d.ellipse(xy([700, 690, 790, 780]), fill=fur_light)

    # ---- body ----
    d.ellipse(xy([330, 640, 694, 940]), fill=fur)
    d.ellipse(xy([420, 700, 604, 900]), fill=fur_light)  # belly patch

    # ---- back paws ----
    d.ellipse(xy([330, 880, 440, 950]), fill=fur)
    d.ellipse(xy([584, 880, 694, 950]), fill=fur)

    # ---- front paws (big, in front) ----
    d.ellipse(xy([380, 830, 500, 930]), fill=fur_light)
    d.ellipse(xy([524, 830, 644, 930]), fill=fur_light)
    # toe lines
    for x in (420, 450):
        d.line(xy([x, 880, x, 925]), fill=fur_dark, width=sc(4))
    for x in (574, 604):
        d.line(xy([x, 880, x, 925]), fill=fur_dark, width=sc(4))

    # ---- floppy ears (behind head) ----
    # left ear
    d.ellipse(xy([238, 300, 400, 560]), fill=fur_dark)
    d.ellipse(xy([262, 330, 380, 520]), fill=(198, 140, 78, 255))
    # right ear
    d.ellipse(xy([624, 300, 786, 560]), fill=fur_dark)
    d.ellipse(xy([644, 330, 762, 520]), fill=(198, 140, 78, 255))

    # ---- head ----
    d.ellipse(xy([282, 240, 742, 700]), fill=fur)
    # forehead tuft: three soft lobes in fur colour
    d.ellipse(xy([448, 236, 508, 296]), fill=fur)
    d.ellipse(xy([492, 220, 552, 284]), fill=fur)
    d.ellipse(xy([528, 240, 580, 296]), fill=fur)

    # ---- eye patches (cute darker patches around eyes) ----
    d.ellipse(xy([352, 380, 480, 500]), fill=(232, 178, 110, 255))
    d.ellipse(xy([544, 380, 672, 500]), fill=(232, 178, 110, 255))

    # ---- eyes: huge, glossy, following the butterfly to the right ----
    for cx in (416, 608):
        d.ellipse(xy([cx - 52, 388, cx + 52, 492]), fill=dark)
        d.ellipse(xy([cx - 30 + 13, 400 + 7, cx + 30 + 13, 460 + 7]), fill=(40, 26, 20, 255))
        # big highlight
        d.ellipse(xy([cx - 34 + 13, 396 + 7, cx + 2 + 13, 432 + 7]), fill=(255, 255, 255, 255))
        # tiny second highlight
        d.ellipse(xy([cx + 14 + 13, 448 + 7, cx + 34 + 13, 468 + 7]), fill=(255, 255, 255, 220))
    # happy eye arcs above
    d.arc(xy([366, 372, 466, 440]), 200, 340, fill=dark, width=sc(6))
    d.arc(xy([558, 372, 658, 440]), 200, 340, fill=dark, width=sc(6))

    # ---- blush ----
    d.ellipse(xy([318, 540, 396, 586]), fill=blush)
    d.ellipse(xy([628, 540, 706, 586]), fill=blush)

    # ---- muzzle ----
    d.ellipse(xy([420, 520, 604, 640]), fill=fur_light)
    # nose
    d.ellipse(xy([478, 528, 546, 572]), fill=dark)
    d.ellipse(xy([490, 534, 514, 552]), fill=(255, 255, 255, 200))
    # mouth: two curves + tongue
    d.arc(xy([462, 560, 512, 620]), 10, 170, fill=dark, width=sc(6))
    d.arc(xy([512, 560, 562, 620]), 10, 170, fill=dark, width=sc(6))
    d.ellipse(xy([492, 596, 532, 648]), fill=pink)
    d.line(xy([512, 600, 512, 640]), fill=(214, 110, 128, 255), width=sc(4))

    # ---- red collar with bone tag ----
    d.arc(xy([360, 640, 664, 800]), 20, 160, fill=(226, 74, 74, 255), width=sc(26))
    # tag
    d.ellipse(xy([486, 736, 538, 788]), fill=(255, 205, 90, 255))
    d.ellipse(xy([496, 752, 528, 784]), fill=(255, 255, 255, 255))


    # ---- butterfly: the "moment" - it lands, the eyes follow ----
    def butterfly(cx, cy, s, wing, wing2):
        import math as _m
        for sgn in (-1, 1):
            pts = []
            for t in range(0, 361, 30):
                a = _m.radians(t)
                px = sgn * (s * 0.60 + s * 0.55 * _m.cos(a))
                py = -s * 0.30 + s * 0.40 * _m.sin(a) - abs(px) * 0.30
                pts.append((cx + px, cy + py))
            d.polygon(xy(pts), fill=wing)
            pts = []
            for t in range(0, 361, 30):
                a = _m.radians(t)
                px = sgn * (s * 0.48 + s * 0.38 * _m.cos(a))
                py = s * 0.30 + s * 0.28 * _m.sin(a) + abs(px) * 0.12
                pts.append((cx + px, cy + py))
            d.polygon(xy(pts), fill=wing2)
        d.ellipse(xy([cx - s * 0.10, cy - s * 0.40, cx + s * 0.10, cy + s * 0.46]), fill=dark)
        d.arc(xy([cx - s * 0.34, cy - s * 0.78, cx, cy - s * 0.30]), 290, 360, fill=dark, width=sc(3))
        d.arc(xy([cx, cy - s * 0.78, cx + s * 0.34, cy - s * 0.30]), 180, 250, fill=dark, width=sc(3))

    def sparkle(cx, cy, s, col):
        d.polygon(xy([(cx, cy - s), (cx + s * 0.22, cy - s * 0.22), (cx + s, cy),
                      (cx + s * 0.22, cy + s * 0.22), (cx, cy + s),
                      (cx - s * 0.22, cy + s * 0.22), (cx - s, cy),
                      (cx - s * 0.22, cy - s * 0.22)]), fill=col)

    butterfly(742, 618, 40, (255, 170, 90, 255), (255, 150, 168, 255))
    sparkle(676, 560, 12, (255, 255, 255, 230))
    sparkle(806, 566, 10, (255, 255, 255, 200))

    # ---- floating hearts ----
    def heart(cx, cy, s, col):
        d.ellipse(xy([cx - s, cy - s, cx, cy + s * 0.4]), fill=col)
        d.ellipse(xy([cx, cy - s, cx + s, cy + s * 0.4]), fill=col)
        d.polygon(xy([(cx - s, cy), (cx + s, cy), (cx, cy + s * 1.3)]), fill=col)

    heart(150, 420, 26, (255, 150, 168, 230))
    heart(880, 330, 22, (255, 150, 168, 230))
    heart(830, 540, 16, (255, 150, 168, 200))

    # ---- paw prints in the air ----
    def pawprint(cx, cy, s, col):
        d.ellipse(xy([cx - s * 0.45, cy - s * 0.3, cx + s * 0.45, cy + s * 0.5]), fill=col)
        for (ox, oy) in [(-0.55, -0.55), (-0.18, -0.75), (0.18, -0.75), (0.55, -0.55)]:
            d.ellipse(xy([cx + ox * s - s * 0.16, cy + oy * s - s * 0.16,
                          cx + ox * s + s * 0.16, cy + oy * s + s * 0.16]), fill=col)

    pawprint(120, 760, 34, (255, 255, 255, 140))
    pawprint(910, 760, 30, (255, 255, 255, 140))

    img = img.resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)

if __name__ == "__main__":
    main()
