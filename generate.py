#!/usr/bin/env python3
"""Draw the front page for Thursday 26 November 2026 (news-image-20261126).

A broadsheet-style front page rendered with Pillow: masthead, lead story
on the new US tariffs, a tariff bar chart, a Bitcoin rebound chart, and
panels for the Macy's parade postponement, Gaza, and Kyiv, plus a ticker
of the day's other stories. Every fact was verified against reporting
from 26 November 2026 (Reuters, CNN, AP, CoinDesk, UN News).
Deterministic: no network, no randomness, same bytes on every run.
Run:  python3 generate.py   (writes entry.png beside this file)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (17, 17, 17)
RED = (163, 22, 33)
GRAY = (85, 85, 85)
LIGHT = (255, 253, 246)
DARK = (22, 22, 22)
GREEN = (26, 127, 55)
BLUE = (31, 78, 121)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to the given pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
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


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hbar_panel(draw, x, y, w, h, title, rows):
    """A panel with a title and horizontal bars: rows of (label, value)."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=LIGHT)
    draw.text((x + 16, y + 12), title, font=font(SANS_B, 21), fill=INK)
    draw.line([(x + 16, y + 44), (x + w - 16, y + 44)], fill=INK, width=1)
    top = y + 56
    row_h = 23
    max_v = max(v for _, v in rows)
    bar_x = x + 128
    bar_max = w - 128 - 62
    for i, (label, value) in enumerate(rows):
        ry = top + i * row_h
        draw.text((x + 16, ry), label, font=font(SANS, 19), fill=INK)
        bw = int(bar_max * value / max_v)
        color = RED if value >= 20 else (102, 102, 102)
        draw.rectangle([bar_x, ry + 2, bar_x + bw, ry + 18], fill=color)
        draw.text((bar_x + bw + 8, ry), str(value) + "%",
                  font=font(SANS_B, 19), fill=INK)


