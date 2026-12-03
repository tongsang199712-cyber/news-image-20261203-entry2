#!/usr/bin/env python3
"""Render the news-image-20261203 entry: a one-page newspaper front page
summing up the world news of Thursday 3 December 2026.

Run:  python3 render.py [output-path]     (default: entry.png next to this file)
Deterministic: fixed fonts, fixed layout, no time / randomness / network.
All facts are as reported on 3 December 2026 (BBC, AFP, Reuters, AP).
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (18, 18, 18)
NAVY = (16, 42, 92)
NAVY2 = (24, 58, 122)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GOLD_LT = (226, 196, 90)
TEAL = (14, 110, 110)
GREEN = (34, 120, 34)
ORANGE = (214, 96, 0)
GREY = (105, 105, 105)
WHITE = (255, 255, 255)
CREAM = (252, 248, 238)
RULE = (190, 182, 164)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_MAST = font("DejaVuSans-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 27)
F_KICK = font("DejaVuSans-Bold.ttf", 20)
F_HEAD = font("DejaVuSerif-Bold.ttf", 46)
F_SUB = font("DejaVuSerif-Bold.ttf", 26)
F_BODY = font("DejaVuSerif.ttf", 21)
F_MINI_H = font("DejaVuSans-Bold.ttf", 19)
F_MINI_B = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 17)
F_COIN = font("DejaVuSerif-Bold.ttf", 64)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- icons -----
def icon_coin(d, x, y, s):
    """Gold coin with $ and dates, for the Buffett lead."""
    d.ellipse([x, y, x + s, y + s], fill=GOLD, outline=(150, 115, 20), width=4)
    d.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], outline=(150, 115, 20), width=2)
    d.text((x + s / 2 - d.textlength("$", font=F_COIN) / 2, y + s / 2 - 34),
           "$", font=F_COIN, fill=(90, 65, 0))


def icon_blast(d, x, y, s):
    """City skyline under an orange blast, for Kyiv."""
    bx, by = x, y + s * 0.45
    d.rectangle([bx, by, bx + s * 0.28, y + s], fill=NAVY)
    d.rectangle([bx + s * 0.36, by - s * 0.12, bx + s * 0.62, y + s], fill=NAVY2)
    d.rectangle([bx + s * 0.70, by + s * 0.08, bx + s, y + s], fill=NAVY)
    for wx in (0.05, 0.14, 0.42, 0.51, 0.76, 0.86):
        for wy in (0.55, 0.68, 0.81):
            d.rectangle([x + s * wx, y + s * wy, x + s * (wx + 0.06), y + s * (wy + 0.07)],
                        fill=GOLD_LT)
    cx, cy = x + s * 0.5, y + s * 0.22
    for ang, ln in ((0, 0.42), (45, 0.34), (90, 0.46), (135, 0.34),
                    (180, 0.42), (225, 0.34), (270, 0.46), (315, 0.34)):
        import math
        ex = cx + math.cos(math.radians(ang)) * s * ln
        ey = cy - math.sin(math.radians(ang)) * s * ln
        d.line([cx, cy, ex, ey], fill=ORANGE, width=7)
    d.ellipse([cx - s * 0.13, cy - s * 0.13, cx + s * 0.13, cy + s * 0.13],
              fill=RED)


def icon_flags(d, x, y, s):
    """Two crossed summit flags, for Beijing."""
    d.polygon([(x + s * 0.08, y + s * 0.10), (x + s * 0.42, y + s * 0.02),
               (x + s * 0.42, y + s * 0.34), (x + s * 0.08, y + s * 0.42)],
              fill=RED)
    d.polygon([(x + s * 0.58, y + s * 0.02), (x + s * 0.92, y + s * 0.10),
               (x + s * 0.92, y + s * 0.42), (x + s * 0.58, y + s * 0.34)],
              fill=NAVY)
    for px, py in ((0.16, 0.16), (0.24, 0.22), (0.68, 0.16), (0.76, 0.22)):
        d.ellipse([x + s * px - 3, y + s * py - 3, x + s * px + 3, y + s * py + 3],
                  fill=GOLD_LT)
    d.line([x + s * 0.10, y + s * 0.42, x + s * 0.34, y + s], fill=INK, width=4)
    d.line([x + s * 0.90, y + s * 0.42, x + s * 0.66, y + s], fill=INK, width=4)


def icon_ballot(d, x, y, s):
    """Ballot box with a tick, for Israel's coalition politics."""
    d.rectangle([x + s * 0.06, y + s * 0.38, x + s * 0.94, y + s * 0.92],
                fill=NAVY, outline=INK, width=2)
    d.rectangle([x, y + s * 0.28, x + s, y + s * 0.42], fill=NAVY2)
    d.rectangle([x + s * 0.38, y + s * 0.06, x + s * 0.62, y + s * 0.30],
                fill=WHITE, outline=INK, width=2)
    d.line([x + s * 0.22, y + s * 0.68, x + s * 0.44, y + s * 0.86], fill=RED, width=8)
    d.line([x + s * 0.44, y + s * 0.86, x + s * 0.82, y + s * 0.48], fill=RED, width=8)


