#!/usr/bin/env python3
"""Fallback referral end card, drawn in code (used only if the official make.fun
press-kit card cannot be downloaded). 9:16, 720x1280, 24 fps, 3 s.
Magenta ground, make.fun wordmark, 'Use my referral code', white field with
referral code jy3a6hm3, 'next contest opens soon' line."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 720, 1280, 24
N = 3 * FPS
OUT = os.environ.get("OUT_DIR", os.path.expanduser("~/workspace/tmp_renders/nine-seconds-endcard"))
CODE = "jy3a6hm3"
MAGENTA = (196, 28, 131)
WHITE = (255, 255, 255)
INK = (25, 20, 25)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(p, s):
    return ImageFont.truetype(p, s)

def center(d, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill)

def main():
    os.makedirs(OUT, exist_ok=True)
    for i in range(N):
        t = i / FPS
        # field rises into place over the first 1.43 s, then holds
        rise = min(1.0, t / 1.43)
        ease = 1 - (1 - rise) ** 3
        field_y = 820 - int((1 - ease) * 120)
        img = Image.new("RGB", (W, H), MAGENTA)
        d = ImageDraw.Draw(img)
        # ghost mark: simple white disc with two eyes, standing in for the mark
        d.ellipse([300, 300, 420, 420], fill=WHITE)
        d.ellipse([330, 340, 352, 362], fill=INK)
        d.ellipse([368, 340, 390, 362], fill=INK)
        d.ellipse([348, 380, 372, 396], fill=MAGENTA)
        center(d, 470, "make.fun", font(FB, 110), WHITE)
        center(d, 620, "Use my referral code", font(FB, 44), WHITE)
        # white field with the code
        d.rounded_rectangle([90, field_y, W - 90, field_y + 130], radius=18, fill=WHITE)
        f = font(FM, 62)
        w = d.textlength(CODE, font=f)
        d.text(((W - w) / 2, field_y + 34), CODE, font=f, fill=INK)
        center(d, field_y + 180, "next contest opens soon", font(FR, 36), WHITE)
        center(d, 1120, "make.fun/r/jy3a6hm3", font(FM, 30), WHITE)
        img.save(os.path.join(OUT, "card_%04d.png" % i))
    print(f"done {N} frames -> {OUT}", flush=True)

if __name__ == "__main__":
    main()
