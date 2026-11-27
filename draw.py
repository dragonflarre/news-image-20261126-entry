#!/usr/bin/env python3
"""Draw the Daily Compass front page for Thursday 26 November 2026.

Fresh generator, written for this edition only. It paints a 1024x1024
newspaper page with PIL: masthead, one big lead story with a tariff bar
chart, four picture panels, and a strip of shorter items. Deterministic:
same input always yields the same bytes.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
CW = W - 2 * MARGIN  # content width

PAPER = (247, 243, 232)
INK = (20, 20, 20)
GREY = (90, 86, 76)
RED = (176, 30, 30)
NAVY = (27, 58, 92)
TEAL = (18, 110, 105)
GOLD = (198, 142, 26)
LIGHT = (232, 226, 210)
ORANGE = (214, 96, 20)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, word by word."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=1.28):
    """Draw wrapped paragraph, return y just below it."""
    size = fnt.size
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(size * leading)
    return y


def rule(draw, x, y, w, fill=INK, thick=2):
    draw.rectangle([x, y, x + w, y + thick - 1], fill=fill)


def flame(draw, cx, base, w, h, body=ORANGE, core=(255, 190, 60)):
    """A simple stylised flame: outer teardrop plus bright core."""
    draw.polygon(
        [(cx - w // 2, base), (cx - w // 4, base - h),
         (cx, base - h - h // 3), (cx + w // 5, base - h // 2),
         (cx + w // 2, base)],
        fill=body)
    draw.polygon(
        [(cx - w // 4, base), (cx - w // 8, base - h // 2),
         (cx + w // 8, base - h // 2), (cx + w // 4, base)],
        fill=core)


def balloon(draw, cx, cy, r, fill=RED):
    """A round parade balloon with a little basket underneath."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy - r // 3],
                 fill=(255, 255, 255))
    draw.line([cx - r // 2, cy + r // 2, cx - 14, cy + r + 26],
              fill=INK, width=3)
    draw.line([cx + r // 2, cy + r // 2, cx + 14, cy + r + 26],
              fill=INK, width=3)
    draw.rectangle([cx - 15, cy + r + 24, cx + 15, cy + r + 44],
                   outline=INK, width=3)


def refinery(draw, x, y, w, h):
    """Two distillation towers with pipes and a flame on top."""
    tower_w = w // 4
    for i, tx in enumerate((x + 6, x + w // 2 - 4)):
        top = y + 8 if i == 0 else y + 22
        draw.rectangle([tx, top, tx + tower_w, y + h], fill=NAVY)
        draw.rectangle([tx - 3, top - 10, tx + tower_w + 3, top],
                       fill=NAVY)
        for k in range(3):
            yy = top + 18 + k * 26
            draw.line([tx, yy, tx + tower_w, yy], fill=PAPER, width=2)
    draw.rectangle([x + w // 2 + 8, y + h - 26, x + w - 6, y + h],
                   fill=GREY)
    flame(draw, x + w // 2 + 6, y + h - 24, 26, 34)
    draw.line([x + 6, y + h, x + w - 6, y + h], fill=INK, width=3)


def building_crack(draw, x, y, w, h):
    """A plain block with a jagged crack and a burst star."""
    draw.rectangle([x + 8, y + 14, x + w - 8, y + h], fill=(120, 116, 104))
    for r in range(3):
        for c in range(3):
            draw.rectangle([x + 18 + c * 22, y + 26 + r * 26,
                            x + 34 + c * 22, y + 42 + r * 26],
                           fill=(240, 236, 224))
    pts = [(x + w // 2, y + 10), (x + w // 2 + 8, y + 34),
           (x + w // 2 + 26, y + 44), (x + w // 2 + 4, y + 58),
           (x + w // 2 - 2, y + 82), (x + w // 2 - 12, y + 52),
           (x + w // 2 - 28, y + 40), (x + w // 2 - 6, y + 30)]
    draw.polygon(pts, fill=RED)


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 18

    # ---- Masthead ----
    title = "THE DAILY COMPASS"
    tf = SERIF_B(58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, y), title, font=tf, fill=INK)
    y += 72
    sub = "THURSDAY, 26 NOVEMBER 2026  •  WORLD NEWS IN ONE PAGE"
    sf = SANS_B(19)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, y), sub, font=sf, fill=RED)
    y += 30
    rule(d, MARGIN, y, CW, thick=4)
    y += 8
    rule(d, MARGIN, y, CW, thick=1)
    y += 14

    # ---- Lead story ----
    lead_top = y
    kf = SANS_B(20)
    d.text((MARGIN, y), "TRADE WAR  •  WASHINGTON", font=kf, fill=RED)
    y += 30
    head = "U.S. PROPOSES SWEEPING TARIFFS ON 14 PARTNERS"
    hf = SANS_B(40)
    y = para(d, MARGIN, y, head, hf, 590, leading=1.12)
    y += 6
    deck = ("Section 301 plan sets duties of 15-40%. China at 20% under "
            "the truce - 40% if it fails. Not in force yet: public "
            "comment runs to Jan 5, hearing Jan 25.")
    y = para(d, MARGIN, y, deck, SANS(21), 590, fill=(40, 40, 40))
    y += 10
    d.text((MARGIN, y), "China and the EU protested at once.",
           font=SANS_B(19), fill=NAVY)

    # Lead motif: proposed-rate bar chart, right of the text.
    bx, by = 648, lead_top - 4
    bw, bh = W - MARGIN - bx, 236
    d.rectangle([bx, by, bx + bw, by + bh], outline=INK, width=2)
    d.rectangle([bx, by, bx + bw, by + 34], fill=NAVY)
    d.text((bx + 12, by + 6), "PROPOSED RATES", font=SANS_B(18),
           fill=(255, 255, 255))
    bars = [("CHINA", 20, "20% now, 40% if truce fails"),
            ("VIETNAM", 20, "20% with deal, 35% without"),
            ("INDIA", 17, "17% with deal, 25% without"),
            ("OTHERS", 15, "15-18% for 11 partners")]
    maxv = 40.0
    row_y = by + 48
    for name, val, note in bars:
        d.text((bx + 12, row_y), name, font=SANS_B(16), fill=INK)
        bar_x = bx + 108
        bar_w = int((bw - 130) * val / maxv)
        d.rectangle([bar_x, row_y + 2, bar_x + bar_w, row_y + 18],
                    fill=RED if name == "CHINA" else TEAL)
        d.text((bar_x + bar_w + 6, row_y), str(val) + "%",
               font=SANS_B(16), fill=INK)
        d.text((bx + 12, row_y + 22), note, font=SANS(14), fill=GREY)
        row_y += 46
    lead_bottom = max(y + 30, by + bh)
    y = lead_bottom + 12
    rule(d, MARGIN, y, CW, thick=3)
    y += 14

    # ---- Four panels, 2 x 2 ----
    panels = [
        ("CAIRO", "31 DEAD IN CAIRO TANKER FIRE",
         "Final toll confirmed Thursday; 27 vehicles burned in "
         "Wednesday's rush-hour blaze on the Ring Road.", "flame"),
        ("NEW YORK", "100TH MACY'S PARADE POSTPONED",
         "First weather delay in its history. The nor'easter pushes "
         "it to Saturday, 8:30 a.m.; power out for ~800,000 homes.",
         "balloon"),
        ("WAR IN UKRAINE", "RUSSIAN REFINING AT 20-YEAR LOW",
         "Ukrainian strikes disrupt 15 of 35 major refineries; a new "
         "hit set the Slavyansk plant ablaze Thursday.", "refinery"),
        ("GAZA", "9 KILLED IN GAZA OVERNIGHT",
         "Strike hits a Deir al-Balah flat; third straight night of "
         "attacks despite a year-old ceasefire.", "building"),
    ]
    gap = 16
    pw = (CW - gap) // 2
    ph = 168
    px, py = MARGIN, y
    for i, (kick, head, body, motif) in enumerate(panels):
        col, row = i % 2, i // 2
        x = MARGIN + col * (pw + gap)
        yy = py + row * (ph + gap)
        d.rectangle([x, yy, x + pw, yy + ph], outline=INK, width=2)
        ix, iy = x + 10, yy + 12
        if motif == "flame":
            d.rectangle([ix, iy, ix + 96, iy + 96], fill=(255, 226, 180))
            flame(d, ix + 48, iy + 88, 56, 62)
        elif motif == "balloon":
            d.rectangle([ix, iy, ix + 96, iy + 96], fill=(214, 232, 244))
            balloon(d, ix + 48, iy + 40, 30)
        elif motif == "refinery":
            d.rectangle([ix, iy, ix + 96, iy + 96], fill=(226, 230, 236))
            refinery(d, ix + 6, iy + 10, 84, 76)
        else:
            d.rectangle([ix, iy, ix + 96, iy + 96], fill=(232, 226, 210))
            building_crack(d, ix + 10, iy + 8, 76, 80)
        tx = x + 118
        d.text((tx, yy + 12), kick, font=SANS_B(15), fill=RED)
        ty = para(d, tx, yy + 34, head, SANS_B(23), pw - 130, leading=1.1)
        para(d, tx, ty + 4, body, SANS(17), pw - 130, fill=(40, 40, 40))
    y = py + 2 * ph + gap + 14
    rule(d, MARGIN, y, CW, thick=3)
    y += 12

    # ---- Also today strip ----
    d.text((MARGIN, y), "ALSO TODAY", font=SANS_B(19), fill=RED)
    y += 28
    items = [
        ("EBOLA", "12,021 cases, 5,904 dead in DR Congo - its deadliest "
         "outbreak yet."),
        ("BOGOR, INDONESIA", "Mine flood: 13 dead, 13 missing in an "
         "illegal gold pit."),
        ("CHINA", "Beijing sets a 2030 roadmap for 6G and satellite "
         "internet under its new five-year plan."),
        ("BRITAIN", "Net migration 77,000 - lowest since 1997 outside "
         "the Covid years, ONS reports."),
    ]
    col_w = (CW - gap) // 2
    for i, (kick, body) in enumerate(items):
        col, row = i % 2, i // 2
        x = MARGIN + col * (col_w + gap)
        yy = y + row * 52
        d.text((x, yy), kick + "  —  ", font=SANS_B(16), fill=NAVY)
        kw = d.textlength(kick + "  —  ", font=SANS_B(16))
        para(d, x + kw, yy, body, SANS(16), col_w - kw,
             fill=(40, 40, 40), leading=1.15)
    y = y + 2 * 52 + 8
    rule(d, MARGIN, y, CW, thick=1)
    y += 8
    foot = "The Daily Compass  •  26 November 2026  •  Sources: Reuters, NPR, BBC, ONS"
    ff = SANS(14)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, y), foot, font=ff, fill=GREY)
    y += 22
    print("final y:", y)
    return img


if __name__ == "__main__":
    page = draw_page()
    out = os.environ.get("OUT_PATH", "entry.png")
    page.save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")