def icon_tower(d, x, y, s):
    """Tower with falling debris, for Riyadh."""
    d.rectangle([x + s * 0.34, y + s * 0.18, x + s * 0.66, y + s], fill=NAVY)
    d.rectangle([x + s * 0.34, y + s * 0.18, x + s * 0.66, y + s * 0.30], fill=NAVY2)
    for wy in (0.36, 0.48, 0.60, 0.72, 0.84):
        d.rectangle([x + s * 0.42, y + s * wy, x + s * 0.58, y + s * (wy + 0.06)],
                    fill=GOLD_LT)
    d.polygon([(x + s * 0.72, y + s * 0.05), (x + s * 0.98, y + s * 0.28),
               (x + s * 0.72, y + s * 0.30)], fill=ORANGE)
    for px, py, r in ((0.14, 0.30, 5), (0.08, 0.55, 4), (0.20, 0.72, 5),
                      (0.86, 0.62, 4), (0.92, 0.85, 5)):
        d.ellipse([x + s * px - r, y + s * py - r, x + s * px + r, y + s * py + r],
                  fill=RED)


def icon_chip(d, x, y, s):
    """AI chip, for Nvidia."""
    d.rectangle([x + s * 0.20, y + s * 0.20, x + s * 0.80, y + s * 0.80],
                fill=(34, 139, 34), outline=INK, width=3)
    d.rectangle([x + s * 0.36, y + s * 0.36, x + s * 0.64, y + s * 0.64],
                fill=GOLD_LT, outline=INK, width=2)
    for i in range(3):
        t = 0.28 + i * 0.22
        d.line([x + s * t, y + s * 0.06, x + s * t, y + s * 0.20], fill=INK, width=4)
        d.line([x + s * t, y + s * 0.80, x + s * t, y + s * 0.94], fill=INK, width=4)
        d.line([x + s * 0.06, y + s * t, x + s * 0.20, y + s * t], fill=INK, width=4)
        d.line([x + s * 0.80, y + s * t, x + s * 0.94, y + s * t], fill=INK, width=4)


def icon_flag(d, x, y, s):
    """US flag with a diagonal bar, for the Iran-deal story."""
    for i in range(7):
        col = RED if i % 2 == 0 else WHITE
        d.rectangle([x + s * 0.06, y + s * (0.12 + i * 0.11),
                     x + s * 0.94, y + s * (0.12 + (i + 1) * 0.11)], fill=col)
    d.rectangle([x + s * 0.06, y + s * 0.12, x + s * 0.44, y + s * 0.45], fill=NAVY)
    for r in range(3):
        for c in range(4):
            d.ellipse([x + s * (0.11 + c * 0.08) - 2, y + s * (0.17 + r * 0.09) - 2,
                       x + s * (0.11 + c * 0.08) + 2, y + s * (0.17 + r * 0.09) + 2],
                      fill=WHITE)
    d.line([x + s * 0.06, y + s * 0.94, x + s * 0.94, y + s * 0.06], fill=INK, width=9)


# -------------------------------------------------------------- stories -----
LEAD = {
    "kicker": "OMAHA  ·  OBITUARY",
    "headline": "WARREN BUFFETT DIES AT 96",
    "body": ("The 'Oracle of Omaha', the world's most famous investor, has died "
             "aged 96. Tributes pour in for the man who built Berkshire Hathaway "
             "into one of the biggest companies on Earth."),
}

