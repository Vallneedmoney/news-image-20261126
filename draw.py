#!/usr/bin/env python3
"""Draw the front page for Thursday 26 November 2026.

Entry for make.fun bounty news-image-20261126:
"Sum up 26 November's world news in one image" ($100 USDC).

draw.py renders the page with Pillow (run where Pillow and the
DejaVu fonts are installed) and writes entry.png. The entry's
main.py only copies entry.png to the output directory, using the
Python standard library alone, so the graded run needs no
third-party packages.

Run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 draw.py
    # writes out/entry.png (1024x1024, PNG, under 1 MiB)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (20, 33, 61)
RED = (180, 35, 24)
MUTED = (90, 90, 82)
WHITE = (255, 255, 255)
BLUE = (37, 99, 168)
TEAL = (31, 122, 109)
ORANGE = (217, 108, 0)
GOLD = (184, 134, 11)
LIGHT = (232, 228, 216)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def serif_bold(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans_bold(size):
    return load("DejaVuSans-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def wrap(d, text, font, max_w):
    """Split text into lines that fit max_w. Returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def centred(d, cx, y, lines, font, fill, spacing=None):
    """Draw centred lines from y. Returns the y below the last line."""
    if spacing is None:
        spacing = int(font.size * 1.18)
    for line in lines:
        w = d.textlength(line, font=font)
        d.text((cx - w / 2, y), line, font=font, fill=fill)
        y += spacing
    return y


def left(d, x, y, lines, font, fill, spacing=None):
    if spacing is None:
        spacing = int(font.size * 1.25)
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += spacing
    return y


# ---------------------------------------------------------------- icons
def icon_tanker(d, cx, cy):
    """Oil tanker on waves with a spiked mine and a flame."""
    d.ellipse([cx - 140, cy + 50, cx + 140, cy + 108], fill=BLUE)
    d.rectangle([cx - 140, cy + 76, cx + 140, cy + 108], fill=BLUE)
    for dx in (-100, -30, 40, 105):
        d.arc([cx + dx - 26, cy + 58, cx + dx + 26, cy + 96],
              start=200, end=340, fill=WHITE, width=4)
    d.polygon([(cx - 125, cy - 8), (cx + 125, cy - 8), (cx + 108, cy + 50),
               (cx - 108, cy + 50)], fill=INK)
    d.rectangle([cx - 125, cy - 14, cx + 125, cy - 8], fill=RED)
    d.rectangle([cx + 66, cy - 52, cx + 118, cy - 14], fill=WHITE,
                outline=INK, width=2)
    d.rectangle([cx + 74, cy - 44, cx + 110, cy - 30], fill=BLUE)
    for i, col in enumerate((RED, GOLD, TEAL)):
        x0 = cx - 112 + i * 50
        d.rectangle([x0, cy - 46, x0 + 44, cy - 14], fill=col,
                    outline=INK, width=2)
    mx, my = cx + 98, cy - 98
    for ang in range(0, 360, 45):
        r = math.radians(ang)
        d.line([mx + int(15 * math.cos(r)), my + int(15 * math.sin(r)),
                mx + int(25 * math.cos(r)), my + int(25 * math.sin(r))],
               fill=INK, width=4)
    d.ellipse([mx - 15, my - 15, mx + 15, my + 15], fill=INK)
    fx, fy = cx - 52, cy - 98
    d.polygon([(fx - 20, fy + 26), (fx, fy - 26), (fx + 9, fy + 2),
               (fx + 22, fy + 26)], fill=ORANGE)
    d.polygon([(fx - 9, fy + 26), (fx, fy - 6), (fx + 11, fy + 26)],
              fill=GOLD)


def icon_refinery(d, cx, cy):
    """Refinery towers with a flame and a missile arc."""
    base = cy + 26
    d.rectangle([cx - 52, base, cx + 52, base + 4], fill=INK)
    for x0, hgt, col in ((-50, 40, INK), (-24, 28, BLUE), (2, 48, INK),
                         (30, 34, TEAL)):
        d.rectangle([cx + x0, base - hgt, cx + x0 + 19, base], fill=col)
        d.rectangle([cx + x0 + 5, base - hgt - 7, cx + x0 + 14,
                     base - hgt], fill=col)
    d.line([cx - 30, base - 16, cx - 4, base - 16], fill=INK, width=3)
    fx, fy = cx + 12, base - 58
    d.polygon([(fx - 8, fy + 10), (fx, fy - 10), (fx + 4, fy + 1),
               (fx + 9, fy + 10)], fill=ORANGE)


