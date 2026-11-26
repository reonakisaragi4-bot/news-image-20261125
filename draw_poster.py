#!/usr/bin/env python3
"""Draw the 25 November 2026 world-news poster, 1024x1024, deterministic.

Every story below comes from ~/workspace/makefun/rkstore89/news-image-25-notes.md
(draft 1-33 plus the Thu 2026-11-26 top-up). Final 30: draft 1-26, 28, 29, 32
(with the top-up's corrected figures for #14 markets, #16 US data, #32 Bogor)
plus A (Thanksgiving nor'easter). Dropped: #27 (weakest single-source item, to
reach exactly 30), #30 and #31 (weakest single-source items), #33 (a Tue 24 Nov
date trap: Zelensky/Patriot). No morning market numbers are used anywhere.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
GAP = 12

NAVY = (13, 27, 46)
NAVY_SOFT = (24, 45, 74)
GOLD = (201, 162, 39)
PAPER = (247, 244, 236)
CARD = (255, 255, 255)
INK = (18, 24, 34)
MUTED = (90, 98, 112)
RULE = (201, 162, 39)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/noto",
]


def pick_font(bold, serif, size):
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf",
                 "NotoSerif-Bold.ttf"]
    elif bold:
        names = ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf",
                 "NotoSans-Bold.ttf"]
    else:
        names = ["DejaVuSans.ttf", "LiberationSans-Regular.ttf",
                 "NotoSans-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


F_MAST = pick_font(True, True, 54)
F_DATE = pick_font(True, False, 21)
F_FEAT_HEAD = pick_font(True, False, 19)
F_FEAT_CAP = pick_font(False, False, 13)
F_TAG = pick_font(True, False, 10)
F_HEAD = pick_font(True, False, 13)
F_CAP = pick_font(False, False, 11)
F_FOOT = pick_font(False, False, 12)
F_NUM = pick_font(True, False, 11)

CATS = {
    "CONFLICT": (178, 34, 34),
    "MARKETS": (30, 132, 73),
    "DIPLOMACY": (36, 113, 163),
    "TRADE": (120, 72, 20),
    "ECONOMY": (30, 132, 73),
    "SPORT": (202, 111, 30),
    "ASIA": (36, 113, 163),
    "AMERICAS": (108, 52, 131),
    "TECH": (125, 60, 152),
    "HEALTH": (0, 128, 128),
    "EUROPE": (36, 113, 163),
    "CLIMATE": (20, 143, 119),
    "LAW": (90, 98, 112),
    "WEATHER": (20, 143, 119),
    "AFRICA": (150, 84, 20),
}

FEATURES = [
    ("CONFLICT", "Two tankers hit by mines",
     "Iran's IRGC says two oil tankers struck naval mines and caught fire "
     "in the Strait of Hormuz. Brent crude nears $92 a barrel."),
    ("MARKETS", "Wall Street recovers most losses",
     "Dow +0.33% to 50,182.95; S&P -0.25%; Nasdaq -0.62% after the Nasdaq "
     "fell 4.6% intraday. Nvidia closes -3.9%."),
    ("DIPLOMACY", "Solomons sign Australia treaty",
     "PM Wale and PM Albanese sign a treaty in Canberra barring any "
     "foreign military base in Solomon Islands."),
]

STORIES = [
    ("CONFLICT", "Ukraine hits two Rosneft refineries",
     "Drones set Syzran and Kuibyshev ablaze; 1 killed, 145+ drones downed."),
    ("CONFLICT", "Houthis strike Ras Tanura refinery",
     "Houthi attack sets fires at Saudi Arabia's Ras Tanura oil refinery."),
    ("TRADE", "US plans tariffs on 16 economies",
     "Trump team prepares 15-25% tariffs on China, the EU and 14 others."),
    ("ECONOMY", "US growth jumps to 4.3%",
     "Q3 GDP revised up from 3.4%; October PCE inflation 3.8%."),
    ("SPORT", "Chess: Game 2 ends in a draw",
     "Gukesh and Sindarov draw in 20 moves; world title match level 1-1."),
    ("ASIA", "Bogor gold mine: 9 dead, 17 trapped",
     "Rescuers recover 9 bodies from a flooded illegal mine; 17 still trapped."),
    ("ASIA", "Bangladesh raises minimum wage 36%",
     "Garment pay rises to 17,000 taka a month; 87 factories shut in protests."),
    ("CONFLICT", "Hamas colonel killed in Gaza",
     "Israel kills Mohammad Abuelouf, Hamas interior security chief, and family."),
    ("CONFLICT", "Russian strike kills 2 in Odesa",
     "Two killed, three hurt including a child; Kyiv flat fire injures two."),
    ("AFRICA", "RSF drone strikes kill 19 in Sudan",
     "Nineteen civilians killed and 20 wounded in two cities, lawyers say."),
    ("DIPLOMACY", "North Korea expels Swiss diplomat",
     "Pyongyang orders Sylvain Astier out in 48 hours; Swiss office to close."),
    ("AMERICAS", "Abrego Garcia leaves US for Spain",
     "After a 20-month legal fight, he lands in Madrid; DHS bars return."),
    ("AMERICAS", "Colombia hostages freed",
     "Troops storm a Cartagena supermarket, free all hostages; one captor killed."),
    ("TECH", "Dell posts record quarter",
     "Revenue $54.9bn, up 103%; AI server sales $22bn, up 291%."),
    ("TECH", "Amazon buys chip startup Decart",
     "Amazon buys Decart to help its chips rival Nvidia."),
    ("TECH", "Hackers' AI agents breach server",
     "Amazon says AI agents found and exploited a new flaw with little human help."),
    ("TECH", "Tidal bans AI-made music",
     "Streaming service deletes 27 million AI-generated tracks."),
    ("HEALTH", "Roche cancer pill wins 2nd approval",
     "Breast cancer drug gains a second FDA approval."),
    ("ECONOMY", "Eurozone inflation hits 4.0%",
     "Eurostat reports prices up 4.0% across the euro area."),
    ("ECONOMY", "Australian inflation rises to 4.9%",
     "Fuel-driven rise; central bank expected to hold rates."),
    ("TECH", "Australia passes online safety law",
     "Big Tech faces multibillion-dollar fines under new rules."),
    ("EUROPE", "Eurostar cancels Paris-London trains",
     "Staff stage an unannounced strike; cross-Channel services halted."),
    ("AMERICAS", "Army blows up 5 tons of explosives",
     "Unstable lead azide detonated at Iowa ammunition plant after evacuations."),
    ("CLIMATE", "Pope Leo laments COP31 failure",
     "Pope warns extreme climate events are growing more frequent."),
    ("LAW", "Sydney murderer found guilty",
     "Ex-officer Beau Lamarre-Condon convicted of killing Jesse Baird and Luke Davies."),
    ("DIPLOMACY", "Melania Trump reunites children",
     "Seventh group of Ukrainian and Russian children returned to families."),
    ("WEATHER", "Nor'easter postpones Macy's Parade",
     "High winds and flooding delay the 100th Thanksgiving parade; 250m affected."),
]


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_tag(draw, x, y, label):
    col = CATS.get(label, (90, 98, 112))
    w = draw.textlength(label, font=F_TAG) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=4, fill=col)
    draw.text((x + 6, y + 2), label, font=F_TAG, fill=(255, 255, 255))
    return w


def draw_feature(draw, x, y, w, h, idx, tag, head, cap):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD)
    draw.rectangle([x, y, x + w, y + 5], fill=CATS.get(tag, (90, 98, 112)))
    draw_tag(draw, x + 12, y + 14, tag)
    num = "TOP %d" % (idx + 1)
    nw = draw.textlength(num, font=F_NUM)
    draw.text((x + w - 12 - nw, y + 15), num, font=F_NUM, fill=MUTED)
    lines = wrap(draw, head, F_FEAT_HEAD, w - 24)
    ty = y + 36
    for ln in lines[:2]:
        draw.text((x + 12, ty), ln, font=F_FEAT_HEAD, fill=INK)
        ty += 22
    clines = wrap(draw, cap, F_FEAT_CAP, w - 24)
    for ln in clines[:3]:
        draw.text((x + 12, ty), ln, font=F_FEAT_CAP, fill=MUTED)
        ty += 16


def draw_cell(draw, x, y, w, h, idx, tag, head, cap):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD)
    draw.rectangle([x, y, x + 4, y + h], fill=CATS.get(tag, (90, 98, 112)))
    draw_tag(draw, x + 12, y + 7, tag)
    num = "%02d" % idx
    draw.text((x + w - 12 - draw.textlength(num, font=F_NUM), y + 8),
              num, font=F_NUM, fill=MUTED)
    lines = wrap(draw, head, F_HEAD, w - 22)
    ty = y + 26
    for ln in lines[:2]:
        draw.text((x + 11, ty), ln, font=F_HEAD, fill=INK)
        ty += 16
    clines = wrap(draw, cap, F_CAP, w - 22)
    for ln in clines[:2]:
        draw.text((x + 11, ty), ln, font=F_CAP, fill=MUTED)
        ty += 13


def build():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 8], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 24), title, font=F_MAST, fill=PAPER)
    date = "WEDNESDAY 25 NOVEMBER 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 84), date, font=F_DATE, fill=GOLD)
    d.line([(MARGIN, 116), (W - MARGIN, 116)], fill=RULE, width=2)

    fw = (W - 2 * MARGIN - 2 * GAP) // 3
    fh = 148
    fy = 128
    for i, (tag, head, cap) in enumerate(FEATURES):
        draw_feature(d, MARGIN + i * (fw + GAP), fy, fw, fh, i, tag, head, cap)

    gy = fy + fh + GAP
    gh = 70
    gw = fw
    vgap = 8
    for r in range(9):
        for c in range(3):
            k = r * 3 + c
            if k >= len(STORIES):
                break
            tag, head, cap = STORIES[k]
            draw_cell(d, MARGIN + c * (gw + GAP), gy + r * (gh + vgap),
                      gw, gh, k + 4, tag, head, cap)

    foot = "30 stories  |  Every event above happened or was first reported on 25 November 2026"
    fw2 = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw2) / 2, 992), foot, font=F_FOOT, fill=(160, 170, 185))
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    build().save(path, format="PNG", optimize=True)
    print("wrote", path)


if __name__ == "__main__":
    main()