def btc_panel(draw, x, y, w, h):
    """Bitcoin panel: price, change, and a line chart of the day."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=LIGHT)
    draw.text((x + 16, y + 12), "BITCOIN REBOUNDS", font=font(SANS_B, 21), fill=INK)
    draw.line([(x + 16, y + 44), (x + w - 16, y + 44)], fill=INK, width=1)
    draw.text((x + 16, y + 54), "$60,877", font=font(SERIF, 46), fill=INK)
    draw.text((x + 200, y + 72), "+3.2% in 24 hours", font=font(SANS_B, 20), fill=GREEN)
    # Chart area
    cx0, cx1 = x + 46, x + w - 18
    cy0, cy1 = y + 118, y + h - 36
    lo, hi = 57000.0, 62000.0
    # Gridlines at 58k / 60k / 62k
    for gv in (58000, 60000, 62000):
        gy = cy1 - (gv - lo) / (hi - lo) * (cy1 - cy0)
        draw.line([(cx0, gy), (cx1, gy)], fill=(210, 205, 190), width=1)
        draw.text((x + 8, gy - 9), str(gv // 1000) + "k",
                  font=font(SANS, 13), fill=GRAY)
    # The day: Wed close 60,458 -> low 57,300 -> 59,800 -> high 61,622 -> 60,877
    pts = [(0.00, 60458), (0.22, 57300), (0.48, 59800),
           (0.74, 61622), (1.00, 60877)]
    xy = []
    for fx, price in pts:
        px = cx0 + fx * (cx1 - cx0)
        py = cy1 - (price - lo) / (hi - lo) * (cy1 - cy0)
        xy.append((px, py))
    draw.line(xy, fill=BLUE, width=4, joint="curve")
    # Low and high markers
    draw.ellipse([xy[1][0] - 6, xy[1][1] - 6, xy[1][0] + 6, xy[1][1] + 6],
                 fill=RED)
    draw.text((xy[1][0] - 8, xy[1][1] + 8), "LOW $57,300",
              font=font(SANS_B, 14), fill=RED)
    draw.ellipse([xy[3][0] - 6, xy[3][1] - 6, xy[3][0] + 6, xy[3][1] + 6],
                 fill=GREEN)
    # Label sits in the clear band above the chart, right-aligned.
    draw.text((cx1 - 104, y + 98), "HIGH $61,622",
              font=font(SANS_B, 14), fill=GREEN)


def balloon(draw, cx, top):
    """A small parade balloon with ropes and a basket."""
    draw.ellipse([cx - 28, top, cx + 28, top + 42], fill=RED,
                 outline=(120, 10, 20), width=2)
    draw.arc([cx - 28, top, cx + 28, top + 42], 200, 340,
             fill=(120, 10, 20), width=2)
    draw.line([(cx - 16, top + 36), (cx - 8, top + 54)], fill=INK, width=2)
    draw.line([(cx + 16, top + 36), (cx + 8, top + 54)], fill=INK, width=2)
    draw.line([(cx, top + 42), (cx, top + 54)], fill=INK, width=2)
    draw.rectangle([cx - 10, top + 54, cx + 10, top + 68],
                   fill=(150, 105, 40), outline=INK, width=1)


def story_panel(draw, x, y, w, h, kicker, headline, deck, art=None):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=LIGHT)
    pad = 16
    cy = y + 12
    if art == "balloon":
        # The balloon is the panel's identifier, so no kicker line:
        # it buys the deck the room it needs.
        balloon(draw, x + w // 2, y + 8)
        cy = y + 84
    else:
        draw.text((x + pad, cy), kicker, font=font(SANS_B, 18), fill=RED)
        cy += 26
    lines = wrap(draw, headline, font(SERIF, 27), w - 2 * pad)
    cy = draw_lines(draw, lines, font(SERIF, 27), x + pad, cy, INK, 32)
    cy += 4
    dlines = wrap(draw, deck, font(SANS, 18), w - 2 * pad)
    draw_lines(draw, dlines, font(SANS, 18), x + pad, cy, GRAY, 23)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34
    CW = W - 2 * M

    # Masthead
    d.line([(M, 26), (W - M, 26)], fill=INK, width=2)
    mast = "THE WORLD TODAY"
    mf = font(SERIF, 86)
    d.text(((W - d.textlength(mast, font=mf)) / 2, 34), mast,
           font=mf, fill=INK)
    d.text((M, 132), "THURSDAY, NOVEMBER 26, 2026",
           font=font(SANS_B, 22), fill=INK)
    right = "THANKSGIVING DAY"
    d.text((W - M - d.textlength(right, font=font(SANS_B, 22)), 132),
           right, font=font(SANS_B, 22), fill=RED)
    d.line([(M, 162), (W - M, 162)], fill=INK, width=2)
    d.line([(M, 168), (W - M, 168)], fill=INK, width=5)

    # Lead story: tariffs
    d.text((M, 186), "TRADE WAR  —  WASHINGTON", font=font(SANS_B, 23), fill=RED)
    head = "Trump unveils new tariffs on 14 trading partners"
    hf = font(SERIF, 56)
    lines = wrap(d, head, hf, CW)
    y = draw_lines(d, lines, hf, M, 214, INK, 62)
    deck = ("China 20%, India 25%, Vietnam 35%; EU, Japan and South Korea "
            "15% — targeting factory overcapacity. Hearing set for Jan. 25.")
    y = draw_lines(d, wrap(d, deck, font(SANS, 25), CW), font(SANS, 25),
                   M, y + 8, INK, 32)
    d.line([(M, 424), (W - M, 424)], fill=INK, width=2)

    # Row B: tariff chart + bitcoin chart
    hbar_panel(d, M, 440, 468, 200, "TARIFFS, BY TARGET", [
        ("Vietnam", 35), ("India", 25), ("China", 20),
        ("EU", 15), ("Japan", 15), ("S. Korea", 15),
    ])
    btc_panel(d, M + 488, 440, 468, 200)

    # Row C: parade, Gaza, Kyiv
    story_panel(d, M, 656, 305, 200, "NEW YORK",
                "100th Macy's parade postponed — a first",
                "Gusts to 60 mph; march moves to Saturday.",
                art="balloon")
    story_panel(d, M + 325, 656, 305, 200, "GAZA",
                "Israeli strikes kill 9 in Gaza",
                "Deputy education minister among the dead; third straight night of attacks.")
    story_panel(d, M + 650, 656, 306, 200, "UKRAINE",
                "Russia hits Kyiv, strikes grain ships",
                "Ballistic missiles wound 7 in the capital; attacks near Odesa.")

    # Ticker: the rest of the day
    d.rectangle([M, 872, W - M, 946], fill=DARK)
    d.text((M + 14, 882), "ALSO TODAY", font=font(SANS_B, 19), fill=(255, 120, 110))
    ticker = ("Cairo tanker blast kills 31  ·  Mine flood kills 13 in Bogor  ·  "
              "Ebola cases in Congo pass 12,000  ·  UK net migration falls to "
              "77,000  ·  RAM prices triple in chip shortage  ·  Iran says tanker "
              "hit by mine in Hormuz")
    tlines = wrap(d, ticker, font(SANS, 19), CW - 170)
    ty = 882
    for line in tlines:
        d.text((M + 158, ty), line, font=font(SANS, 19), fill=(240, 240, 240))
        ty += 24

    # Footer
    foot = "Sources: Reuters · CNN · AP · CoinDesk · UN News — Thursday, November 26, 2026"
    ff = font(SANS, 16)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 962), foot,
           font=ff, fill=GRAY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
