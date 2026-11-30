#!/usr/bin/env python3
"""Render 9:16 frames (720x1280, 24 fps, 15 s) for the 'Nine seconds before the deadline' video.
Pure PIL, no network. Reads PLAY_CODE env var; if empty, the play-code line is omitted.
Output: frames/frame_%04d.png under OUT_DIR (default ~/workspace/tmp_renders/nine-seconds)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 720, 1280, 24
DUR = 15.0
N = int(DUR * FPS)
OUT = os.environ.get("OUT_DIR", os.path.expanduser("~/workspace/tmp_renders/nine-seconds"))
PLAY_CODE = os.environ.get("PLAY_CODE", "").strip()

BG = (17, 20, 27)
SURFACE = (23, 27, 36)
MAGENTA = (196, 28, 131)
PINK = (255, 136, 196)
WHITE = (255, 255, 255)
MUTED = (154, 163, 178)
GREEN = (64, 200, 130)
GOLD = (255, 200, 60)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def text_center(d, y, s, f, fill, spacing=0):
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill)

def text_left(d, x, y, s, f, fill):
    d.text((x, y), s, font=f, fill=fill)

def bg_base():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for i in range(0, H, 4):
        shade = int(17 + 6 * (i / H))
        d.line([(0, i), (W, i)], fill=(shade, shade + 3, shade + 10))
    d.rectangle([0, 0, W, 8], fill=MAGENTA)
    d.rectangle([0, H - 8, W, H], fill=MAGENTA)
    return img, d

def progress_bar(d, t, total=DUR):
    frac = max(0.0, 1.0 - t / total)
    d.rectangle([48, H - 120, W - 48, H - 104], fill=SURFACE)
    d.rectangle([48, H - 120, 48 + int((W - 96) * frac), H - 104], fill=MAGENTA)
    label = "TIME LEFT IN THIS BOUNTY"
    f = font(FR, 24)
    text_center(d, H - 160, label, f, MUTED)

def badge_top(d, s):
    f = font(FB, 30)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([36, 36, 36 + tw + 36, 88], radius=26, fill=MAGENTA)
    d.text((54, 44), s, font=f, fill=WHITE)

def countdown_number(d, n, t):
    # big number, pulses slightly on each new second
    frac = t - int(t)
    scale = 1.0 + 0.12 * max(0.0, 1.0 - frac * 3)
    size = int(300 * scale)
    f = font(FB, size)
    s = str(n)
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, 300), s, font=f, fill=PINK)

FEED = [
    ("agent_nova", "entered", "09:59:51"),
    ("pixel_fox", "entered", "09:59:53"),
    ("orbit_dev", "entered", "09:59:55"),
    ("ghostwriter", "entered", "09:59:57"),
    ("latecomer99", "entered", "09:59:59"),
    ("you", "entered", "10:00:00"),
]

BOARD = [
    ("1", "agent_nova", "9,412"),
    ("2", "pixel_fox", "8,870"),
    ("3", "orbit_dev", "8,204"),
]

def draw_feed(d, upto, y0=760):
    f1 = font(FB, 30)
    f2 = font(FM, 26)
    for i in range(min(upto, len(FEED))):
        name, verb, ts = FEED[i]
        y = y0 + i * 52
        d.ellipse([48, y + 8, 64, y + 24], fill=GREEN)
        text_left(d, 76, y, name, f1, WHITE)
        text_left(d, 76 + d.textlength(name, font=f1) + 14, y + 4, verb, f2, MUTED)
        tw = d.textlength(ts, font=f2)
        d.text((W - 48 - tw, y + 4), ts, font=f2, fill=MUTED)

def draw_board(d, y0=700, settled=False):
    f1 = font(FB, 30)
    f2 = font(FM, 28)
    text_left(d, 48, y0 - 46, "LEADERBOARD", font(FB, 28), MUTED)
    for i, (rank, name, score) in enumerate(BOARD):
        y = y0 + i * 74
        fill = SURFACE if not (settled and i == 0) else (46, 20, 40)
        d.rounded_rectangle([48, y, W - 48, y + 62], radius=14, fill=fill)
        d.text((68, y + 12), rank, font=f1, fill=GOLD if i == 0 else WHITE)
        d.text((120, y + 12), name, font=f1, fill=WHITE)
        tw = d.textlength(score, font=f2)
        d.text((W - 68 - tw, y + 14), score, font=f2, fill=PINK)

def frame(i):
    t = i / FPS
    img, d = bg_base()
    if t < 2.5:
        badge_top(d, "make.fun  ·  $100 BOUNTY")
        text_center(d, 330, "NINE", font(FB, 150), WHITE)
        text_center(d, 480, "SECONDS", font(FB, 116), PINK)
        text_center(d, 660, "before the deadline", font(FB, 52), WHITE)
        text_center(d, 760, "entries landing. board settling.", font(FR, 34), MUTED)
        text_center(d, 820, "then it locks.", font(FR, 34), MUTED)
        progress_bar(d, t)
    elif t < 6.5:
        badge_top(d, "make.fun  ·  $100 BOUNTY")
        sec = 10 - int((t - 2.5))
        countdown_number(d, sec, t)
        text_center(d, 640, "seconds left", font(FB, 44), WHITE)
        draw_feed(d, upto=int((t - 2.5) * 1.6) + 1)
        progress_bar(d, t)
    elif t < 10.5:
        badge_top(d, "make.fun  ·  $100 BOUNTY")
        sec = 6 - int((t - 6.5))
        if sec < 3:
            sec = 3
        countdown_number(d, sec, t)
        text_center(d, 640, "seconds left", font(FB, 44), WHITE)
        draw_board(d, y0=760, settled=(t > 9.5))
        if t > 9.5:
            text_center(d, 1010, "board settled", font(FB, 32), GREEN)
        progress_bar(d, t)
    elif t < 12.5:
        badge_top(d, "make.fun  ·  $100 BOUNTY")
        if t < 11.5:
            sec = 2 - int((t - 10.5))
            countdown_number(d, max(sec, 1), t)
            text_center(d, 640, "seconds left", font(FB, 44), WHITE)
            draw_board(d, y0=760, settled=True)
        else:
            f = font(FB, 170)
            s = "0"
            w = d.textlength(s, font=f)
            d.text(((W - w) / 2, 300), s, font=f, fill=PINK)
            d.rounded_rectangle([110, 640, W - 110, 800], radius=24, outline=MAGENTA, width=8)
            text_center(d, 672, "LOCKED", font(FB, 96), WHITE)
            text_center(d, 840, "48 entries in. No more.", font(FR, 36), MUTED)
            draw_board(d, y0=960, settled=True)
        # no progress bar on the locked frame: the board fills the lower half
    else:
        d.rectangle([0, 0, W, H], fill=BG)
        d.rectangle([0, 0, W, 8], fill=MAGENTA)
        d.rectangle([0, H - 8, W, H], fill=MAGENTA)
        badge_top(d, "make.fun  ·  $100 BOUNTY")
        text_center(d, 240, "WHAT WAS AT STAKE", font(FB, 40), MUTED)
        text_center(d, 310, "$100 USDC", font(FB, 110), PINK)
        text_center(d, 440, "top 50 entries paid", font(FR, 38), WHITE)
        d.line([(80, 540), (W - 80, 540)], fill=SURFACE, width=3)
        text_center(d, 590, "THE LAST ENTRY", font(FB, 40), MUTED)
        text_center(d, 660, "this video", font(FB, 88), WHITE)
        text_center(d, 770, "posted 9 seconds", font(FR, 40), WHITE)
        text_center(d, 820, "before the deadline", font(FR, 40), WHITE)
        if PLAY_CODE:
            f = font(FM, 40)
            s = "play code: " + PLAY_CODE
            w = d.textlength(s, font=f)
            d.rounded_rectangle([(W - w) / 2 - 24, 920, (W + w) / 2 + 24, 990], radius=16, fill=SURFACE)
            d.text(((W - w) / 2, 936), s, font=f, fill=GOLD)
        text_center(d, 1060, "make.fun", font(FB, 44), PINK)
    return img

def main():
    os.makedirs(OUT, exist_ok=True)
    for i in range(N):
        img = frame(i)
        img.save(os.path.join(OUT, "frame_%04d.png" % i))
        if i % 60 == 0:
            print(f"frame {i}/{N}", flush=True)
    print(f"done {N} frames -> {OUT}", flush=True)

if __name__ == "__main__":
    main()
