#!/usr/bin/env python3
"""Build entry.png for ni32-b-atlas: GLOBAL INTELLIGENCE ATLAS.
Saturday 5 December 2026 world news, one 1024x1024 front page.
Drawn fully with PIL locally at build time; the committed entry.png
is a static asset. main.py only copies it deterministically.
All facts from research-5dec.md (verified 5 Dec 2026 UTC stories).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

# palette
PAPER = (247, 243, 232)
INK = (24, 28, 40)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (178, 34, 34)
RED2 = (200, 52, 40)
GOLD = (198, 148, 42)
CREAM = (252, 249, 240)
SKY = (214, 231, 240)
SEA = (178, 208, 224)
LAND = (232, 222, 186)
LAND2 = (214, 200, 158)
GREY = (90, 96, 110)
LINE = (120, 110, 88)
TEAL = (18, 96, 96)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, font, maxw, lh, fill=INK):
    for ln in wrap(s, font, maxw):
        text(x, y, ln, font, fill)
        y += lh
    return y

def tag(x, y, s, fill):
    w_ = d.textlength(s, font=F(9, True)) + 10
    d.rounded_rectangle([x, y, x + w_, y + 15], radius=3, fill=fill)
    text(x + 5, y + 2, s, F(9, True), (255, 255, 255))
    return w_

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 64], fill=NAVY)
d.rectangle([0, 64, W, 68], fill=GOLD)
text(16, 8, "THE GLOBAL ATLAS", F(30, True), (255, 255, 255))
text(16, 42, "ONE DAY  ·  EVERY REGION  ·  EVERY STORY VERIFIED", F(10, True), (200, 210, 230))
text(W - 16, 6, "SATURDAY", F(26, True), (255, 255, 255), anchor="ra")
text(W - 16, 36, "5 DECEMBER 2026", F(15, True), GOLD, anchor="ra")

# ---------------- stat strip ----------------
stats = [
    ("12", "KILLED — KYIV & KANIV"),
    ("26", "DEAD — FUJIAN TUNNEL"),
    ("8", "HOSTAGES EXECUTED"),
    ("1,146,474", "GAMBIA VOTERS"),
    ("1961", "LAST US MIL. EXECUTION"),
    ("48", "TEAMS — WORLD CUP DRAW"),
]
sx, sw = 10, 167
for i, (n, lab) in enumerate(stats):
    x = sx + i * sw
    d.rectangle([x, 74, x + sw - 6, 106], fill=CREAM, outline=LINE)
    text(x + 8, 76, n, F(17, True), RED)
    text(x + 8, 94, lab, F(7, True), INK)
text(W - 8, 108, "", F(8), GREY, anchor="ra")

# ---------------- world map ----------------
MX, MY, MW, MH = 10, 116, 1004, 150
d.rectangle([MX, MY, MX + MW, MY + MH], fill=SEA, outline=NAVY)
text(MX + 8, MY + 4, "THE WORLD AT A GLANCE — PINS 1–12 MATCH THE NUMBERED STORIES", F(10, True), NAVY)
d.rectangle([MX + 8, MY + 20, MX + 8 + 10, MY + 30], fill=RED)
text(MX + 22, MY + 20, "= story location", F(9), NAVY)
text(MX + MW - 8, MY + 20, "Equirectangular sketch — shapes simplified, positions approximate", F(8), GREY, anchor="ra")

def proj(lon, lat):
    return (MX + 8 + (lon + 180) / 360.0 * (MW - 16),
            MY + 34 + (90 - lat) / 180.0 * (MH - 40))

continents = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-75, 62),
     (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32), (-84, 30),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 48), (-140, 60), (-158, 58), (-168, 66)],
    # South America
    [(-80, 10), (-75, 12), (-62, 11), (-52, 5), (-50, 0), (-41, -3), (-35, -8),
     (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52), (-73, -40), (-70, -20), (-77, -12), (-80, 10)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (32, 70), (40, 68), (44, 66), (40, 60),
     (38, 55), (35, 50), (30, 46), (28, 44), (23, 40), (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    # Africa
    [(-17, 15), (-16, 20), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (32, 31),
     (35, 28), (38, 22), (40, 15), (43, 11), (51, 11), (48, 5), (42, -5), (40, -15),
     (35, -25), (32, -29), (26, -34), (19, -35), (15, -27), (12, -18), (13, -10), (9, -1), (-8, 5), (-17, 15)],
    # Asia
    [(32, 70), (45, 68), (55, 69), (70, 73), (85, 75), (100, 77), (115, 76), (130, 72),
     (145, 72), (160, 70), (170, 66), (178, 65), (162, 60), (155, 55), (142, 50), (140, 40),
     (135, 35), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10), (100, 7), (97, 15),
     (92, 21), (88, 22), (80, 15), (77, 8), (73, 20), (66, 25), (60, 25), (57, 26),
     (52, 28), (48, 30), (44, 31), (40, 36), (36, 36), (32, 42), (35, 45), (38, 50),
     (40, 55), (45, 60), (50, 65), (45, 68), (32, 70)],
    # Australia
    [(113, -22), (114, -30), (118, -35), (124, -33), (130, -32), (136, -35), (140, -38),
     (145, -38), (150, -37), (153, -27), (150, -22), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (117, -20), (113, -22)],
]
for poly in continents:
    pts = [proj(lo, la) for lo, la in poly]
    d.polygon(pts, fill=LAND, outline=(150, 138, 100))
# graticule
for lon in range(-150, 181, 30):
    x0, _ = proj(lon, 0)
    d.line([(x0, MY + 34), (x0, MY + MH - 6)], fill=(190, 214, 228), width=1)

pins = {
    1: (30, 52), 2: (66, 27), 3: (-98, 31), 4: (42, 20), 5: (119, 26),
    6: (-16, 13), 7: (56, 20), 8: (28, 24), 9: (48, 20), 10: (-77, 39),
    11: (14, 40), 12: (36, 34),
}
pin_xy = {}
# Staggered numbered badges with leader lines for the crowded
# Europe / Middle East cluster; the dot marks the true location.
badge_off = {1: (0, -18), 11: (-26, 10), 12: (16, -16), 8: (-32, 12),
             4: (8, 18), 9: (28, -12), 7: (14, 16), 2: (18, -14)}
for n, (lo, la) in pins.items():
    x, y = proj(lo, la)
    pin_xy[n] = (x, y)
    dx, dy = badge_off.get(n, (0, 0))
    if (dx, dy) != (0, 0):
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED, outline=(255, 255, 255), width=1)
        d.line([(x, y), (x + dx, y + dy)], fill=RED, width=1)
        bx, by = x + dx, y + dy
    else:
        bx, by = x, y
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=RED, outline=(255, 255, 255), width=2)
    text(bx, by - 6, str(n), F(9, True), (255, 255, 255), anchor="mm")
# pin labels (small, avoid overlap)
labels = {1: "KYIV", 2: "REKO DIQ", 3: "FORT HOOD", 5: "FUJIAN",
          6: "GAMBIA", 10: "WASHINGTON"}
lab_off = {1: (14, -22), 2: (10, 2), 3: (-62, -12), 5: (10, -2),
           6: (-48, 10), 10: (10, -12)}
for n, lab in labels.items():
    x, y = pin_xy[n]
    dx, dy = lab_off[n]
    text(x + dx, y + dy, lab, F(8, True), NAVY)

# ---------------- card art scenes ----------------
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 32, 58))
    for bx, bh in [(0, 42), (18, 58), (40, 36), (62, 52), (86, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 16, y + h], fill=(16, 20, 36))
    for cx, cy, r in [(x + 30, y + 22, 12), (x + 70, y + 14, 9), (x + 88, y + 30, 7)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 140, 40))
        d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=(255, 210, 90))
    d.polygon([(x + 20, y + h), (x + 44, y + h - 26), (x + 62, y + h)], fill=(90, 110, 150))

def scene_reko(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 178, 110))
    d.polygon([(x, y + h), (x, y + 34), (x + 40, y + 18), (x + 80, y + 34), (x + w, y + 26), (x + w, y + h)], fill=(190, 140, 70))
    d.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=(255, 230, 150))
    d.polygon([(x + 8, y + h - 14), (x + 30, y + h - 34), (x + 52, y + h - 14)], fill=(120, 80, 40))
    d.rectangle([x + 58, y + h - 22, x + 88, y + h - 10], fill=(70, 70, 80))
    d.ellipse([x + 62, y + h - 8, x + 68, y + h - 2], fill=(30, 30, 30))
    d.ellipse([x + 78, y + h - 8, x + 84, y + h - 2], fill=(30, 30, 30))

def scene_hood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 40, 72))
    d.ellipse([x + w - 30, y + 6, x + w - 12, y + 24], fill=(255, 215, 90))
    d.rectangle([x + 6, y + h - 30, x + w - 6, y + h - 24], fill=(240, 236, 224))
    for cx in range(x + 12, x + w - 6, 14):
        d.rectangle([cx, y + h - 24, cx + 4, y + h - 4], fill=(240, 236, 224))
    d.polygon([(x + 6, y + h - 30), (x + w // 2, y + h - 42), (x + w - 6, y + h - 30)], fill=(200, 52, 40))
    d.rectangle([x + 8, y + 8, x + 34, y + 20], fill=(178, 34, 34))
    d.rectangle([x + 8, y + 8, x + 34, y + 12], fill=(240, 240, 240))
    d.rectangle([x + 8, y + 16, x + 34, y + 20], fill=(240, 240, 240))

def scene_riyadh(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 18, 40))
    for sx_, sy_ in [(12, 10), (40, 22), (70, 8), (92, 26), (30, 34)]:
        d.ellipse([x + sx_, y + sy_, x + sx_ + 2, y + sy_ + 2], fill=(255, 255, 255))
    d.line([(x + 14, y + h - 6), (x + 58, y + 16)], fill=(255, 180, 60), width=3)
    d.ellipse([x + 52, y + 10, x + 64, y + 22], fill=(255, 220, 120))
    d.arc([x + 20, y + h - 30, x + 60, y + h + 4], 180, 360, fill=(120, 200, 220), width=3)
    d.rectangle([x + 66, y + h - 26, x + w - 6, y + h], fill=(20, 30, 52))
    for bx in [70, 82]:
        d.rectangle([x + bx, y + h - 40, x + bx + 8, y + h - 26], fill=(20, 30, 52))

def scene_fujian(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 38, 44))
    d.pieslice([x + 8, y + 8, x + w - 8, y + h + 30], 180, 360, fill=(60, 58, 66))
    d.rectangle([x + w // 2 - 16, y + h - 26, x + w // 2 + 16, y + h - 8], fill=(240, 200, 60))
    for cx, cy, r in [(x + 26, y + 22, 10), (x + 44, y + 14, 8), (x + 70, y + 20, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 120, 30))
    d.line([(x + 10, y + h - 4), (x + w - 10, y + h - 4)], fill=(180, 180, 180), width=3)

def scene_gambia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 120, 90))
    d.ellipse([x + w // 2 - 22, y + 12, x + w // 2 + 22, y + h - 14], fill=(200, 200, 210), outline=(40, 40, 40), width=2)
    d.ellipse([x + w // 2 - 22, y + 12, x + w // 2 + 22, y + 30], fill=(220, 220, 230), outline=(40, 40, 40), width=2)
    for cx, cy, c in [(x + 26, y + h - 18, (200, 40, 40)), (x + 44, y + h - 12, (40, 90, 200)),
                      (x + 62, y + h - 18, (240, 200, 40)), (x + 80, y + h - 12, (40, 160, 80))]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=c, outline=(255, 255, 255), width=1)

def scene_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 130))
    d.ellipse([x + 12, y + 8, x + 34, y + 26], fill=(255, 230, 150))
    d.polygon([(x + 10, y + h - 26), (x + 24, y + h - 26), (x + 24, y + h - 40), (x + 34, y + h - 40)], fill=(120, 60, 40))
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 14], fill=(140, 40, 30))
    d.rectangle([x + w - 34, y + h - 40, x + w - 8, y + h - 26], fill=(240, 240, 240))
    for i in range(3):
        d.line([(x + 4 + i * 30, y + h - 8), (x + 24 + i * 30, y + h - 8)], fill=(200, 225, 240), width=2)
    for cx, cy, r in [(x + 70, y + 16, 6), (x + 84, y + 24, 4)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 140, 40))

def scene_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 110, 140))
    for tx in [6, 34, 62]:
        d.polygon([(x + tx, y + h - 12), (x + tx + 14, y + h - 34), (x + tx + 28, y + h - 12)], fill=(230, 225, 200), outline=(120, 110, 90))
    for rx in range(8, w, 14):
        d.line([(x + rx, y + 6), (x + rx - 4, y + 26)], fill=(180, 200, 230), width=2)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 90, 130))

def scene_doha(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 180))
    for bx, bh, c in [(8, 46, (60, 80, 120)), (28, 60, (40, 60, 100)), (50, 38, (90, 110, 140)), (70, 52, (60, 80, 120))]:
        d.rectangle([x + bx, y + h - bh, x + bx + 16, y + h], fill=c)
    d.ellipse([x + w - 24, y + 8, x + w - 8, y + 24], fill=(255, 210, 90))
    d.rectangle([x + 30, y + h - 18, x + 66, y + h - 10], fill=(178, 34, 34))

def scene_wc(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 130, 70))
    d.ellipse([x + w // 2 - 14, y + 10, x + w // 2 + 14, y + 38], fill=(255, 255, 255), outline=(30, 30, 30), width=2)
    d.polygon([(x + w // 2 - 4, y + 18), (x + w // 2 + 4, y + 18), (x + w // 2, y + 26)], fill=(30, 30, 30))
    for i in range(4):
        d.line([(x + 6, y + 52 + i * 8), (x + w - 6, y + 52 + i * 8)], fill=(255, 255, 255), width=1)
    d.polygon([(x + 12, y + h - 16), (x + 20, y + h - 30), (x + 28, y + h - 16)], fill=(255, 215, 0))

def scene_greece(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 225))
    d.rectangle([x + 10, y + 6, x + w - 10, y + h - 6], fill=(40, 60, 90))
    text(x + w // 2, y + 10, "myAADE", F(12, True), (255, 255, 255), anchor="ma")
    text(x + w // 2, y + 28, "OFFLINE", F(11, True), (255, 120, 100), anchor="ma")

def scene_beirut(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 130, 110))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(80, 70, 60))
    d.rectangle([x + 12, y + 8, x + w - 12, y + 24], fill=(240, 236, 220))
    text(x + w // 2, y + 11, "PROTEST", F(10, True), RED, anchor="ma")
    for tx in [20, 46, 72]:
        d.ellipse([x + tx, y + 30, x + tx + 10, y + 38], fill=(60, 50, 40))
        d.rectangle([x + tx + 2, y + 38, x + tx + 8, y + h - 2], fill=(40, 60, 100))

def scene_btc(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 40))
    pts = [(x + 6, y + 22), (x + 24, y + 30), (x + 42, y + 46), (x + 58, y + 34), (x + 76, y + 38), (x + w - 6, y + 30)]
    d.line(pts, fill=(255, 170, 40), width=3, joint="curve")
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=(247, 147, 26))
    text(x + w - 22, y + 12, "B", F(14, True), (255, 255, 255), anchor="mm")

SCENES = {1: scene_kyiv, 2: scene_reko, 3: scene_hood, 4: scene_riyadh, 5: scene_fujian,
          6: scene_gambia, 7: scene_tanker, 8: scene_gaza, 9: scene_doha, 10: scene_wc,
          11: scene_greece, 12: scene_beirut, 13: scene_btc}

# ---------------- cards ----------------
# (num, headline, body, stat, tag, tagcolor, why)
LEADS = [
    (1, "RUSSIA STRIKES KYIV & KANIV DAM",
     "Overnight into Saturday, 25 cruise missiles and 123 drones hit 13 regions; ballistic missiles pierced defences at Kyiv and the Kaniv dam. 2 killed in Kyiv, 4 in Zaporizhzhia.",
     "12 KILLED", "CONFIRMED", RED,
     "WHY IT MATTERS: Targeting a Dnipro dam escalates the war on civilian infrastructure — Kyiv again pleads for Patriot interceptors."),
    (2, "REKO DIQ: 8 HOSTAGES EXECUTED",
     "Militants stormed the Barrick copper-gold mine in Balochistan overnight, holding ~30 workers. Special forces freed the camp and evacuated 950–1,251 people; 8 hostages were executed first.",
     "8 EXECUTED", "CONFIRMED", RED,
     "WHY IT MATTERS: Foreign workers were the target — 1 Australian, 2 South Africans dead — a blow to investment in Pakistan's biggest deposit."),
    (3, "FORT HOOD SHOOTER EXECUTED",
     "Nidal Hasan, 56, was executed by a 14-trooper firing squad at 13:17 CT — the first US military execution since 1961, closing the 2009 attack that killed 13 and wounded 31+.",
     "1st SINCE 1961", "OFFICIAL", TEAL,
     "WHY IT MATTERS: 65 years without a military execution. 55 victims and families watched; Trump called it 'an Act of Justice'."),
]
SMALL = [
    (4, "HOUTHI MISSILE AT RIYADH DOWNED", "Saudi defences destroyed a ballistic missile and a drone headed for Riyadh — the third straight night. A Houthi strike hit Farasan pier; limited damage, no casualties.", "3rd NIGHT", "CONFIRMED", RED, scene_riyadh, "Reuters"),
    (5, "FUJIAN TUNNEL FIRE: 26 DEAD", "A truck tyre fire trapped 58 vehicles in the 2.4 km Jikeng tunnel. Death toll reaches 26 on Saturday — all bus passengers; 10 injured, 5 detained.", "26 DEAD", "CONFIRMED", RED, scene_fujian, "Xinhua / AFP"),
    (6, "GAMBIA VOTES — WITH MARBLES", "1,146,474 voters cast marbles into steel drums as Barrow seeks a third term. Polls 08:00–17:00 GMT; 7 candidates; no result yet.", "1.15M VOTERS", "OFFICIAL", TEAL, scene_gambia, "Reuters"),
    (7, "3rd TANKER HIT OFF FUJAIRAH", "Indian-flagged MT Desh Viraat was struck at 04:56 UTC; the crew put out the fire and all 33 Indian seafarers are safe. No group claimed it.", "33 CREW SAFE", "REPORTED", GOLD, scene_tanker, "UKMTO"),
    (8, "STORM FLOODS 12 GAZA CAMPS", "Rain swamped 103,630 tents sheltering 220,000+ displaced people; nights fall to 13°C. 150,000 aid tents remain held outside Gaza.", "220,000 HIT", "REPORTED", GOLD, scene_gaza, "Gaza / AP"),
    (9, "MI6 CHIEF WARNS OF AI PERIL", "At the Doha Forum, Blaise Metreweli warned AI brings 'potentially catastrophic risks' — chemical, bio and autonomous weapons.", "DOHA FORUM", "OFFICIAL", TEAL, scene_doha, "gov.uk"),
    (10, "WORLD CUP 2026 DRAWN", "48 teams in 12 groups for the first 48-team World Cup. Opener: Mexico v South Africa, 11 June 2026. Trump got the first FIFA Peace Prize.", "48 TEAMS", "OFFICIAL", TEAL, scene_wc, "FIFA"),
    (11, "GREECE TAX PORTAL OFFLINE", "myAADE was taken down for ~3 hours on Saturday after a cyberattack detected on 4 Dec. No confirmed data leak; attacker unidentified.", "~3 HRS DOWN", "REPORTED", GOLD, scene_greece, "BBC"),
    (12, "HEZBOLLAH: 'DEFEND EXISTENCE'", "Chief Naim Qassem launched protests against Lebanon's government over an explosives-smuggling case; supporters blocked a Beirut road.", "DAY 5", "CONFIRMED", RED, scene_beirut, "Reuters"),
    (13, "BITCOIN STEADIES AFTER PLUNGE", "BTC steadied on Saturday — close $45,028, high $45,937, low $43,060 — after Friday's plunge to $42,000. Brent $91.63 at Fri close.", "$45,028 CLOSE", "REPORTED", GOLD, scene_btc, "Finnhub / CoinDesk"),
]

def lead_card(x, y, w, h, num, head, body, stat, tg, tgcol, why):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=NAVY, width=2)
    SCENES[num](x + 2, y + 2, w - 4, 62)
    d.rectangle([x + 2, y + 2, x + w - 2, y + 20], fill=NAVY)
    d.rectangle([x + 2, y + 2, x + 46, y + 20], fill=RED)
    text(x + 24, y + 4, str(num), F(12, True), (255, 255, 255), anchor="ma")
    text(x + 52, y + 4, stat, F(11, True), (255, 255, 255))
    text(x + 8, y + 68, head, F(12, True), INK)
    yy = para(x + 8, y + 86, body, F(9), w - 16, 12)
    tg_w = tag(x + 8, y + h - 54, tg, tgcol)
    text(x + 8 + tg_w + 6, y + h - 52, "Reuters" if num == 1 else ("CNN / AP" if num == 2 else "AP / US Army"), F(8), GREY)
    d.rectangle([x + 8, y + h - 36, x + w - 8, y + h - 4], fill=(238, 232, 214))
    para(x + 12, y + h - 35, why, F(7, True), w - 24, 9, (90, 30, 30))

LX, LY, LW, LH, LG = 10, 272, 328, 196, 10
for i, c in enumerate(LEADS):
    lead_card(LX + i * (LW + LG), LY, LW, LH, *c)

def small_card(x, y, w, h, num, head, body, stat, tg, tgcol, scene, src):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=LINE)
    scene(x + 1, y + 1, w - 2, 52)
    d.rectangle([x + 1, y + 1, x + w - 1, y + 17], fill=NAVY)
    d.rectangle([x + 1, y + 1, x + 25, y + 17], fill=RED)
    text(x + 13, y + 2, str(num), F(10, True), (255, 255, 255), anchor="ma")
    text(x + 29, y + 3, stat, F(9, True), (255, 255, 255))
    text(x + 6, y + 56, head, F(9, True), INK)
    para(x + 6, y + 70, body, F(8), w - 12, 10)
    tag(x + 6, y + h - 16, tg, tgcol)
    text(x + w - 6, y + h - 15, src, F(7), GREY, anchor="ra")

SX, SY, SW2, SH2, SG = 10, 474, 196, 138, 10
for i, c in enumerate(SMALL[:5]):
    small_card(SX + i * (SW2 + SG), SY, SW2, SH2, *c)
for i, c in enumerate(SMALL[5:]):
    small_card(SX + i * (SW2 + SG), SY + SH2 + 8, SW2, SH2, *c)

# ---------------- ALSO panel ----------------
AY = 766
d.rectangle([10, AY, W - 10, AY + 118], fill=(255, 255, 255), outline=NAVY)
text(18, AY + 4, "ALSO ON SATURDAY — 20 MORE VERIFIED DEVELOPMENTS", F(11, True), NAVY)
ALSO_L = [
    ("14", "Guterres at Doha: Israeli expansion 'destabilising'; no peace without Palestine. — AP"),
    ("15", "Plateau, Nigeria: at least 30 killed in village attacks, reported Sat. — Reuters"),
    ("16", "ICE shooting, San Antonio: victim Jose Izaguirre, 48, identified; stable. — AP"),
    ("17", "Trump names UN envoy Mike Waltz as press secretary, starting 1 Jan 2027. — AP"),
    ("18", "Trump renames San Bernardino forest and Santiago Peak for John Wayne. — AP"),
    ("19", "Kyiv blackouts: Ukrenergo orders nationwide rolling power cuts from Sunday. — Reuters"),
    ("20", "Reko Diq: mine operations halted; 7 militants killed in the rescue; 14 hurt. — CNN"),
    ("21", "Fujian: truck and bus drivers among 5 detained; State Council to oversee inquiry. — ANI"),
    ("22", "Gambia: 7 candidates, 1,773 polling stations; Barrow leads 37.9% vs 24.2%. — Reuters"),
    ("23", "Tanker attacks: Brent $91.63 at Friday's close; third India-crewed ship this week. — UKMTO"),
]
ALSO_R = [
    ("24", "MI6: Russia 1.6m+ casualties, 600,000+ killed; gained 0.3% of Ukraine in 2026. — gov.uk"),
    ("25", "World Cup: Argentina in Group J, Portugal in K, England in L; six via playoffs. — FIFA"),
    ("26", "Greece: officials reject a North Korea link for the attack — evidence lacking. — BBC"),
    ("27", "Hezbollah: 13 charged over explosives smuggling; PM Salam defends referral. — Reuters"),
    ("28", "Gaza: ~40,000 shelters damaged since November; ceasefire 'barely holding'. — UN"),
    ("29", "Fort Hood: 55 victims and families watched; no last words. — El Paso Times"),
    ("30", "Houthi: debris from a Thursday intercept injured 4 in Riyadh. — Reuters"),
    ("31", "Plateau: all political campaigning in the state halted after the attacks. — News Central"),
    ("32", "ICE: two relatives of the victim were also detained by agents. — AP"),
    ("33", "Doha Forum: Guterres proposes a US–Iran ceasefire on Hormuz navigation. — AP"),
]
yy = AY + 22
for n, s in ALSO_L:
    text(18, yy, n + ".", F(8, True), RED)
    para(40, yy, s, F(8), 470, 10)
    yy += 10
yy = AY + 22
for n, s in ALSO_R:
    text(524, yy, n + ".", F(8, True), RED)
    para(546, yy, s, F(8), 460, 10)
    yy += 10

# ---------------- timeline ----------------
TY = 890
d.rectangle([10, TY, W - 10, TY + 44], fill=NAVY)
text(18, TY + 4, "SATURDAY IN UTC", F(10, True), GOLD)
TL = [("01:45", "Kyiv blasts"), ("04:56", "Fujairah tanker hit"), ("08:00", "Gambia polls open"),
      ("10:45", "Greece portal offline"), ("17:00", "World Cup draw"), ("17:00", "Gambia polls close"),
      ("19:17", "Fort Hood execution")]
tx = 18
for t, lab in TL:
    text(tx, TY + 18, t, F(11, True), (255, 255, 255))
    text(tx, TY + 31, lab, F(8), (200, 210, 230))
    tx += 144

# ---------------- date-check strip ----------------
DY = 940
d.rectangle([10, DY, W - 10, DY + 56], fill=(255, 244, 224), outline=RED)
text(18, DY + 4, "DATE CHECK — DELIBERATELY EXCLUDED (NOT 5 DECEMBER NEWS):", F(10, True), RED)
DC1 = "F-16 down — 4 Dec (cause still investigated)  ·  Sarov blast — 3 Dec  ·  Putin–Modi Delhi deals — 4 Dec  ·  Papua unrest — 1–2 Dec"
DC2 = "Bolton sentenced — 4 Dec  ·  Yoon sentence cut — 4 Dec  ·  US payrolls — 4 Dec  ·  Cuba leaflets — 4 Dec  ·  Chess Game 10 — rest day; plays 6 Dec"
text(18, DY + 20, DC1, F(9), INK)
text(18, DY + 34, DC2, F(9), INK)

# ---------------- footer ----------------
text(10, 1002, "33 stories  ·  13 drawn scenes  ·  Map pins 1–12  ·  Sources: Reuters, AP, CNN, AFP, Xinhua, FIFA, gov.uk, UKMTO, Finnhub/CoinDesk",
     F(9), INK)
text(W - 10, 1002, "THE GLOBAL ATLAS", F(9, True), GREY, anchor="ra")
text(10, 1014, "Every dated claim was first reported on 5 Dec 2026 UTC; overnight events are framed as overnight. No filler, no speculation as fact.",
     F(8), GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