GRID = [
    {"kicker": "KYIV  ·  WAR", "color": RED, "icon": icon_blast,
     "headline": "24 KILLED AS RUSSIA HITS KYIV",
     "body": ("Russian strikes kill at least 24 across Ukraine and damage the "
              "German embassy in Kyiv.")},
    {"kicker": "BEIJING  ·  SUMMIT", "color": RED, "icon": icon_flags,
     "headline": "KIM MEETS XI IN BEIJING",
     "body": ("Kim Jong Un makes his first state visit to China, meeting Xi Jinping "
              "in Beijing as the two leaders pledge closer ties.")},
    {"kicker": "JERUSALEM  ·  POLITICS", "color": NAVY, "icon": icon_ballot,
     "headline": "EISENKOT NEARS TOP JOB",
     "body": ("Eisenkot seals coalition deals and moves closer to replacing "
              "Netanyahu as PM; troops demolish six settler outposts.")},
    {"kicker": "RIYADH  ·  MISSILE", "color": ORANGE, "icon": icon_tower,
     "headline": "HOUTHI DEBRIS HITS RIYADH TOWER",
     "body": ("Four people are hurt as debris from an intercepted Houthi missile "
              "strikes a tower in the Saudi capital.")},
    {"kicker": "WASHINGTON  ·  TECH", "color": GREEN, "icon": icon_chip,
     "headline": "NVIDIA CHIEF FACES SENATE",
     "body": ("Jensen Huang faces Congress over how Nvidia's AI chips reached "
              "China; his lawyer's testimony is questioned.")},
    {"kicker": "WASHINGTON  ·  FOREIGN POLICY", "color": TEAL, "icon": icon_flag,
     "headline": "TRUMP: NO IRAN DEAL",
     "body": ("Trump says the US is no longer seeking a deal with Iran, and clears "
              "Syria to receive American military aid.")},
]

ALSO = [
    ("SALESFORCE", "Shares tumble 11%."),
    ("LONDON", "Harry loses court bid."),
    ("DHAKA", "Hasina defers return."),
    ("NEW YORK", "Espinosa quits UN race."),
]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer frame
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=10)

    # ---- masthead ----
    d.rectangle([10, 10, W - 10, 128], fill=NAVY)
    draw_centered(d, W // 2, 24, "THE WORLD IN ONE DAY", F_MAST, WHITE)
    d.line([70, 96, W - 70, 96], fill=GOLD, width=3)
    draw_centered(d, W // 2, 102, "THURSDAY  3  DECEMBER  2026", F_DATE, GOLD_LT)

    # ---- lead story ----
    lx, ly, lw, lh = 22, 140, W - 44, 196
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CREAM, outline=RULE, width=2)
    d.rectangle([lx, ly, lx + 8, ly + lh], fill=RED)
    icon_coin(d, lx + 26, ly + 30, 104)
    draw_centered(d, lx + 78, ly + 142, "1930 – 2026", F_MINI_H, GREY)
    tx = lx + 158
    d.text((tx, ly + 12), LEAD["kicker"], font=F_KICK, fill=RED)
    d.text((tx, ly + 40), LEAD["headline"], font=F_HEAD, fill=INK)
    body = wrap(d, LEAD["body"], F_BODY, lw - 158 - 16)
    by = ly + 106
    for line in body[:3]:
        d.text((tx, by), line, font=F_BODY, fill=INK)
        by += 27

    # ---- 2 x 3 grid ----
    gx, gy = 22, 348
    cw, chh, gap = 480, 168, 20
    for i, s in enumerate(GRID):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (chh + 12)
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=WHITE, outline=RULE, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 28], fill=s["color"])
        d.text((cx + 10, cy + 3), s["kicker"], font=F_MINI_H, fill=WHITE)
        s["icon"](d, cx + 12, cy + 44, 96)
        hx = cx + 122
        hl = wrap(d, s["headline"], F_SUB, cw - 122 - 12)
        hy = cy + 38
        for line in hl[:2]:
            d.text((hx, hy), line, font=F_SUB, fill=INK)
            hy += 30
        bl = wrap(d, s["body"], F_MINI_B, cw - 122 - 12)
        by = hy + 2
        for line in bl[:3]:
            d.text((hx, by), line, font=F_MINI_B, fill=INK)
            by += 21

    # ---- also today ----
    ax, ay, aw, ahh = 22, 892, W - 44, 76
    d.rectangle([ax, ay, ax + aw, ay + ahh], fill=CREAM, outline=RULE, width=2)
    d.text((ax + 12, ay + 6), "ALSO TODAY", font=F_KICK, fill=NAVY)
    col_w = (aw - 24) // 4
    for i, (h, b) in enumerate(ALSO):
        x0 = ax + 12 + i * col_w
        d.text((x0, ay + 30), h, font=F_MINI_H, fill=RED)
        for j, line in enumerate(wrap(d, b, F_MINI_B, col_w - 12)[:2]):
            d.text((x0, ay + 50 + j * 20), line, font=F_MINI_B, fill=INK)

    # ---- footer ----
    draw_centered(d, W // 2, 978, "SOURCES: BBC · AP · REUTERS · AFP  —  3 DECEMBER 2026",
                  F_FOOT, GREY)

    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
