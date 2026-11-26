#!/usr/bin/env python3
"""Compose THE WORLD IN ONE DAY - Thursday 26 November 2026.
PIL composition, deterministic. Hero + India scene are Flux art (fixed seeds);
all other scenes, map, timeline and charts are drawn with PIL.
Run: python3 compose.py  -> writes entry.png (1024x1024) in this directory.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (248, 244, 233)
INK = (22, 21, 19)
RED = (163, 29, 33)
NAVY = (30, 58, 92)
GOLD = (201, 162, 39)
TEAL = (46, 111, 106)
GREY = (107, 101, 90)
LIGHT = (239, 232, 214)
CARD = (255, 253, 246)
GREEN = (31, 122, 63)
OCEAN = (223, 233, 236)
LAND = (216, 201, 163)
DARK = (24, 32, 44)

FDIR = "/usr/share/fonts/truetype"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

SERIF_B = lambda s: font("liberation/LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("liberation/LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("liberation/LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("liberation/LiberationSans-Bold.ttf", s)
SANS = lambda s: font("liberation/LiberationSans-Regular.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, fnt, width, fill=INK, lh=None, max_lines=None):
    lh = lh or int(fnt.size * 1.18)
    lines = wrap(text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def centre(cx, y, text, fnt, fill=INK):
    d.text((cx, y), text, font=fnt, fill=fill, anchor="ma")

def badge(x, y, text, fg, bg=None, fnt=None):
    fnt = fnt or SANS_B(9)
    w = int(d.textlength(text, font=fnt)) + 10
    h = fnt.size + 6
    if bg:
        d.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=bg)
        d.text((x + 5, y + 3), text, font=fnt, fill=fg)
    else:
        d.rectangle([x, y, x + w, y + h], outline=fg, width=1)
        d.text((x + 5, y + 3), text, font=fnt, fill=fg)
    return w

def rule(x, y, w, weight=2, fill=INK):
    d.line([(x, y), (x + w, y)], fill=fill, width=weight)

def kicker(x, y, text, fill=RED):
    d.text((x, y), text, font=SANS_B(10), fill=fill)

def source_row(x, y, text, status, status_col=GREEN):
    d.text((x, y), text, font=SANS(9), fill=GREY)
    badge(x + 148, y - 1, status, status_col)

# ------------------------------------------------------------ mini scenes
def scene_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.ellipse([x + w // 2 - 52, y + 6, x + w // 2 + 52, y + h - 18], outline=GOLD, width=2)
    import math
    for i in range(12):
        a = math.pi * 2 * i / 12 - math.pi / 2
        sx = x + w // 2 + int(40 * math.cos(a))
        sy = y + (h - 12) // 2 + int(18 * math.sin(a))
        d.text((sx, sy), "*", font=SANS_B(14), fill=GOLD, anchor="mm")
    d.ellipse([x + w // 2 - 16, y + (h - 12) // 2 - 16, x + w // 2 + 16, y + (h - 12) // 2 + 16], fill=(16, 38, 66))
    centre(x + w // 2, y + (h - 12) // 2 - 8, "EU 27", SANS_B(12), (255, 255, 255))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=RED)
    centre(x + w // 2, y + h - 14, "BUDGET EUR 1.58TN  -  LOAN EUR 45BN", SANS_B(10), (255, 255, 255))

def scene_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 52, 38))
    sq = 7
    ox, oy = x + 8, y + 4
    for r in range(8):
        for c in range(8):
            col = (232, 222, 196) if (r + c) % 2 == 0 else (52, 74, 58)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    d.rectangle([ox + 6 * sq, oy + 6 * sq, ox + 7 * sq, oy + 7 * sq], fill=INK)
    d.rectangle([ox + 1 * sq, oy + 1 * sq, ox + 2 * sq, oy + 2 * sq], fill=(240, 240, 240))
    bx = x + 76
    d.rounded_rectangle([bx, y + 6, bx + 236, y + 28], radius=3, fill=(255, 253, 246))
    d.text((bx + 10, y + 9), "1:32", font=SANS_B(14), fill=INK)
    d.text((bx + 150, y + 9), "1:32", font=SANS_B(14), fill=RED)
    centre(bx + 118, y + 32, "GUKESH 1.5 - 1.5 SINDAROV", SANS_B(10), (255, 255, 255))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=RED)
    centre(x + w // 2, y + h - 12, "GAME 3  -  60-MOVE DRAW", SANS_B(10), (255, 255, 255))

def scene_tariff(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 205))
    cols = [(163, 29, 33), (30, 58, 92), (201, 162, 39), (46, 111, 106)]
    for i, c in enumerate(cols):
        d.rectangle([x + 6 + i * 23, y + h - 18 - i * 6, x + 26 + i * 23, y + h - 8], fill=c)
    d.line([(x + 4, y + 16), (x + w - 8, y + 8)], fill=RED, width=3)
    d.polygon([(x + w - 8, y + 8), (x + w - 18, y + 6), (x + w - 14, y + 16)], fill=RED)
    d.rectangle([x + 4, y + 1, x + 82, y + 13], fill=(232, 226, 205))
    d.text((x + 6, y + 2), "14 PARTNERS", font=SANS_B(10), fill=INK)

def scene_korea(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 38, 66))
    d.rectangle([x + 8, y + 18, x + 44, y + 54], fill=(30, 58, 92), outline=GOLD, width=2)
    d.rectangle([x + 16, y + 26, x + 36, y + 46], fill=GOLD)
    d.line([(x + 50, y + 50), (x + 70, y + 30), (x + 88, y + 12)], fill=(74, 222, 128), width=4)
    d.polygon([(x + 88, y + 12), (x + 78, y + 12), (x + 88, y + 22)], fill=(74, 222, 128))
    d.text((x + 52, y + 52), "3.25%", font=SANS_B(15), fill=(255, 255, 255))

def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 38, 52))
    d.rectangle([x + 6, y + 44, x + 40, y + h - 4], fill=(90, 84, 96))
    d.rectangle([x + 44, y + 34, x + 78, y + h - 4], fill=(70, 64, 78))
    d.polygon([(x + 58, y + 8), (x + 48, y + 32), (x + 68, y + 32)], fill=(255, 170, 40))
    d.polygon([(x + 58, y + 16), (x + 52, y + 32), (x + 64, y + 32)], fill=(255, 220, 90))
    d.ellipse([x + 66, y + 2, x + 88, y + 20], fill=(120, 116, 128))
    d.text((x + 6, y + 58), "KYIV", font=SANS_B(10), fill=(255, 255, 255))

def scene_cairo(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(64, 42, 30))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 40, 44))
    d.polygon([(x + 48, y + 6), (x + 30, y + 44), (x + 66, y + 44)], fill=(255, 120, 20))
    d.polygon([(x + 48, y + 20), (x + 38, y + 44), (x + 58, y + 44)], fill=(255, 210, 80))
    d.ellipse([x + 60, y + 2, x + 90, y + 26], fill=(90, 80, 80))
    d.text((x + 6, y + 56), "31 KILLED", font=SANS_B(11), fill=(255, 255, 255))

def scene_dhaka(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    d.rectangle([x + 6, y + 40, x + 44, y + h - 4], fill=(150, 60, 50))
    d.polygon([(x + 6, y + 40), (x + 25, y + 26), (x + 44, y + 40)], fill=(120, 40, 36))
    d.rectangle([x + 52, y + 30, x + 58, y + h - 4], fill=(90, 90, 90))
    d.rectangle([x + 64, y + 36, x + 90, y + h - 4], fill=(180, 120, 70))
    d.line([(x + 62, y + 44), (x + 88, y + 18)], fill=GREEN, width=4)
    d.polygon([(x + 88, y + 18), (x + 78, y + 18), (x + 88, y + 28)], fill=GREEN)
    d.text((x + 6, y + 6), "TK 17,000  +36%", font=SANS_B(11), fill=INK)

def scene_houthi(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 44, 66))
    d.rectangle([x + 6, y + 48, x + 88, y + 62], fill=(120, 60, 40))
    d.rectangle([x + 70, y + 34, x + 80, y + 48], fill=(150, 90, 60))
    d.ellipse([x + 10, y + 62, x + 90, y + 70], fill=(40, 70, 96))
    d.line([(x + 8, y + 30), (x + 48, y + 8)], fill=(255, 200, 60), width=3)
    d.text((x + 52, y + 4), "CLAIM", font=SANS_B(10), fill=(255, 200, 60))

# ------------------------------------------------------------ data
STATS = [("40", "STORIES"), ("10", "REGIONS"), ("18", "FIELDS"), ("17", "SOURCES")]
NUMBERS = [
    ("60 MPH", "gusts ground the parade"),
    ("EUR 45BN", "EU loan for Ukraine"),
    ("3.25%", "Korea lifts its rate"),
    ("18 YRS", "since the 26/11 attacks"),
    ("+36%", "Bangladesh garment wage"),
    ("1.5 - 1.5", "Gukesh - Sindarov level"),
]
FEATURED = [
    ("2", "EUROPE - BRUSSELS", "EU leaders meet on budget and Ukraine aid",
     "Two-day summit opens on the EUR 1.58tn budget for 2028-34 and a EUR 45bn loan for Kyiv in 2027.",
     "AP - REUTERS", "OFFICIAL", "eu"),
    ("3", "INDIA - MUMBAI", "India marks 18 years since 26/11 Mumbai attacks",
     "Tributes for the 166 killed in 2008 as the nation also marks 77 years of its Constitution.",
     "PIB - PTI", "OFFICIAL", "india"),
    ("4", "GENEVA - CHESS", "Gukesh meets Sindarov in Game 3 of the title match",
     "A thrilling 60-move draw leaves the world title match level at 1.5-1.5 before a rest day.",
     "CHESS.COM - FIDE", "ONGOING", "chess"),
]
SMALL = [
    ("5", "US proposes new tariffs on 14 trading partners",
     "Rates of up to 40% are proposed over excess factory capacity.",
     "REUTERS", "REPORTED", scene_tariff),
    ("6", "Korea lifts rate to 3.25% as chip stocks rally",
     "Bank of Korea resumes tightening; Kospi closes up 1.2%.",
     "REUTERS - BOK", "CONFIRMED", scene_korea),
    ("7", "Russian missiles hit Kyiv mall; 7 hurt",
     "Overnight strikes wound seven in the Desnianskyi district.",
     "REUTERS", "REPORTED", scene_kyiv),
    ("8", "Cairo fuel tanker fire kills 31",
     "A crash on the Ring Road sets 27 vehicles ablaze in Giza.",
     "AP", "CONFIRMED", scene_cairo),
    ("9", "Bangladesh lifts garment wage 36%",
     "Minimum pay rises to Tk 17,000; unions wanted 18,000.",
     "AFP", "REPORTED", scene_dhaka),
    ("10", "Houthis say they hit Saudi Ras Tanura refinery",
     "Claim of a strike on the Saudi refinery; Riyadh silent.",
     "REUTERS", "CLAIM", scene_houthi),
]
ALSO_LEFT = [
    (11, "Dhaka", "Hasina asks to return on 16 Dec", "Reuters"),
    (12, "New Delhi", "IITs add 6,000 AI and robotics seats", "PIB"),
    (13, "Paris", "Officials probe Le Pen leaks", "Reuters"),
    (14, "New Delhi", "India rejects US excess-capacity claim", "Reuters"),
    (15, "Khartoum", "Sudan counts 383,000 displaced in Kordofan", "IOM"),
    (16, "Kinshasa", "Congo Ebola cases pass 12,000", "Reuters"),
    (17, "Bogor", "Illegal gold mine flood kills 13, 13 missing", "AP"),
    (18, "Jerusalem", "Judges urge dropping Netanyahu bribery charge", "Reuters"),
    (19, "Sydney", "Australia capex jumps 12.2% on AI servers", "ABS"),
    (20, "Asuncion", "South America awards 2028 Copa to US", "CONMEBOL"),
    (21, "Bangkok", "Refinery blast injures nine workers", "Al Jazeera"),
    (22, "Kyiv", "Ukraine recovers 250 fallen troops in swap", "ICRC"),
    (23, "London", "UK net migration falls to 77,000", "ONS"),
    (24, "Cologne", "Germany arrests two over synagogue plot", "Police"),
    (25, "Bogota", "Forces end 17-hour market siege, 20 freed", "Police"),
]
ALSO_RIGHT = [
    (26, "Washington", "US approves $622m F-16 support for Kyiv", "Pentagon"),
    (27, "Nairobi", "Kenya court stops US-backed Ebola facility", "Court"),
    (28, "Kuala Lumpur", "Malaysia sues Google for $146m", "Govt"),
    (29, "Baghdad", "Iraq jails 11 for 15 years over oil smuggling", "Court"),
    (30, "Doha", "Qatar Emir meets Sisi on Gaza ceasefire", "Al Jazeera"),
    (31, "Tokyo", "Nikkei gains 1.4% as chip stocks rebound", "Reuters"),
    (32, "Riyadh", "Coalition hits Hodeidah after Houthi attacks", "Reuters"),
    (33, "Gaza", "UN: Gaza staff sacked on unproven claims", "Guardian"),
    (34, "Pyongyang", "Swiss envoy given 48 hours to shut office", "Yonhap"),
    (35, "Paris", "Students march from Bastille to Pantheon", "AFP"),
    (36, "Canberra", "Virgin staff strike hits four airports", "ABC"),
    (37, "Beijing", "Pakistani astronaut boards Tiangong station", "Xinhua"),
    (38, "Hong Kong", "City marks housing fire anniversary, 168 dead", "Govt"),
    (39, "Seoul", "Kospi closes up 1.2% after 6.2% drop", "Market Pulse"),
    (40, "Mediterranean", "UN marks annual World Olive Tree Day", "UNESCO"),
]
TIMELINE = [
    ("00:30 UTC", "Australia capex +12.2% on AI servers"),
    ("01:00 UTC", "Bank of Korea lifts rate to 3.25%"),
    ("09:00 UTC", "EU summit opens in Brussels"),
    ("13:30 UTC", "Macy's parade was due to step off"),
    ("14:00 UTC", "Chess Game 3 begins in Geneva"),
]
MARKETS = [("KOSPI", "+1.2%"), ("NIKKEI", "+1.4%"), ("EURO STOXX", "+1.9%")]
DATE_CHECK = [
    ("Nvidia reinstates Jensen Huang", "24 Nov"),
    ("COP31 ends without a pact", "22 Nov"),
    ("Ukraine drones hit Russian ships off Libya", "22 Nov"),
    ("Belgium strike grounds flights", "23 Nov"),
    ("Israel kills Hamas chief Naeem Abu Nahal", "24 Nov"),
    ("Trump-Putin-Xi trilateral in Shenzhen", "17 Nov"),
]
PINS = [(1, 105, 705), (2, 258, 700), (3, 360, 726), (4, 270, 716), (5, 78, 730),
        (6, 438, 712), (7, 300, 698), (8, 296, 730), (9, 392, 740), (10, 318, 740)]

# ------------------------------------------------------------ masthead
rule(16, 8, 992, 3)
rule(16, 13, 992, 1)
centre(512, 18, "THE WORLD IN ONE DAY", SERIF_B(54), INK)
d.text((16, 76), "NO. 330 - ONE DAY, ONE PAGE", font=SANS_B(10), fill=GREY)
centre(512, 72, "THURSDAY 26 NOVEMBER 2026", SANS_B(20), RED)
d.text((1008, 76), "40 STORIES - 10 REGIONS", font=SANS_B(10), fill=GREY, anchor="ra")
centre(512, 96, "A nor'easter grounds New York's 100th Thanksgiving parade, India marks 18 years since 26/11,", SERIF_I(16), INK)
centre(512, 114, "and Gukesh meets Sindarov in Game 3 of the world title match.", SERIF_I(16), INK)

# stats strip
y = 136
for i, (num, lab) in enumerate(STATS):
    x = 16 + i * 251
    d.rectangle([x, y, x + 241, y + 26], fill=CARD, outline=INK, width=1)
    d.text((x + 10, y + 3), num, font=SERIF_B(19), fill=RED)
    d.text((x + 62, y + 8), lab, font=SANS_B(11), fill=INK)

# numbers strip
y = 166
for i, (num, lab) in enumerate(NUMBERS):
    x = 16 + i * 167
    d.rectangle([x, y, x + 160, y + 34], fill=LIGHT, outline=(200, 190, 170), width=1)
    d.text((x + 8, y + 3), num, font=SERIF_B(17), fill=NAVY)
    d.text((x + 8, y + 22), lab, font=SANS(9), fill=GREY)

# ------------------------------------------------------------ hero
HY = 206
hero = Image.open(os.path.join(HERE, "hero-flux.png")).convert("RGB")
hero = hero.crop((0, 90, 1024, 346)).resize((600, 150), Image.LANCZOS)
img.paste(hero, (16, HY))
d.rectangle([16, HY, 616, HY + 150], outline=INK, width=2)
d.rectangle([16, HY, 86, HY + 20], fill=GOLD)
d.text((22, HY + 3), "100TH", font=SANS_B(12), fill=INK)
d.rectangle([16, HY + 126, 616, HY + 150], fill=(22, 21, 19))
d.text((24, HY + 131), "SIXTH AVENUE, EMPTY ON THANKSGIVING MORNING", font=SANS_B(11), fill=(255, 255, 255))
d.rectangle([16, HY + 100, 250, HY + 126], fill=RED)
d.text((24, HY + 106), "POSTPONED TO SATURDAY", font=SANS_B(12), fill=(255, 255, 255))
hx, hw = 632, 376
d.text((hx, HY + 2), "1  -  NEW YORK  -  WEATHER", font=SANS_B(11), fill=RED)
para(hx, HY + 20, "Macy's 100th Thanksgiving parade postponed to Saturday", SERIF_B(25), hw, lh=28)
para(hx, HY + 106, "A nor'easter brings 60 mph gusts to New York; the parade moves to Saturday, a first in 100 years.", SANS(12), hw, lh=15)
d.text((hx, HY + 138), "SOURCE: REUTERS - WSJ - CNN", font=SANS(9), fill=GREY)
badge(hx + 250, HY + 135, "CONFIRMED", GREEN)

# ------------------------------------------------------------ featured row
FY = 364
for i, (num, kick, head, deck, src, status, kind) in enumerate(FEATURED):
    x = 16 + i * 335
    d.rectangle([x, FY, x + 322, FY + 150], fill=CARD, outline=INK, width=1)
    if kind == "eu":
        scene_eu(x + 1, FY + 1, 320, 64)
    elif kind == "india":
        india = Image.open(os.path.join(HERE, "scene-india-flux.png")).convert("RGB")
        india = india.crop((0, 130, 640, 258)).resize((320, 64), Image.LANCZOS)
        img.paste(india, (x + 1, FY + 1))
        d.rectangle([x + 236, FY + 4, x + 318, FY + 22], fill=RED)
        d.text((x + 242, FY + 7), "18 YEARS", font=SANS_B(10), fill=(255, 255, 255))
    else:
        scene_chess(x + 1, FY + 1, 320, 64)
    d.text((x + 8, FY + 70), num + "  -  " + kick, font=SANS_B(10), fill=RED)
    para(x + 8, FY + 84, head, SERIF_B(17), 306, lh=18, max_lines=2)
    para(x + 8, FY + 120, deck, SANS(10), 306, lh=10, max_lines=2)
    d.text((x + 8, FY + 140), "SOURCE: " + src, font=SANS(8), fill=GREY)
    badge(x + 240, FY + 134, status, GREEN if status != "ONGOING" else NAVY)

# ------------------------------------------------------------ small grid
SY = 520
for i, (num, head, deck, src, status, fn) in enumerate(SMALL):
    col, row = i % 3, i // 3
    x = 16 + col * 335
    y = SY + row * 72
    d.rectangle([x, y, x + 322, y + 68], fill=CARD, outline=INK, width=1)
    fn(x + 1, y + 1, 94, 66)
    d.text((x + 104, y + 4), num + ".", font=SERIF_B(13), fill=RED)
    para(x + 122, y + 4, head, SANS_B(12), 192, lh=13, max_lines=2)
    para(x + 104, y + 30, deck, SANS(10), 210, lh=11, max_lines=2)
    d.text((x + 104, y + 56), "SOURCE: " + src, font=SANS(8), fill=GREY)
    badge(x + 252, y + 53, status, RED if status == "CLAIM" else GREEN)

# ------------------------------------------------------------ map + timeline
MY = 672
d.rectangle([16, MY, 502, MY + 108], fill=CARD, outline=INK, width=1)
d.text((24, MY + 4), "WHERE IT HAPPENED - PINS 1-10", font=SANS_B(11), fill=INK)
d.rectangle([24, MY + 20, 494, MY + 100], fill=OCEAN)
d.polygon([(40, 700), (95, 695), (140, 705), (128, 735), (75, 750), (42, 732)], fill=LAND)
d.polygon([(115, 748), (145, 745), (152, 768), (128, 771), (112, 755)], fill=LAND)
d.polygon([(245, 697), (300, 695), (305, 712), (250, 714)], fill=LAND)
d.polygon([(248, 718), (300, 716), (315, 745), (288, 768), (258, 758), (244, 735)], fill=LAND)
d.polygon([(312, 696), (468, 694), (480, 735), (425, 762), (355, 750), (316, 718)], fill=LAND)
d.polygon([(425, 752), (465, 750), (468, 764), (428, 766)], fill=LAND)
for n, px, py in PINS:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((px, py - 5), str(n), font=SANS_B(9), fill=(255, 255, 255), anchor="ma")

d.rectangle([514, MY, 1008, MY + 108], fill=CARD, outline=INK, width=1)
d.text((522, MY + 4), "THE DAY IN UTC", font=SANS_B(11), fill=INK)
ty = MY + 20
for t, ev in TIMELINE:
    d.text((522, ty), t, font=SANS_B(10), fill=NAVY)
    d.text((592, ty), ev, font=SANS(10), fill=INK)
    ty += 13
d.text((522, ty + 1), "MARKETS, 26 NOV", font=SANS_B(10), fill=INK)
bx = 640
for name, val in MARKETS:
    d.text((bx, ty + 1), name, font=SANS(9), fill=GREY)
    bar_w = int(float(val.strip("+%")) * 14)
    d.rectangle([bx, ty + 12, bx + bar_w, ty + 20], fill=GREEN)
    d.text((bx + bar_w + 4, ty + 11), val, font=SANS_B(9), fill=GREEN)
    bx += 120

# ------------------------------------------------------------ also list
LY = 790
rule(16, LY, 992, 2)
d.text((16, LY + 5), "AND ALSO - STORIES 11-40", font=SANS_B(12), fill=RED)
def also_col(x, items, y0):
    y = y0
    for n, place, head, src in items:
        d.text((x, y), str(n) + ".", font=SANS_B(10), fill=RED)
        d.text((x + 24, y), place + " - " + head, font=SANS(10), fill=INK)
        d.text((x + 462, y), src, font=SANS(9), fill=GREY, anchor="ra")
        y += 10
    return y
also_col(16, ALSO_LEFT, LY + 22)
also_col(514, ALSO_RIGHT, LY + 22)

# ------------------------------------------------------------ date check
DY = 966
d.rectangle([16, DY, 1008, DY + 38], fill=(255, 238, 238), outline=RED, width=1)
d.text((24, DY + 3), "DATE CHECK - THESE ARE NOT 26 NOVEMBER", font=SANS_B(11), fill=RED)
for i, (ev, when) in enumerate(DATE_CHECK):
    col, row = i % 3, i // 3
    x = 24 + col * 330
    y = DY + 18 + row * 11
    d.text((x, y), "x  " + ev + " - " + when, font=SANS(9), fill=INK)

rule(16, 1012, 992, 1)
centre(512, 1016, "Every story here happened or was first reported on Thursday 26 November 2026. Scenes are original illustrations, not photographs.", SANS(8), GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, optimize=True)
print("saved", out, img.size, os.path.getsize(out), "bytes")
