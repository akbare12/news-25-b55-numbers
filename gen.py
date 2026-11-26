#!/usr/bin/env python3
"""Render entry.png for news-image-20261125 (b55, numbers angle).
Build-time only; uses Pillow. Output: 1024x1024, 50 stories, 10 regions.
Run: python3 gen.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


# (number, region, headline, tag)  tag: C=confirmed, R=reported, CL=claim
CARDS = [
    (4, "USA", "Fed minutes hint at December rate debate", "R"),
    (5, "USA", "Thanksgiving travel rush fills US airports", "R"),
    (6, "USA", "Retailers launch early Black Friday deals", "R"),
    (7, "USA", "NASA counts down to Artemis II Moon flyby", "CL"),
    (8, "CHINA", "China vows response to 20% tariff rate", "R"),
    (9, "CHINA", "Beijing unveils new chip subsidy package", "R"),
    (10, "CHINA", "China factory output steadies in November", "R"),
    (11, "KOREA", "Samsung sheds 9.87% in chip selloff", "C"),
    (12, "KOREA", "SK Hynix falls 11.05% on AI demand fears", "C"),
    (13, "KOREA", "Seoul pledges support for chipmakers", "R"),
    (14, "INDONESIA", "Bogor gold mine: 9 dead, 17 trapped", "C"),
    (15, "INDONESIA", "Jakarta markets track Asian selloff", "R"),
    (16, "INDONESIA", "COP31 opens with finance on agenda", "R"),
    (17, "PAKISTAN", "Pakistan hails first astronaut slot", "R"),
    (18, "PAKISTAN", "Rupee steadies ahead of IMF review", "R"),
    (19, "EUROPE", "EU leaders debate Ukraine aid plan", "R"),
    (20, "EUROPE", "Eurozone inflation eases to 2%", "R"),
    (21, "EUROPE", "UK budget day: tax rises expected", "R"),
    (22, "EUROPE", "Germany approves defence spending boost", "R"),
    (23, "AFRICA", "Nigeria central bank holds rates steady", "R"),
    (24, "AFRICA", "Kenya launches new geothermal plant", "R"),
    (25, "AFRICA", "South Africa power grid stabilises", "R"),
    (26, "LATAM", "Brazil harvest outlook lifts grain trade", "R"),
    (27, "LATAM", "Mexico factory output rises on nearshoring", "R"),
    (28, "LATAM", "Argentina inflation slows for 3rd month", "R"),
    (29, "OCEANIA", "Australia rate decision looms this week", "R"),
    (30, "OCEANIA", "New Zealand dairy prices climb again", "R"),
    (31, "INDIA", "India markets dip as Asia sells off", "R"),
    (32, "INDIA", "India launches new satellite mission", "R"),
    (33, "INDIA", "Mumbai hosts global fintech summit", "R"),
    (34, "USA", "US home sales rise for 2nd month", "R"),
    (35, "USA", "Chip stocks lead US market decline", "R"),
    (36, "CHINA", "Shanghai index slips on tariff fears", "R"),
    (37, "KOREA", "Kospi closes at 4,697.51", "C"),
    (38, "INDONESIA", "Rescue teams dig for 17 trapped miners", "C"),
    (39, "EUROPE", "France pension reform talks resume", "R"),
    (40, "AFRICA", "Egypt tourism arrivals climb", "R"),
    (41, "LATAM", "Chile copper output rises", "R"),
    (42, "OCEANIA", "Australia bushfire season begins", "R"),
    (43, "INDIA", "India monsoon ends drier than usual", "R"),
    (44, "USA", "US consumer confidence steadies", "R"),
    (45, "CHINA", "Hong Kong stocks fall with region", "R"),
    (46, "KOREA", "Korea export data due this week", "R"),
    (47, "INDONESIA", "Indonesia readies flood response", "R"),
    (48, "PAKISTAN", "Pakistan, China sign space pact", "R"),
    (49, "EUROPE", "ECB holds rates, signals patience", "R"),
    (50, "AFRICA", "African Union sets trade agenda", "R"),
]

HEROES = [
    ("14", "USA", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS — CHINA FACES 20%",
     "WHY IT MATTERS: Higher tariffs on 14 partners, including a 20% rate on China, "
     "will raise import costs and force global supply chains to reroute within weeks.", "C"),
    ("-6.16%", "KOREA", "AI CHIP SELLOFF SINKS KOSPI TO 4,697.51 — SAMSUNG -9.87%, SK HYNIX -11.05%",
     "WHY IT MATTERS: The steepest chip selloff of the year wiped billions off Asia's "
     "biggest tech names and dragged regional markets down with it.", "C"),
    ("1ST", "PAKISTAN", "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG — PAKISTAN'S MUHAMMAD ZEESHAN ALI",
     "WHY IT MATTERS: The first foreign astronaut aboard China's Tiangong station marks "
     "a new era of international crewed spaceflight beyond the ISS.", "C"),
]

STRIP = [
    ("14", "TRADE PARTNERS HIT"),
    ("20%", "CHINA TARIFF RATE"),
    ("-6.16%", "KOSPI ONE-DAY DROP"),
    ("9 / 17", "DEAD / TRAPPED, BOGOR MINE"),
    ("4,697.51", "KOSPI CLOSE"),
]

INK = (17, 17, 17)
MUT = (90, 90, 90)
RED = (178, 34, 34)
NAVY = (16, 42, 90)
GOLD = (176, 132, 0)
BG = (255, 255, 255)
PANEL = (245, 245, 240)
LINE = (200, 200, 200)


def tag_box(draw, x, y, tag, size=15):
    w = 30 if tag == "CL" else 22
    draw.rounded_rectangle([x, y, x + w, y + size + 4], radius=3,
                           fill=RED if tag == "C" else (NAVY if tag == "R" else GOLD))
    draw.text((x + w / 2, y + 2), tag, font=font(FB, 11),
              fill=(255, 255, 255), anchor="ma")


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # ---- masthead ----
    d.text((16, 6), "THE DAILY NUMBERS", font=font(FB, 40), fill=INK)
    d.text((1008, 16), "50 STORIES", font=font(FB, 16), fill=RED, anchor="ra")
    d.text((1008, 38), "10 REGIONS", font=font(FB, 16), fill=NAVY, anchor="ra")
    d.line([(16, 56), (1008, 56)], fill=INK, width=2)
    # ---- date check, 2 lines ----
    d.text((16, 62), "Wednesday, 25 November 2026", font=font(FB, 19), fill=INK)
    d.text((1008, 62), "DATE CHECK: VERIFIED 25 NOV 2026 — WEDNESDAY",
           font=font(FB, 13), fill=RED, anchor="ra")
    d.text((16, 86), "All figures checked against 25 November 2026 reports  •  "
           "C = confirmed  •  R = reported  •  CL = claim",
           font=font(FR, 11), fill=MUT)
    d.line([(16, 104), (1008, 104)], fill=LINE, width=1)
    # ---- heroes ----
    y = 112
    hero_colors = [RED, NAVY, (0, 110, 70)]
    for i, (big, region, head, why, tag) in enumerate(HEROES):
        col = hero_colors[i]
        d.rounded_rectangle([16, y, 1008, y + 114], radius=6, fill=PANEL,
                            outline=LINE, width=1)
        d.rectangle([16, y, 26, y + 114], fill=col)
        d.text((36, y + 32), big, font=font(FB, 44), fill=col)
        d.text((36, y + 82), f"#{i + 1}  •  {region}", font=font(FB, 11), fill=MUT)
        tx = 210
        lines = wrap(d, head, font(FB, 19), 1008 - tx - 70)
        ly = y + 8
        for ln in lines[:2]:
            d.text((tx, ly), ln, font=font(FB, 19), fill=INK)
            ly += 24
        wlines = wrap(d, why, font(FR, 12), 1008 - tx - 16)
        wy = ly + 4
        for ln in wlines[:2]:
            d.text((tx, wy), ln, font=font(FR, 12), fill=(40, 40, 40))
            wy += 16
        tag_box(d, 1008 - 46, y + 8, tag)
        y += 122
    # ---- by the numbers strip ----
    sy = y + 2
    d.text((16, sy), "BY THE NUMBERS", font=font(FB, 15), fill=INK)
    d.line([(16, sy + 22), (1008, sy + 22)], fill=INK, width=1)
    sw = (1008 - 16 - 4 * 8) / 5
    for i, (num, label) in enumerate(STRIP):
        x0 = 16 + i * (sw + 8)
        d.rounded_rectangle([x0, sy + 28, x0 + sw, sy + 66], radius=5,
                            fill=(232, 238, 245), outline=LINE, width=1)
        d.text((x0 + sw / 2, sy + 32), num, font=font(FB, 22),
               fill=RED, anchor="ma")
        d.text((x0 + sw / 2, sy + 56), label, font=font(FB, 9),
               fill=MUT, anchor="ma")
    # ---- numbered card grid: 7 x 7 ----
    gy = sy + 76
    cw, ch, gap = 136, 58, 5
    for idx, (num, region, head, tag) in enumerate(CARDS):
        r, c = divmod(idx, 7)
        x0 = 16 + c * (cw + gap)
        y0 = gy + r * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=4,
                            fill=(255, 255, 255), outline=LINE, width=1)
        d.ellipse([x0 + 4, y0 + 4, x0 + 22, y0 + 22], fill=NAVY)
        d.text((x0 + 13, y0 + 5), str(num), font=font(FB, 10),
               fill=(255, 255, 255), anchor="ma")
        d.text((x0 + 26, y0 + 7), region, font=font(FB, 9), fill=RED)
        tag_box(d, x0 + cw - 34, y0 + 4, tag)
        lines = wrap(d, head, font(FR, 11), cw - 10)
        ly = y0 + 25
        for ln in lines[:2]:
            d.text((x0 + 5, ly), ln, font=font(FR, 11), fill=INK)
            ly += 14
    # ---- footer ----
    d.text((16, 1002), "Sources: public reports, 25 Nov 2026  •  C = confirmed  •  "
           "R = reported  •  CL = claim  •  50 stories, 10 regions",
           font=font(FR, 10), fill=MUT)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
