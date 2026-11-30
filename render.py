#!/usr/bin/env python3
"""Draw the one-day news poster for Sunday 29 November 2026.

Builds a 1024 by 1024 front-page-style poster with Pillow and saves it as
entry.png beside this file. Every headline and standfirst was checked
against same-day reporting from Reuters, AP, Ungated, Manila Times and
RTM World. Nothing here is random or fetched from anywhere: run it again
and the file comes out byte for byte the same.

Usage:  python3 render.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
POSTER_PATH = os.path.join(SCRIPT_FOLDER, "entry.png")

PAGE_W, PAGE_H = 1024, 1024

# --- colours used across the page ---
SHEET_TONE = (250, 247, 240)   # warm paper white
TEXT_DARK = (24, 24, 28)       # almost-black copy
BANNER_BLUE = (20, 36, 61)     # top masthead band
BANNER_GOLD = (212, 175, 105)  # masthead trim and motto
FADED_GREY = (110, 108, 100)   # secondary copy
DIVIDER_TONE = (205, 200, 188) # hairlines between stories
ALERT_RED = (178, 44, 38)
SEA_TEAL = (14, 116, 118)
STEEL_BLUE = (52, 84, 138)
LEAF_GREEN = (46, 125, 70)
PLUM = (104, 74, 150)
BAND_TONE = (238, 233, 222)

TYPEFACE_FOLDER = "/usr/share/fonts/truetype/dejavu"


def load_face(filename, size):
    return ImageFont.truetype(os.path.join(TYPEFACE_FOLDER, filename), size)


DATE_FACE = load_face("DejaVuSans-Bold.ttf", 56)
MOTTO_FACE = load_face("DejaVuSans-Bold.ttf", 25)
TAGLINE_FACE = load_face("DejaVuSans.ttf", 23)
LABEL_FACE = load_face("DejaVuSans-Bold.ttf", 19)
HEADLINE_FACE = load_face("DejaVuSans-Bold.ttf", 30)
BODY_FACE = load_face("DejaVuSans.ttf", 21)
EXTRA_HEAD_FACE = load_face("DejaVuSans-Bold.ttf", 20)
EXTRA_FACE = load_face("DejaVuSans.ttf", 19)
CREDIT_FACE = load_face("DejaVuSans.ttf", 17)


def fit_words(pen, phrase, face, limit_w):
    """Split a phrase into as few lines as fit inside limit_w, word by word."""
    tokens = phrase.split()
    rows, current = [], ""
    for token in tokens:
        candidate = (current + " " + token).strip()
        if pen.textlength(candidate, font=face) <= limit_w:
            current = candidate
        else:
            if current:
                rows.append(current)
            current = token
    if current:
        rows.append(current)
    return rows


def paint_burst(pen, center_x, center_y, radius, hue):
    """Sixteen-point starburst with a white disc in the middle."""
    import math
    corners = []
    for step in range(16):
        angle = math.pi * step / 8
        reach = radius if step % 2 == 0 else radius * 0.45
        corners.append((center_x + reach * math.cos(angle),
                        center_y + reach * math.sin(angle)))
    pen.polygon(corners, fill=hue)
    pen.ellipse([center_x - 12, center_y - 12, center_x + 12, center_y + 12],
                fill=(255, 255, 255))


def paint_ballot(pen, left, top, size, hue):
    """A ballot box with its slot and a tick."""
    pen.rectangle([left + size * 0.16, top + size * 0.42,
                   left + size * 0.84, top + size * 0.88],
                  outline=hue, width=6)
    pen.line([left + size * 0.34, top + size * 0.42,
              left + size * 0.66, top + size * 0.42],
             fill=hue, width=5)
    pen.line([left + size * 0.28, top + size * 0.62,
              left + size * 0.44, top + size * 0.78,
              left + size * 0.74, top + size * 0.34],
             fill=hue, width=7, joint="curve")


def paint_jet(pen, left, top, size, hue):
    """A jet in profile, nose pointing right, built from three triangles."""
    # long body triangle, nose to the right
    pen.polygon([(left + size * 0.90, top + size * 0.44),
                 (left + size * 0.10, top + size * 0.30),
                 (left + size * 0.10, top + size * 0.58)], fill=hue)
    # main wing sweeping down and back
    pen.polygon([(left + size * 0.52, top + size * 0.48),
                 (left + size * 0.30, top + size * 0.86),
                 (left + size * 0.58, top + size * 0.54)], fill=hue)
    # upright tail fin
    pen.polygon([(left + size * 0.16, top + size * 0.36),
                 (left + size * 0.10, top + size * 0.14),
                 (left + size * 0.30, top + size * 0.34)], fill=hue)


def paint_orbiter(pen, left, top, size, hue):
    """A satellite: two panels, a square body and a small dish on top."""
    # solar panels, left and right
    pen.rectangle([left + size * 0.08, top + size * 0.42,
                   left + size * 0.36, top + size * 0.58], fill=hue)
    pen.rectangle([left + size * 0.64, top + size * 0.42,
                   left + size * 0.92, top + size * 0.58], fill=hue)
    # central body
    pen.rectangle([left + size * 0.40, top + size * 0.36,
                   left + size * 0.60, top + size * 0.64], fill=hue)
    # mast and dish above the body
    pen.line([left + size * 0.50, top + size * 0.36,
              left + size * 0.50, top + size * 0.20],
             fill=hue, width=4)
    pen.ellipse([left + size * 0.42, top + size * 0.12,
                 left + size * 0.58, top + size * 0.24],
                outline=hue, width=4)


def paint_temple(pen, left, top, size, hue):
    """A classical parliament front: pediment, beam, columns and base."""
    pen.polygon([(left + size * 0.08, top + size * 0.38),
                 (left + size * 0.50, top + size * 0.12),
                 (left + size * 0.92, top + size * 0.38)], fill=hue)
    pen.rectangle([left + size * 0.10, top + size * 0.42,
                   left + size * 0.90, top + size * 0.48], fill=hue)
    for _n, col_x in enumerate((0.16, 0.38, 0.60, 0.80)):
        pen.rectangle([left + size * col_x, top + size * 0.52,
                       left + size * (col_x + 0.07), top + size * 0.80],
                      fill=hue)
    pen.rectangle([left + size * 0.08, top + size * 0.82,
                   left + size * 0.92, top + size * 0.88], fill=hue)


DAY_STORIES = [
    {
        "label": "SPAIN",
        "hue": STEEL_BLUE,
        "glyph": "ballot",
        "title": "Spain votes in snap election",
        "summary": "Spaniards vote in a snap election called by PM Pedro Sánchez; "
                   "polls put the conservative People's Party ahead, likely "
                   "needing far-right Vox to govern.",
    },
    {
        "label": "AFGHANISTAN",
        "hue": ALERT_RED,
        "glyph": "blast",
        "title": "School blast toll rises to 10",
        "summary": "The death toll from the blast beside a school in Asadabad, "
                   "Kunar, rises to 10 killed and 110 wounded; officials blame "
                   "a mining-explosives depot.",
    },
    {
        "label": "MYANMAR",
        "hue": SEA_TEAL,
        "glyph": "plane",
        "title": "Myanmar jets strike wedding",
        "summary": "A military airstrike on a wedding in Moe Bye, Shan state, kills "
                   "at least 21 people, including five children; at least 30 dead "
                   "in three days of strikes.",
    },
    {
        "label": "SPACE",
        "hue": LEAF_GREEN,
        "glyph": "satellite",
        "title": "FCC clears SpaceX AI satellite net",
        "summary": "The FCC approves SpaceX's Starmind, a space-based AI data-centre "
                   "network of up to one million satellites.",
    },
    {
        "label": "ISRAEL",
        "hue": PLUM,
        "glyph": "columns",
        "title": "Netanyahu offers rotating premiership",
        "summary": "Caretaker PM Netanyahu offers opposition leader Gadi Eisenkot the "
                   "first term in a rotating unity government; coalition talks open, "
                   "with a Dec 6 deadline.",
    },
]

MORE_TODAY = [
    ("TRUMP–PUTIN", "Trump says he urged Putin to halt military action in Europe."),
    ("LOS ANGELES", "Magnitude 5.0 quake off Manhattan Beach rattles LA; no major damage."),
    ("BLACK FRIDAY", "US online Black Friday sales hit a record $13.1bn, up 11%."),
    ("ARGENTINA", "Tribunal rejects Argentina's bid to halt Sea Lion oil drilling off the Falklands."),
]


def main():
    canvas = Image.new("RGB", (PAGE_W, PAGE_H), SHEET_TONE)
    pen = ImageDraw.Draw(canvas)

    # --- top masthead ---
    pen.rectangle([0, 0, PAGE_W, 148], fill=BANNER_BLUE)
    pen.rectangle([0, 148, PAGE_W, 152], fill=BANNER_GOLD)
    motto = "T H E   W O R L D   I N   O N E   D A Y"
    motto_w = pen.textlength(motto, font=MOTTO_FACE)
    pen.text(((PAGE_W - motto_w) / 2, 16), motto, font=MOTTO_FACE, fill=BANNER_GOLD)
    dateline = "SUNDAY, 29 NOVEMBER 2026"
    dateline_w = pen.textlength(dateline, font=DATE_FACE)
    pen.text(((PAGE_W - dateline_w) / 2, 58), dateline, font=DATE_FACE, fill=(255, 255, 255))

    tagline = "Five stories that defined the day — from Madrid to Kunar to Tel Aviv"
    tagline_w = pen.textlength(tagline, font=TAGLINE_FACE)
    pen.text(((PAGE_W - tagline_w) / 2, 164), tagline, font=TAGLINE_FACE, fill=FADED_GREY)

    # --- five story rows ---
    rows_top, row_height = 200, 128
    for idx, story in enumerate(DAY_STORIES):
        row_y = rows_top + idx * row_height
        # coloured tile holding the story glyph
        pen.rounded_rectangle([28, row_y, 124, row_y + 96], radius=14, fill=story["hue"])
        if story["glyph"] == "blast":
            paint_burst(pen, 76, row_y + 48, 34, (255, 255, 255))
        elif story["glyph"] == "ballot":
            paint_ballot(pen, 28, row_y, 96, (255, 255, 255))
        elif story["glyph"] == "plane":
            paint_jet(pen, 28, row_y, 96, (255, 255, 255))
        elif story["glyph"] == "satellite":
            paint_orbiter(pen, 28, row_y, 96, (255, 255, 255))
        elif story["glyph"] == "columns":
            paint_temple(pen, 28, row_y, 96, (255, 255, 255))
        # label, headline and up to two lines of summary
        text_x = 148
        pen.text((text_x, row_y - 2), story["label"], font=LABEL_FACE, fill=story["hue"])
        pen.text((text_x, row_y + 22), story["title"], font=HEADLINE_FACE, fill=TEXT_DARK)
        body_lines = fit_words(pen, story["summary"], BODY_FACE, 1024 - text_x - 28)
        for line_no, line_text in enumerate(body_lines[:2]):
            pen.text((text_x, row_y + 62 + line_no * 27), line_text, font=BODY_FACE, fill=(58, 56, 50))
        if idx < len(DAY_STORIES) - 1:
            pen.line([28, row_y + 112, PAGE_W - 28, row_y + 112], fill=DIVIDER_TONE, width=2)

    # --- also-today band ---
    band_y = rows_top + len(DAY_STORIES) * row_height + 6  # 846
    band_height = 142
    pen.rectangle([0, band_y, PAGE_W, band_y + band_height], fill=BAND_TONE)
    pen.text((28, band_y + 8), "ALSO TODAY", font=EXTRA_HEAD_FACE, fill=TEXT_DARK)
    cell_width = (PAGE_W - 56) // 2
    for idx, (label, blurb) in enumerate(MORE_TODAY):
        cell_x = 28 + (idx % 2) * cell_width
        cell_y = band_y + 34 + (idx // 2) * 54
        lead = label + " — "
        lead_w = pen.textlength(lead, font=EXTRA_FACE)
        # flow the blurb so line one sits after the lead and later lines start at the cell edge
        tokens = blurb.split()
        rows, current = [], ""
        first_limit = cell_width - lead_w - 8
        for token in tokens:
            candidate = (current + " " + token).strip()
            room = first_limit if not rows else cell_width - 8
            if pen.textlength(candidate, font=EXTRA_FACE) <= room:
                current = candidate
            else:
                rows.append(current)
                current = token
        if current:
            rows.append(current)
        pen.text((cell_x, cell_y), lead, font=EXTRA_FACE, fill=TEXT_DARK)
        pen.text((cell_x + lead_w, cell_y), rows[0], font=EXTRA_FACE, fill=(58, 56, 50))
        if len(rows) > 1:
            pen.text((cell_x, cell_y + 24), rows[1], font=EXTRA_FACE, fill=(58, 56, 50))

    # --- source credit along the bottom ---
    credits = "Sources: Reuters · AP · Ungated · Manila Times · RTM World"
    credits_w = pen.textlength(credits, font=CREDIT_FACE)
    pen.text(((PAGE_W - credits_w) / 2, band_y + band_height + 8), credits, font=CREDIT_FACE, fill=FADED_GREY)

    canvas.save(POSTER_PATH, "PNG", optimize=True)
    print("wrote", POSTER_PATH, canvas.size, os.path.getsize(POSTER_PATH), "bytes")


if __name__ == "__main__":
    main()