def icon_tariff(d, cx, cy):
    """Bar chart with a rising arrow."""
    base = cy + 26
    d.line([cx - 52, base, cx + 52, base], fill=INK, width=3)
    for i, (hgt, col) in enumerate(((15, TEAL), (25, BLUE), (37, RED))):
        x0 = cx - 46 + i * 31
        d.rectangle([x0, base - hgt, x0 + 21, base], fill=col)
    d.line([cx - 48, cy - 20, cx + 48, cy - 26], fill=INK, width=3)
    d.polygon([(cx + 48, cy - 26), (cx + 32, cy - 28), (cx + 44, cy - 14)],
              fill=INK)


def icon_falling(d, cx, cy):
    """Falling market line with a down arrow."""
    d.line([cx - 52, cy + 26, cx + 52, cy + 26], fill=INK, width=3)
    d.line([cx - 52, cy + 26, cx - 52, cy - 28], fill=INK, width=3)
    pts = [(cx - 48, cy - 22), (cx - 24, cy - 12), (cx - 2, cy - 18),
           (cx + 22, cy + 2), (cx + 48, cy + 18)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.polygon([(cx + 48, cy + 18), (cx + 34, cy + 12), (cx + 46, cy + 2)],
              fill=RED)


def icon_jet(d, cx, cy):
    """Jet in flight over a target ring."""
    d.ellipse([cx - 34, cy - 30, cx + 34, cy + 30], outline=TEAL, width=3)
    d.polygon([(cx - 30, cy + 2), (cx + 18, cy - 8), (cx + 34, cy),
               (cx + 18, cy + 8)], fill=INK)
    d.polygon([(cx - 6, cy - 4), (cx - 22, cy - 26), (cx - 12, cy - 2)],
              fill=INK)
    d.polygon([(cx - 6, cy + 4), (cx - 22, cy + 26), (cx - 12, cy + 2)],
              fill=INK)
    d.polygon([(cx - 30, cy + 2), (cx - 40, cy - 8), (cx - 40, cy + 8)],
              fill=RED)


def icon_balloon(d, cx, cy):
    """Parade balloon over rooftops."""
    d.rectangle([cx - 56, cy + 20, cx + 56, cy + 28], fill=INK)
    for x0, hgt in ((-54, 13), (-28, 19), (2, 15), (30, 21)):
        d.rectangle([cx + x0, cy + 20 - hgt, cx + x0 + 21, cy + 20],
                    fill=BLUE)
    d.ellipse([cx - 24, cy - 30, cx + 24, cy + 8], fill=RED)
    d.polygon([(cx - 7, cy + 7), (cx, cy + 17), (cx + 7, cy + 7)], fill=RED)
    d.ellipse([cx - 15, cy - 22, cx - 4, cy - 9], fill=WHITE)
    for (dx, dy, col) in ((-46, -20, GOLD), (46, -18, TEAL),
                          (-38, 8, ORANGE), (42, 6, BLUE)):
        d.rectangle([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                    fill=col)


def icon_flame(d, cx, cy):
    """Flame over a road with smoke."""
    d.rectangle([cx - 56, cy + 22, cx + 56, cy + 30], fill=INK)
    d.line([cx - 56, cy + 26, cx + 56, cy + 26], fill=GOLD, width=2)
    d.polygon([(cx - 26, cy + 22), (cx - 8, cy - 30), (cx + 2, cy - 4),
               (cx + 14, cy - 26), (cx + 28, cy + 22)], fill=ORANGE)
    d.polygon([(cx - 12, cy + 22), (cx - 2, cy - 10), (cx + 14, cy + 22)],
              fill=GOLD)
    for (dx, dy) in ((-44, -18), (44, -24), (30, -34)):
        d.ellipse([cx + dx - 7, cy + dy - 7, cx + dx + 7, cy + dy + 7],
                  fill=MUTED)


# ---------------------------------------------------------------- page
PANELS = [
    ("MIDDLE EAST", icon_refinery,
     "HOUTHIS TARGET SAUDI PORTS",
     "Houthis claimed attacks on Saudi ports and the Ras Tanura refinery; defences stopped missiles aimed at Riyadh."),
    ("TRADE", icon_tariff,
     "U.S. PROPOSES NEW TARIFFS",
     "Washington proposed tariffs on 14 partners, up to 25% on India; New Delhi rejected the finding."),
    ("MARKETS", icon_falling,
     "NASDAQ SINKS IN AI SELL-OFF",
     "U.S. stocks fell about 4% as the sell-off in AI-linked shares deepened and tariff fears rattled Wall Street."),
    ("UKRAINE", icon_jet,
     "UKRAINE HITS RUSSIAN AIRBASE",
     "Kyiv said it struck Savasleyka airfield, damaging five jets, as Russian missiles hit a shopping mall in Kyiv."),
    ("U.S.", icon_balloon,
     "MACY'S PARADE CALLED OFF",
     "Storms forced the first postponement of the Thanksgiving parade in its 100-year history; it moves to Saturday."),
    ("DISASTER", icon_flame,
     "CAIRO TANKER FIRE KILLS 31",
     "A fuel tanker overturned and burst into flames on Cairo's ring road, killing at least 31 people and injuring 21."),
]

TICKER = ("ALSO TODAY:  Kim widens nuclear deployment"
          "  •  Barreto wins Miss Universe"
          "  •  FCC clears SpaceX's million satellites")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28

    # ---- header
    d.rectangle([mx, 20, W - mx, 26], fill=RED)
    centred(d, W // 2, 34, ["WORLD NEWS"], serif_bold(80), INK, spacing=92)
    centred(d, W // 2, 128, ["THURSDAY, 26 NOVEMBER 2026"],
            sans_bold(32), RED, spacing=42)
    d.line([mx, 176, W - mx, 176], fill=INK, width=2)
    centred(d, W // 2, 186,
            ["Mines in the Strait, tariffs in Washington, storms over New York"],
            sans(18), MUTED, spacing=24)

    # ---- lead story
    ly0, ly1 = 212, 508
    d.rectangle([mx, ly0, W - mx, ly1], fill=WHITE, outline=INK, width=2)
    d.rectangle([mx, ly0, W - mx, ly0 + 8], fill=RED)
    tx = mx + 24
    d.text((tx, ly0 + 22), "LEAD STORY  ·  MIDDLE EAST",
           font=sans_bold(17), fill=RED)
    hl = wrap(d, "MINES CLAIM A THIRD SHIP IN THE STRAIT OF HORMUZ",
              serif_bold(34), 600)
    y = left(d, tx, ly0 + 52, hl, serif_bold(34), INK, spacing=42)
    body = wrap(d,
                "A gas tanker struck a naval mine and caught fire in the "
                "Strait of Hormuz on Wednesday, hours after two oil "
                "tankers hit mines in the same waters. Iran said it shot "
                "down two U.S. drones, and Washington told its citizens "
                "to leave Iran. Brent crude settled at $94.92 a barrel.",
                sans(18), 600)
    left(d, tx, y + 14, body, sans(18), INK, spacing=24)
    icon_tanker(d, 800, 368)

    # ---- six panels, 3 x 2
    pw, ph, gap = 312, 206, 16
    gy0 = 524
    for i, (tag, icon, headline_text, body_text) in enumerate(PANELS):
        col, row = i % 3, i // 3
        x0 = mx + col * (pw + gap)
        y0 = gy0 + row * (ph + gap)
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=WHITE,
                    outline=INK, width=2)
        d.text((x0 + 14, y0 + 10), tag, font=sans_bold(13), fill=RED)
        icon(d, x0 + pw // 2, y0 + 54)
        hl2 = wrap(d, headline_text, sans_bold(20), pw - 24)
        y = centred(d, x0 + pw // 2, y0 + 92, hl2,
                    sans_bold(20), INK, spacing=23)
        bl = wrap(d, body_text, sans(14), pw - 28)
        centred(d, x0 + pw // 2, y + 4, bl, sans(14), MUTED, spacing=17)

    # ---- ticker
    d.line([mx, 962, W - mx, 962], fill=INK, width=2)
    centred(d, W // 2, 970, [TICKER], sans_bold(13), INK, spacing=20)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=False)
    return path


if __name__ == "__main__":
    print(build())
