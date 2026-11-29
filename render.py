#!/usr/bin/env python3
"""Render the news poster for Sunday 29 November 2026.

Draws a 1024x1024 newspaper-front-page style poster with PIL and writes
entry.png next to this script. All text was verified against Reuters, AP,
Ungated, Manila Times and RTM World reporting of 29 Nov 2026.
Run:  python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# --- palette ---
PAPER = (250, 247, 240)      # warm off-white
INK = (24, 24, 28)           # near-black text
NAVY = (20, 36, 61)          # masthead band
GOLD = (212, 175, 105)       # masthead accent
MUTED = (110, 108, 100)      # secondary text
RULE = (205, 200, 188)       # divider lines
RED = (178, 44, 38)
TEAL = (14, 116, 118)
SLATE = (52, 84, 138)
GREEN = (46, 125, 70)
PURPLE = (104, 74, 150)
STRIP_BG = (238, 233, 222)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 56)
F_KICKER = font("DejaVuSans-Bold.ttf", 25)
F_SUB = font("DejaVuSans.ttf", 23)
F_TAG = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 21)
F_ALSO_HEAD = font("DejaVuSans-Bold.ttf", 20)
F_ALSO = font("DejaVuSans.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 17)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_blast(d, cx, cy, r, color):
    """Starburst explosion glyph."""
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 255))


def draw_ballot(d, x0, y0, s, color):
    """Ballot box with a check mark."""
    d.rectangle([x0 + s * 0.16, y0 + s * 0.42, x0 + s * 0.84, y0 + s * 0.88],
                outline=color, width=6)
    d.line([x0 + s * 0.34, y0 + s * 0.42, x0 + s * 0.66, y0 + s * 0.42],
           fill=color, width=5)
    d.line([x0 + s * 0.28, y0 + s * 0.62, x0 + s * 0.44, y0 + s * 0.78,
            x0 + s * 0.74, y0 + s * 0.34], fill=color, width=7, joint="curve")


def draw_plane(d, x0, y0, s, color):
    """Jet aircraft glyph, nose to the right."""
    # fuselage: long triangle, nose right
    d.polygon([(x0 + s * 0.90, y0 + s * 0.44), (x0 + s * 0.10, y0 + s * 0.30),
               (x0 + s * 0.10, y0 + s * 0.58)], fill=color)
    # main wing sweeping back-down
    d.polygon([(x0 + s * 0.52, y0 + s * 0.48), (x0 + s * 0.30, y0 + s * 0.86),
               (x0 + s * 0.58, y0 + s * 0.54)], fill=color)
    # tail fin
    d.polygon([(x0 + s * 0.16, y0 + s * 0.36), (x0 + s * 0.10, y0 + s * 0.14),
               (x0 + s * 0.30, y0 + s * 0.34)], fill=color)


def draw_satellite(d, x0, y0, s, color):
    """Satellite glyph: body with two solar panels and a dish."""
    # solar panels
    d.rectangle([x0 + s * 0.08, y0 + s * 0.42, x0 + s * 0.36, y0 + s * 0.58],
                fill=color)
    d.rectangle([x0 + s * 0.64, y0 + s * 0.42, x0 + s * 0.92, y0 + s * 0.58],
                fill=color)
    # body
    d.rectangle([x0 + s * 0.40, y0 + s * 0.36, x0 + s * 0.60, y0 + s * 0.64],
                fill=color)
    # dish on top
    d.line([x0 + s * 0.50, y0 + s * 0.36, x0 + s * 0.50, y0 + s * 0.20],
           fill=color, width=4)
    d.ellipse([x0 + s * 0.42, y0 + s * 0.12, x0 + s * 0.58, y0 + s * 0.24],
              outline=color, width=4)


def draw_columns(d, x0, y0, s, color):
    """Parliament / government building glyph."""
    d.polygon([(x0 + s * 0.08, y0 + s * 0.38), (x0 + s * 0.50, y0 + s * 0.12),
               (x0 + s * 0.92, y0 + s * 0.38)], fill=color)
    d.rectangle([x0 + s * 0.10, y0 + s * 0.42, x0 + s * 0.90, y0 + s * 0.48],
                fill=color)
    for i, fx in enumerate((0.16, 0.38, 0.60, 0.80)):
        d.rectangle([x0 + s * fx, y0 + s * 0.52, x0 + s * (fx + 0.07),
                     y0 + s * 0.80], fill=color)
    d.rectangle([x0 + s * 0.08, y0 + s * 0.82, x0 + s * 0.92, y0 + s * 0.88],
                fill=color)


STORIES = [
    {
        "tag": "SPAIN",
        "color": SLATE,
        "icon": "ballot",
        "headline": "Spain votes in snap election",
        "body": "Spaniards vote in a snap election called by PM Pedro Sánchez; "
                "polls put the conservative People's Party ahead, likely "
                "needing far-right Vox to govern.",
    },
    {
        "tag": "AFGHANISTAN",
        "color": RED,
        "icon": "blast",
        "headline": "School blast toll rises to 10",
        "body": "The death toll from the blast beside a school in Asadabad, "
                "Kunar, rises to 10 killed and 110 wounded; officials blame "
                "a mining-explosives depot.",
    },
    {
        "tag": "MYANMAR",
        "color": TEAL,
        "icon": "plane",
        "headline": "Myanmar jets strike wedding",
        "body": "A military airstrike on a wedding in Moe Bye, Shan state, kills "
                "at least 21 people, including five children; at least 30 dead "
                "in three days of strikes.",
    },
    {
        "tag": "SPACE",
        "color": GREEN,
        "icon": "satellite",
        "headline": "FCC clears SpaceX AI satellite net",
        "body": "The FCC approves SpaceX's Starmind, a space-based AI data-centre "
                "network of up to one million satellites.",
    },
    {
        "tag": "ISRAEL",
        "color": PURPLE,
        "icon": "columns",
        "headline": "Netanyahu offers rotating premiership",
        "body": "Caretaker PM Netanyahu offers opposition leader Gadi Eisenkot the "
                "first term in a rotating unity government; coalition talks open, "
                "with a Dec 6 deadline.",
    },
]

ALSO = [
    ("TRUMP–PUTIN", "Trump says he urged Putin to halt military action in Europe."),
    ("LOS ANGELES", "Magnitude 5.0 quake off Manhattan Beach rattles LA; no major damage."),
    ("BLACK FRIDAY", "US online Black Friday sales hit a record $13.1bn, up 11%."),
    ("ARGENTINA", "Tribunal rejects Argentina's bid to halt Sea Lion oil drilling off the Falklands."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=GOLD)
    kicker = "T H E   W O R L D   I N   O N E   D A Y"
    kw = d.textlength(kicker, font=F_KICKER)
    d.text(((W - kw) / 2, 16), kicker, font=F_KICKER, fill=GOLD)
    date = "SUNDAY, 29 NOVEMBER 2026"
    dw = d.textlength(date, font=F_TITLE)
    d.text(((W - dw) / 2, 58), date, font=F_TITLE, fill=(255, 255, 255))

    sub = "Five stories that defined the day — from Madrid to Kunar to Tel Aviv"
    sw = d.textlength(sub, font=F_SUB)
    d.text(((W - sw) / 2, 164), sub, font=F_SUB, fill=MUTED)

    # --- story rows ---
    top, row_h = 200, 128
    for i, s in enumerate(STORIES):
        y = top + i * row_h
        # icon tile
        d.rounded_rectangle([28, y, 124, y + 96], radius=14, fill=s["color"])
        if s["icon"] == "blast":
            draw_blast(d, 76, y + 48, 34, (255, 255, 255))
        elif s["icon"] == "ballot":
            draw_ballot(d, 28, y, 96, (255, 255, 255))
        elif s["icon"] == "plane":
            draw_plane(d, 28, y, 96, (255, 255, 255))
        elif s["icon"] == "satellite":
            draw_satellite(d, 28, y, 96, (255, 255, 255))
        elif s["icon"] == "columns":
            draw_columns(d, 28, y, 96, (255, 255, 255))
        # tag + headline + body
        tx = 148
        d.text((tx, y - 2), s["tag"], font=F_TAG, fill=s["color"])
        d.text((tx, y + 22), s["headline"], font=F_HEAD, fill=INK)
        lines = wrap(d, s["body"], F_BODY, 1024 - tx - 28)
        for j, line in enumerate(lines[:2]):
            d.text((tx, y + 62 + j * 27), line, font=F_BODY, fill=(58, 56, 50))
        if i < len(STORIES) - 1:
            d.line([28, y + 112, W - 28, y + 112], fill=RULE, width=2)

    # --- also today strip ---
    ay = top + len(STORIES) * row_h + 6  # 846
    strip_h = 142
    d.rectangle([0, ay, W, ay + strip_h], fill=STRIP_BG)
    d.text((28, ay + 8), "ALSO TODAY", font=F_ALSO_HEAD, fill=INK)
    cell_w = (W - 56) // 2
    for i, (tag, text) in enumerate(ALSO):
        cx = 28 + (i % 2) * cell_w
        cy = ay + 34 + (i // 2) * 54
        prefix = tag + " — "
        pw = d.textlength(prefix, font=F_ALSO)
        # wrap body so the first line starts after the prefix, rest at cx
        words = text.split()
        lines, cur = [], ""
        first_w = cell_w - pw - 8
        for w in words:
            trial = (cur + " " + w).strip()
            limit = first_w if not lines else cell_w - 8
            if d.textlength(trial, font=F_ALSO) <= limit:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        d.text((cx, cy), prefix, font=F_ALSO, fill=INK)
        d.text((cx + pw, cy), lines[0], font=F_ALSO, fill=(58, 56, 50))
        if len(lines) > 1:
            d.text((cx, cy + 24), lines[1], font=F_ALSO, fill=(58, 56, 50))

    # --- footer ---
    foot = "Sources: Reuters · AP · Ungated · Manila Times · RTM World"
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, ay + strip_h + 8), foot, font=F_FOOT, fill=MUTED)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
