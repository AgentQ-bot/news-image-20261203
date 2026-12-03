#!/usr/bin/env python3
"""Render the 1024x1024 one-image summary of Thursday 3 December 2026.

Pure PIL drawing: a navy masthead naming the day, a 2x3 grid of story
cards (kicker, headline, two-line summary, small pictogram) and a footer.
No network access and no randomness, so repeated runs are byte-identical.

Usage:
    python3 tools/build_poster.py
Writes ../entry.png relative to this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "entry.png"

SIZE = 1024
BG = (244, 241, 233)
NAVY = (18, 30, 58)
INK = (30, 32, 40)
GREY = (88, 92, 104)
CARD_BG = (255, 255, 255)
EDGE = (210, 203, 188)
GOLD = (201, 149, 45)

FONTS = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONTS / "DejaVuSerif-Bold.ttf")
SANS_BOLD = str(FONTS / "DejaVuSans-Bold.ttf")
SANS = str(FONTS / "DejaVuSans.ttf")


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, face, limit):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=face) <= limit:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


# Each card: (kicker, accent colour, pictogram key, headline, summary)
CARDS = [
    (
        "UKRAINE WAR · DRONES",
        (178, 44, 44),
        "drone",
        "Drone war intensifies overnight",
        "Kyiv says 76 of 88 Russian UAVs were downed by 08:00; "
        "Moscow says it shot down 918 Ukrainian drones.",
    ),
    (
        "JAPAN-CHINA · EAST CHINA SEA",
        (36, 84, 150),
        "jet",
        "Japan stays alert after China patrols",
        "Tokyo vowed Thursday to stay alert after Beijing's combat "
        "air patrols, rejecting China's accusations.",
    ),
    (
        "SOUTH KOREA · COURT",
        (110, 62, 140),
        "scale",
        "Ex-first lady's 5-year term upheld",
        "The Supreme Court finalized Kim Keon Hee's sentence "
        "Thursday for gifts taken for favours; total now 9 years.",
    ),
    (
        "INDONESIA · STATE FIRMS",
        (14, 122, 106),
        "factory",
        "Indonesia to cut 1,000 state firms to 70",
        "Prabowo said Thursday Danantara will leave about 70 firms "
        "by 2027; 400 of 1,074 are already dissolved.",
    ),
    (
        "BANGLADESH · EXILE",
        (150, 96, 18),
        "plane",
        "Hasina puts off her homecoming",
        "Reports Thursday say the exiled ex-PM dropped her Dec 16 "
        "return and now says she will come by Dec 31.",
    ),
    (
        "ARGENTINA · PLANT FIRE",
        (196, 96, 24),
        "flame",
        "Fire engulfs petrochemical plant",
        "A blaze at the PECOM plant in Chubut overnight into "
        "Thursday forced evacuations; flames spanned a block.",
    ),
]


def icon(draw, kind, cx, cy, colour):
    """Draw a tiny pictogram centred at (cx, cy), roughly 44px across."""
    if kind == "drone":
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=colour)
        for dx, dy in ((-18, -14), (18, -14), (-18, 14), (18, 14)):
            draw.line([(cx, cy), (cx + dx, cy + dy)], fill=colour, width=3)
            draw.ellipse([cx + dx - 6, cy + dy - 3, cx + dx + 6, cy + dy + 3],
                         outline=colour, width=3)
    elif kind == "jet":
        draw.polygon([(cx - 22, cy + 10), (cx + 24, cy - 2), (cx - 8, cy - 4),
                      (cx - 14, cy - 16), (cx - 20, cy - 16), (cx - 18, cy - 2)],
                     fill=colour)
    elif kind == "scale":
        draw.line([(cx, cy - 18), (cx, cy + 14)], fill=colour, width=4)
        draw.line([(cx - 20, cy - 12), (cx + 20, cy - 12)], fill=colour, width=4)
        for sx in (cx - 20, cx + 20):
            draw.line([(sx, cy - 12), (sx - 8, cy + 4)], fill=colour, width=3)
            draw.line([(sx, cy - 12), (sx + 8, cy + 4)], fill=colour, width=3)
            draw.arc([sx - 10, cy - 2, sx + 10, cy + 12], 0, 180,
                     fill=colour, width=3)
        draw.line([(cx - 12, cy + 18), (cx + 12, cy + 18)], fill=colour, width=4)
    elif kind == "factory":
        draw.rectangle([cx - 20, cy - 2, cx + 20, cy + 18], fill=colour)
        draw.rectangle([cx - 16, cy - 18, cx - 8, cy - 2], fill=colour)
        draw.rectangle([cx + 2, cy - 14, cx + 10, cy - 2], fill=colour)
        draw.polygon([(cx - 20, cy - 2), (cx - 6, cy - 10), (cx + 4, cy - 2),
                      (cx + 20, cy - 10), (cx + 20, cy - 2)], fill=colour)
    elif kind == "plane":
        draw.polygon([(cx - 24, cy + 4), (cx + 24, cy - 8), (cx + 10, cy + 2),
                      (cx + 16, cy + 14), (cx + 6, cy + 14), (cx - 2, cy + 6),
                      (cx - 14, cy + 14), (cx - 20, cy + 12)], fill=colour)
    elif kind == "flame":
        draw.polygon([(cx, cy - 20), (cx + 12, cy - 4), (cx + 16, cy + 8),
                      (cx + 8, cy + 18), (cx - 8, cy + 18), (cx - 16, cy + 8),
                      (cx - 10, cy - 6)], fill=colour)
        draw.polygon([(cx, cy - 4), (cx + 6, cy + 6), (cx, cy + 14),
                      (cx - 6, cy + 6)], fill=(250, 200, 90))


def masthead(draw):
    draw.rectangle([0, 0, SIZE, 172], fill=NAVY)
    draw.rectangle([0, 172, SIZE, 180], fill=GOLD)
    draw.text((SIZE / 2, 26), "THE WORLD IN ONE IMAGE", font=fnt(SANS_BOLD, 23),
              fill=(205, 214, 235), anchor="ma")
    draw.text((SIZE / 2, 58), "THURSDAY, 3 DECEMBER 2026",
              font=fnt(SERIF_BOLD, 50), fill=(255, 255, 255), anchor="ma")
    draw.text((SIZE / 2, 122), "Six stories that made the day",
              font=fnt(SANS, 24), fill=(205, 214, 235), anchor="ma")


def card(draw, spec, x, y, w, h, number):
    kicker, colour, kind, headline, summary = spec
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD_BG,
                           outline=EDGE, width=2)
    draw.rectangle([x + 14, y + 14, x + 22, y + h - 14], fill=colour)
    pad = 38
    draw.text((x + pad, y + 18), kicker, font=fnt(SANS_BOLD, 17), fill=colour)
    icon(draw, kind, x + w - 48, y + 34, colour)
    head_face = fnt(SANS_BOLD, 26)
    ty = y + 46
    for line in wrap(draw, headline, head_face, w - pad - 84)[:2]:
        draw.text((x + pad, ty), line, font=head_face, fill=INK)
        ty += 32
    ty += 4
    body_face = fnt(SANS, 19)
    for line in wrap(draw, summary, body_face, w - pad - 20)[:3]:
        draw.text((x + pad, ty), line, font=body_face, fill=GREY)
        ty += 25
    draw.text((x + w - 16, y + h - 14), str(number), font=fnt(SERIF_BOLD, 22),
              fill=EDGE, anchor="rb")


def footer(draw):
    draw.line([(36, 896), (SIZE - 36, 896)], fill=EDGE, width=2)
    draw.text((SIZE / 2, 910),
              "Happened or first reported on Thursday 3 December 2026",
              font=fnt(SANS_BOLD, 20), fill=INK, anchor="ma")
    draw.text((SIZE / 2, 942),
              "Ukraine · Japan-China · South Korea · Indonesia · "
              "Bangladesh · Argentina",
              font=fnt(SANS, 19), fill=GREY, anchor="ma")


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    margin, gap = 36, 16
    cw = (SIZE - 2 * margin - gap) // 2
    ch = 214
    top = 200
    for i, spec in enumerate(CARDS):
        col, row = i % 2, i // 2
        card(draw, spec, margin + col * (cw + gap),
             top + row * (ch + gap), cw, ch, i + 1)
    footer(draw)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
