#!/usr/bin/env python3
"""Draw the news-image-20261205 broadsheet (1024x1024, stdlib+PIL render only).

Run: python3 draw.py  -> writes entry.png next to this file.
All artwork is drawn in code; no external images are used.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
TEAL = (14, 90, 86)
GOLD = (176, 124, 20)
GREY = (90, 88, 80)
LIGHT = (233, 226, 208)
SKY = (178, 205, 224)
NIGHT = (24, 38, 66)
SAND = (226, 200, 148)

FD = "/usr/share/fonts/truetype/dejavu"


def f(path, size):
    return ImageFont.truetype(path, size)


SERIF = f(f"{FD}/DejaVuSerif-Bold.ttf", 34)
SERIF_SM = f(f"{FD}/DejaVuSerif-Bold.ttf", 21)
BOLD = lambda s: f(f"{FD}/DejaVuSans-Bold.ttf", s)
REG = lambda s: f(f"{FD}/DejaVuSans.ttf", s)
SERIF_REG = lambda s: f(f"{FD}/DejaVuSerif.ttf", s)


def wrap(d, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill=INK, leading=None, spacing=0):
    lh = leading or int(font.size * 1.25)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh + spacing
    return y


def rule(d, x0, y, x1, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def panel(d, box, fill=(255, 255, 255), outline=INK, width=2):
    d.rectangle(box, fill=fill, outline=outline, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
rule(d, 16, 14, 1008, 3)
d.text((512, 20), "THE WORLD IN ONE DAY", font=SERIF, fill=INK, anchor="mt")
d.text((512, 62), "Saturday 5 December 2026", font=f(f"{FD}/DejaVuSerif-Bold.ttf", 26),
       fill=RED, anchor="mt")
rule(d, 16, 96, 1008, 3)
d.text((512, 100), "32 dated stories  ·  8 regions  ·  world map  ·  UTC timeline  ·  date check",
       font=REG(12), fill=GREY, anchor="mt")

# ---------------------------------------------------------------- hero scenes
def scene_kyiv(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=NIGHT)
    # stars
    for sx, sy in [(20, 15), (60, 30), (120, 12), (180, 28), (250, 14), (300, 35),
                   (90, 45), (210, 48), (150, 22)]:
        d.ellipse([x0 + sx - 2, y0 + sy - 2, x0 + sx + 2, y0 + sy + 2], fill=(255, 255, 200))
    # skyline
    base = y0 + h
    for bx, bw, bh in [(0, 46, 52), (46, 34, 78), (80, 40, 44), (120, 30, 88),
                       (150, 44, 58), (194, 36, 96), (230, 40, 50), (270, 52, 70)]:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(12, 20, 40))
        for wy in range(base - bh + 8, base - 6, 14):
            for wx in range(bx + 6, bx + bw - 6, 12):
                d.rectangle([x0 + wx, wy, x0 + wx + 4, wy + 5], fill=(255, 214, 120))
    # drones + explosions
    for dx, dy in [(70, 22), (160, 16), (250, 26)]:
        d.ellipse([x0 + dx - 3, y0 + dy - 3, x0 + dx + 3, y0 + dy + 3], fill=(255, 80, 60))
    for ex, ey, r in [(120, 62, 14), (235, 58, 11)]:
        for rr, col in [(r, (255, 120, 40)), (r * 2 // 3, (255, 200, 80))]:
            d.ellipse([x0 + ex - rr, y0 + ey - rr, x0 + ex + rr, y0 + ey + rr], fill=col)


def scene_mine(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(250, 214, 150))
    d.ellipse([x0 + w - 62, y0 + 8, x0 + w - 18, y0 + 52], fill=(255, 190, 60))
    # dunes
    d.polygon([(x0, y0 + h), (x0, y0 + h - 42), (x0 + 110, y0 + h - 58),
               (x0 + 220, y0 + h - 40), (x0 + w, y0 + h - 52), (x0 + w, y0 + h)],
              fill=(214, 168, 104))
    # mine headframe
    hx, hy = x0 + 52, y0 + 30
    d.line([(hx, hy + 66), (hx + 26, hy), (hx + 52, hy + 66)], fill=(60, 44, 26), width=5)
    d.line([(hx + 8, hy + 44), (hx + 44, hy + 44)], fill=(60, 44, 26), width=4)
    d.line([(hx + 26, hy), (hx + 26, hy + 66)], fill=(60, 44, 26), width=3)
    d.rectangle([hx + 18, hy - 6, hx + 34, hy + 6], fill=(60, 44, 26))
    # buildings
    d.rectangle([x0 + 150, y0 + h - 46, x0 + 200, y0 + h], fill=(120, 92, 60))
    d.rectangle([x0 + 210, y0 + h - 34, x0 + 252, y0 + h], fill=(140, 108, 70))
    # rescue convoy dots
    for cx in range(x0 + 130, x0 + w - 10, 26):
        d.ellipse([cx, y0 + h - 14, cx + 8, y0 + h - 6], fill=RED)


def scene_court(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 226, 238))
    # flag
    fx, fy = x0 + 14, y0 + 12
    for i in range(7):
        d.rectangle([fx, fy + i * 6, fx + 74, fy + i * 6 + 3],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 30, fy + 24], fill=BLUE)
    # courthouse
    cx0, base = x0 + 110, y0 + h
    d.polygon([(cx0, y0 + 34), (cx0 + 95, y0 + 34), (cx0 + 190, y0 + 34),
               (cx0 + 190, y0 + 44), (cx0, y0 + 44)], fill=(70, 70, 70))
    d.polygon([(cx0 + 8, y0 + 36), (cx0 + 95, y0 + 8), (cx0 + 182, y0 + 36)],
              fill=(96, 96, 96))
    for i in range(4):
        px = cx0 + 22 + i * 44
        d.rectangle([px, y0 + 48, px + 16, base], fill=(200, 196, 186), outline=(70, 70, 70))
    d.rectangle([cx0, base - 6, cx0 + 190, base], fill=(70, 70, 70))


def hero(x0, y0, w, scene, kicker, head, cap):
    panel(d, [x0, y0, x0 + w, y0 + 186], fill=(255, 255, 255))
    scene(x0 + 2, y0 + 2, w - 4, 96)
    d.text((x0 + 10, y0 + 104), kicker, font=BOLD(11), fill=RED)
    text_block(d, x0 + 10, y0 + 120, wrap(d, head, BOLD(15), w - 20), BOLD(15), leading=18)
    text_block(d, x0 + 10, y0 + 156, wrap(d, cap, REG(11), w - 20), REG(11), leading=14)


hero(16, 122, 322, scene_kyiv, "HERO 1 · UKRAINE",
     "KYIV UNDER FIRE",
     "Russian night attack kills 12: 123 drones, 25 missiles; 4 dead in Kyiv and Kaniv.")
hero(351, 122, 322, scene_mine, "HERO 2 · PAKISTAN",
     "SIEGE ENDS AT REKO DIQ",
     "8 hostages dead, all 7 gunmen killed; 1,000 staff evacuated from the copper mine.")
hero(686, 122, 322, scene_court, "HERO 3 · UNITED STATES",
     "FORT HOOD SHOOTER EXECUTED",
     "Nidal Hasan put to death by firing squad — the US military's first execution in 60+ years.")

# ---------------------------------------------------------------- world map
MX0, MY0, MW, MH = 16, 318, 500, 190
panel(d, [MX0, MY0, MX0 + MW, MY0 + MH], fill=(226, 238, 246))
d.text((MX0 + 10, MY0 + 6), "THE WORLD — WHERE IT HAPPENED", font=BOLD(12), fill=BLUE)
d.text((MX0 + MW - 10, MY0 + 6), "numbered stories below", font=REG(10), fill=GREY, anchor="rt")
SEA = (178, 205, 224)
LAND = (196, 214, 176)
OUTL = (90, 110, 90)

def poly(pts, fill=LAND):
    d.polygon([(MX0 + x, MY0 + 30 + y) for x, y in pts], fill=fill, outline=OUTL)

# rough continents (panel-local coords, map area 500x160)
poly([(28, 18), (70, 8), (118, 14), (140, 30), (128, 52), (96, 58), (70, 78),
      (52, 62), (30, 44)])                                   # N America
poly([(92, 88), (122, 84), (138, 108), (124, 140), (104, 132), (90, 108)])  # S America
poly([(240, 24), (258, 14), (276, 20), (282, 32), (268, 42), (250, 44),
      (238, 36)])                                             # Europe
poly([(238, 52), (268, 46), (292, 56), (300, 76), (292, 100), (278, 122),
      (264, 126), (254, 104), (244, 84), (234, 66)])         # Africa
poly([(288, 16), (330, 6), (385, 8), (440, 18), (468, 34), (462, 52),
      (430, 62), (398, 56), (372, 68), (344, 60), (322, 66), (312, 48),
      (296, 34), (286, 26)])                                  # Asia + Arabia
poly([(426, 106), (462, 100), (474, 118), (450, 132), (428, 122)])           # Australia
# UK dot, Japan dot
d.ellipse([MX0 + 228, MY0 + 48, MX0 + 234, MY0 + 54], fill=LAND, outline=OUTL)
d.ellipse([MX0 + 462, MY0 + 62, MX0 + 468, MY0 + 68], fill=LAND, outline=OUTL)

MARKERS = [
    (256, 34, "1"),   # Kyiv
    (322, 60, "2"),   # Hormuz
    (350, 62, "3"),   # Reko Diq
    (62, 62, "4"),    # Fort Hood, Texas
    (244, 88, "5"),   # Gambia
    (264, 92, "6"),   # Nigeria
    (248, 58, "7"),   # Tunisia
    (418, 58, "8"),   # Fujian
    (334, 78, "9"),   # Abu Dhabi
]
for mx, my, n in MARKERS:
    d.ellipse([MX0 + mx - 8, MY0 + 30 + my - 8, MX0 + mx + 8, MY0 + 30 + my + 8],
              fill=RED, outline=(255, 255, 255), width=2)
    d.text((MX0 + mx, MY0 + 30 + my), n, font=BOLD(10), fill=(255, 255, 255), anchor="mm")
d.text((MX0 + 10, MY0 + MH - 16), "1 Kyiv   2 Hormuz   3 Reko Diq   4 Texas   5 Gambia   6 Nigeria   7 Tunisia   8 Fujian   9 Abu Dhabi",
       font=REG(9), fill=INK)

# ---------------------------------------------------------------- UTC timeline
TX0, TY0, TW, TH = 528, 318, 480, 190
panel(d, [TX0, TY0, TX0 + TW, TY0 + TH], fill=(255, 255, 255))
d.text((TX0 + 10, TY0 + 6), "THE DAY IN FIVE MOMENTS  (UTC, approx.)", font=BOLD(12), fill=BLUE)
MOMENTS = [
    ("00:30", "Russia's overnight attack on Ukraine under way — 123 drones, 25 missiles."),
    ("07:00", "US F-16 goes down near the Strait of Hormuz; the pilot is rescued."),
    ("11:00", "Reko Diq mine siege ends in Pakistan after a day-long standoff."),
    ("15:13", "Isack Hadjar takes his first F1 pole at the Abu Dhabi season finale."),
    ("19:00", "Fort Hood gunman Nidal Hasan is executed by firing squad in Texas."),
]
y = TY0 + 30
for t, txt in MOMENTS:
    d.ellipse([TX0 + 12, y + 2, TX0 + 22, y + 12], fill=RED)
    d.text((TX0 + 30, y - 2), t, font=BOLD(12), fill=RED)
    text_block(d, TX0 + 92, y - 2, wrap(d, txt, REG(11), TW - 106), REG(11), leading=13)
    y += 30
    if t != "19:00":
        d.line([(TX0 + 17, y - 16), (TX0 + 17, y - 4)], fill=GREY, width=2)

# ---------------------------------------------------------------- by the numbers
NY0 = 516
panel(d, [16, NY0, 1008, NY0 + 40], fill=(26, 26, 26))
NUMBERS = [
    ("12", "killed in Ukraine strikes"),
    ("123", "drones in the night attack"),
    ("8", "hostages dead at Reko Diq"),
    ("12,500", "Ebola cases in Africa"),
    ("1:23.956", "Hadjar's first F1 pole"),
    ("−0.8%", "Dow Jones on the day"),
]
seg = (1008 - 16) / len(NUMBERS)
for i, (num, lab) in enumerate(NUMBERS):
    cx = 16 + seg * i + seg / 2
    d.text((cx, NY0 + 3), num, font=BOLD(15), fill=(255, 214, 120), anchor="mt")
    d.text((cx, NY0 + 22), lab, font=REG(9), fill=(240, 240, 240), anchor="mt")

# ---------------------------------------------------------------- story columns
SY0 = 564

def mini_icon(kind, x, y, s=18):
    """Tiny drawn spot icon in a header band."""
    if kind == "ball":
        d.ellipse([x, y, x + s, y + s], fill=(255, 255, 255), outline=INK, width=2)
        d.polygon([(x + s/2, y + 3), (x + s - 4, y + s/2), (x + s/2, y + s - 3),
                   (x + 4, y + s/2)], fill=INK)
    elif kind == "car":
        d.rectangle([x + 1, y + 9, x + s - 1, y + 14], fill=RED)
        d.polygon([(x + 5, y + 9), (x + 8, y + 4), (x + 13, y + 4), (x + 15, y + 9)], fill=RED)
        d.ellipse([x + 3, y + 13, x + 7, y + 17], fill=INK)
        d.ellipse([x + 12, y + 13, x + 16, y + 17], fill=INK)
    elif kind == "rocket":
        d.polygon([(x + 9, y), (x + 13, y + 10), (x + 9, y + 14), (x + 5, y + 10)], fill=BLUE)
        d.polygon([(x + 9, y + 14), (x + 12, y + 18), (x + 6, y + 18)], fill=(255, 160, 40))
    elif kind == "ship":
        d.polygon([(x + 1, y + 10), (x + s - 1, y + 10), (x + s - 4, y + 16), (x + 4, y + 16)], fill=TEAL)
        d.rectangle([x + 8, y + 2, x + 10, y + 10], fill=INK)
        d.polygon([(x + 10, y + 2), (x + 16, y + 8), (x + 10, y + 8)], fill=(255, 255, 255))
    elif kind == "swim":
        d.ellipse([x + 4, y + 2, x + 10, y + 8], fill=(255, 190, 140))
        d.line([(x + 2, y + 12), (x + 16, y + 12)], fill=BLUE, width=2)
        d.line([(x + 4, y + 16), (x + 14, y + 16)], fill=BLUE, width=2)
    elif kind == "chip":
        d.rectangle([x + 4, y + 4, x + s - 4, y + s - 4], fill=INK)
        d.rectangle([x + 7, y + 7, x + s - 7, y + s - 7], fill=(255, 214, 120))
    elif kind == "flame":
        d.polygon([(x + 9, y + 1), (x + 15, y + 10), (x + 12, y + 16), (x + 6, y + 16),
                   (x + 3, y + 10)], fill=(255, 120, 30))
    elif kind == "box":
        d.rectangle([x + 2, y + 6, x + s - 2, y + s - 2], fill=(255, 255, 255), outline=INK, width=2)
        d.line([(x + 2, y + 6), (x + s - 2, y + s - 2)], fill=RED, width=2)
        d.line([(x + s - 2, y + 6), (x + 2, y + s - 2)], fill=RED, width=2)
    elif kind == "star":
        d.polygon([(x + 9, y), (x + 11, y + 6), (x + 18, y + 6), (x + 13, y + 11),
                   (x + 15, y + 18), (x + 9, y + 14), (x + 3, y + 18), (x + 5, y + 11),
                   (x, y + 6), (x + 7, y + 6)], fill=GOLD)


COLS = [
    ("EUROPE & UKRAINE", ["rocket", "ball", "box"], [
        ("Kyiv hit overnight", "12 killed as Russia fires 123 drones and 25 missiles at Ukraine."),
        ("Dam damaged", "a key Dnipro dam at Kharkiv is hit in the same night attack."),
        ("Talks plea", "EU, NATO and Ukraine urge Russia to name a date for peace talks."),
        ("Transcript row", "Russia summons UK and French envoys over an alleged Macron–Burnham call transcript."),
        ("Belgium talks", "PM De Wever calls coalition negotiations for Monday to avoid collapse."),
        ("AfD milestone", "Germany's AfD seeks its first state premier, in Saxony-Anhalt."),
        ("Visa cut", "France will halve tourist visas for Russians between 2025 and 2027."),
        ("Malm deported", "France deports Swedish climate academic Andreas Malm after overnight detention."),
        ("MI6 warning", "MI6 chief warns of \u201cpotentially catastrophic\u201d AI risks; urges West–China cooperation."),
        ("United delayed", "fan blockade at Carrington delays Man Utd v Coventry by 95 minutes."),
        ("Inter fightback", "Inter recover from 3–0 down to draw 4–4 at promoted Frosinone."),
    ]),
    ("MIDDLE EAST & AFRICA", ["ship", "box", "flame"], [
        ("Hormuz claim", "Iran's Revolutionary Guard says five tankers were hit near Hormuz — claim unverified."),
        ("F-16 down", "US F-16 crashes near the Strait of Hormuz; pilot rescued with a drone boat's help."),
        ("Saudi response", "Riyadh announces a military response after a Houthi missile hits a Saudi port pier."),
        ("Gaza floods", "heavy rain floods Gaza tent camps; WHO warns meningitis cases are four times higher."),
        ("Lebanon protests", "Hezbollah leader announces protests over a Lebanon explosives case referral."),
        ("Gambia votes", "Gambians vote for president; polls close, count under way, results due Sunday."),
        ("Plateau attack", "gunmen kill at least 50 in villages in Nigeria's Plateau State."),
        ("Ebola toll", "Ebola cases pass 12,500 with 6,166 deaths, Africa CDC reports."),
        ("South Sudan", "voter registration closes with 2,862,400 registered, preliminary figures say."),
        ("Tunisia boat", "at least 23 migrants, four of them children, die as a boat sinks off Tunisia."),
    ]),
    ("ASIA, AMERICAS, TECH & SPORT", ["star", "chip", "swim"], [
        ("Reko Diq siege ends", "8 hostages dead, all 7 gunmen killed; 1,000 staff evacuated from the mine."),
        ("Fujian fire", "truck fire in a Fujian expressway tunnel kills 26, Chinese state media say."),
        ("Asteroid sample", "China's Tianwen-2 collects samples from asteroid 2016 HO3, the smallest body ever sampled."),
        ("India rates", "India raises interest rates by 50 basis points."),
        ("Researcher freed", "Chinese Princeton researcher released from ICE detention after a judge's ruling."),
        ("Subway attack", "Chinese immigrant chef dies after a New York subway attack; a 12-year-old is among those charged."),
        ("Bolton jailed", "former US national security adviser John Bolton sentenced to six months in prison."),
        ("Waltz named", "Trump names UN ambassador Mike Waltz as White House press secretary from 1 January."),
        ("Holiday pardon", "Trump posthumously pardons jazz singer Billie Holiday over a drug conviction."),
        ("Nvidia filing", "Nvidia misses its SEC quarterly filing deadline amid an inquiry involving its CEO."),
        ("Records fall", "Marchand breaks the 400m medley world record; Douglass lowers the 50m freestyle mark twice."),
    ]),
]

n = 0
for ci, (title, icons, stories) in enumerate(COLS):
    cx = 16 + ci * 334
    cw = 322
    d.text((cx, SY0), title, font=BOLD(12), fill=RED)
    ix = cx + cw - 66
    for ic in icons:
        mini_icon(ic, ix, SY0 - 2)
        ix += 22
    rule(d, cx, SY0 + 20, cx + cw, 2, fill=RED)
    y = SY0 + 28
    for lead, body in stories:
        n += 1
        full = f"{n}. {lead} — {body}"
        lines = wrap(d, full, REG(11), cw - 4)[:2]
        # bold the lead-in on the first line
        lead_txt = f"{n}. {lead} — "
        d.text((cx, y), lead_txt, font=BOLD(11), fill=INK)
        rest = lines[0][len(lead_txt):] if lines and lines[0].startswith(lead_txt) else ""
        d.text((cx + d.textlength(lead_txt, font=BOLD(11)), y), rest, font=REG(11), fill=INK)
        if len(lines) > 1:
            d.text((cx, y + 14), lines[1], font=REG(11), fill=INK)
        y += 33
    assert y <= 962, (title, y)

# ---------------------------------------------------------------- footer / date check
FY0 = 966
panel(d, [16, FY0, 1008, 1018], fill=(255, 255, 255), outline=RED, width=2)
d.text((28, FY0 + 5), "✓  DATE CHECK", font=BOLD(12), fill=RED)
text_block(d, 28, FY0 + 22,
           wrap(d, "Every story above is an event of Saturday 5 December 2026, verified against reporting dated that day. "
                   "Claims not yet verified are labelled as claims (Hormuz tankers). Sources: Reuters · AP · FIA · BBC · "
                   "Africa CDC · Al Jazeera · SCMP · Global Fund.",
                REG(10), 1008 - 56), REG(10), leading=13)

img.save(OUT, optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes;", n, "stories")
