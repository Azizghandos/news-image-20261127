# Draws "The World in One Picture — Friday 27 November 2026": a 1024x1024
# infographic of six verified news stories, built from Pillow primitives only.
# Run: python3 draw.py  -> writes entry.png beside this file.

from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
NAVY = (13, 27, 46)
NAVY2 = (19, 41, 66)
GOLD = (212, 175, 55)
GOLD_SOFT = (232, 203, 110)
CREAM = (243, 238, 228)
CARD = (255, 255, 255)
INK = (18, 30, 46)
MUTED = (96, 106, 120)
LINE = (214, 206, 190)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap by measured pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=color, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=color, width=3)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 360, fill=color, width=3)
    d.arc([cx - r, cy + r * 0.35, cx + r, cy + r * 1.1], 180, 360, fill=color, width=3)


def icon_drone(d, x, y, s, color):
    # front-view quadcopter: central body, two arms, two rotors, landing legs
    d.rounded_rectangle([x + s * 0.32, y + s * 0.42, x + s * 0.68, y + s * 0.60],
                        radius=int(s * 0.08), fill=color)
    for side in (0, 1):
        ax = x + s * (0.14 if side == 0 else 0.86)
        d.line([x + s * (0.36 if side == 0 else 0.64), y + s * 0.46,
                ax, y + s * 0.22], fill=color, width=5)
        d.line([ax - s * 0.14, y + s * 0.18, ax + s * 0.14, y + s * 0.18],
               fill=color, width=6)
    d.line([x + s * 0.38, y + s * 0.60, x + s * 0.32, y + s * 0.84],
           fill=color, width=5)
    d.line([x + s * 0.62, y + s * 0.60, x + s * 0.68, y + s * 0.84],
           fill=color, width=5)
    d.ellipse([x + s * 0.46, y + s * 0.47, x + s * 0.54, y + s * 0.55],
              fill=(255, 255, 255))


def icon_bars(d, x, y, s, color):
    # tariff bars: 20% tallest, then 18%, 15%
    # tariff bars: 20% tallest, then 18%, 15% (rates are in the card text)
    vals = [1.0, 0.85, 0.68]
    bw = s * 0.26
    for i, v in enumerate(vals):
        bx = x + i * s * 0.36
        bh = s * 0.72 * v
        d.rectangle([bx, y + s * 0.80 - bh, bx + bw, y + s * 0.80], fill=color)
    d.line([x, y + s * 0.80, x + s, y + s * 0.80], fill=color, width=3)


def icon_euro(d, x, y, s, color):
    d.ellipse([x, y, x + s, y + s], fill=color)
    d.ellipse([x + s * 0.10, y + s * 0.10, x + s * 0.90, y + s * 0.90],
              outline=(255, 255, 255), width=3)
    f = font(FONT_B, int(s * 0.62))
    d.text((x + s / 2, y + s / 2), "\u20ac", font=f, fill=(255, 255, 255), anchor="mm")


def icon_ship(d, x, y, s, color):
    # tanker hull listing slightly, waves below, fuel drop above
    d.polygon([(x, y + s * 0.45), (x + s * 0.95, y + s * 0.30),
               (x + s * 0.85, y + s * 0.62), (x + s * 0.08, y + s * 0.62)],
              fill=color)
    d.rectangle([x + s * 0.55, y + s * 0.12, x + s * 0.72, y + s * 0.32], fill=color)
    d.rectangle([x + s * 0.30, y + s * 0.20, x + s * 0.42, y + s * 0.38], fill=color)
    for wy in (0.74, 0.88):
        pts = []
        for k in range(25):
            px = x + s * k / 24
            py = y + s * wy + s * 0.04 * math.sin(k * math.pi * 2 / 6)
            pts.append((px, py))
        d.line(pts, fill=color, width=4)


def icon_flame(d, x, y, s, color):
    pts = [(x + s * 0.50, y + s * 0.02), (x + s * 0.72, y + s * 0.30),
           (x + s * 0.86, y + s * 0.55), (x + s * 0.78, y + s * 0.82),
           (x + s * 0.55, y + s * 0.98), (x + s * 0.28, y + s * 0.92),
           (x + s * 0.10, y + s * 0.66), (x + s * 0.24, y + s * 0.38)]
    d.polygon(pts, fill=color)
    d.ellipse([x + s * 0.38, y + s * 0.58, x + s * 0.62, y + s * 0.86],
              fill=(245, 176, 65))


def icon_virus(d, x, y, s, color):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.30
    for k in range(10):
        ang = 2 * math.pi * k / 10
        x1, y1 = cx + r * math.cos(ang), cy + r * math.sin(ang)
        x2, y2 = cx + (r + s * 0.16) * math.cos(ang), cy + (r + s * 0.16) * math.sin(ang)
        d.line([x1, y1, x2, y2], fill=color, width=5)
        d.ellipse([x2 - s * 0.05, y2 - s * 0.05, x2 + s * 0.05, y2 + s * 0.05],
                  fill=color)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.ellipse([cx - r * 0.45, cy - r * 0.45, cx - r * 0.10, cy - r * 0.10],
              fill=(255, 255, 255))


STORIES = [
    dict(tag="MIDDLE EAST  ·  CONFLICT", accent=(178, 58, 44),
         head="Drone strike kills two Italians in Kuwait",
         body=("Iranian drones hit a Kuwaiti air-defence station, killing two "
               "Rheinmetall technicians. Italy and Kuwait blame Iran; "
               "Tehran denies any role."),
         icon=icon_drone),
    dict(tag="TRADE  ·  UNITED STATES", accent=(36, 113, 163),
         head="US proposes tariffs on 14 partners",
         body=("Washington unveils new duties — 20% on China, 15% on the EU, "
               "Japan and South Korea — over \u201cexcess capacity\u201d. "
               "Partners hit back."),
         icon=icon_bars),
    dict(tag="EUROPE  ·  FINANCE", accent=(20, 143, 119),
         head="De Cos picked to lead the ECB",
         body=("EU leaders choose Spain\u2019s Pablo Hern\u00e1ndez de Cos to "
               "succeed Christine Lagarde as ECB president in February — "
               "the first Spaniard in the job."),
         icon=icon_euro),
    dict(tag="SPAIN  ·  AT SEA", accent=(202, 111, 30),
         head="Diesel tanker capsizes off Ibiza",
         body=("The Malta-flagged Med Emre keels over with 7,000 tonnes of "
               "diesel aboard. All 17 crew are rescued; one dies in "
               "hospital."),
         icon=icon_ship),
    dict(tag="EGYPT  ·  DISASTER", accent=(146, 43, 33),
         head="Cairo tanker fire kills 31",
         body=("A fuel tanker overturns on Cairo\u2019s ring road and explodes, "
               "burning 27 vehicles. A speeding driver, 21, is detained."),
         icon=icon_flame),
    dict(tag="HEALTH  ·  AFRICA", accent=(108, 52, 131),
         head="Congo Ebola passes 12,000 cases",
         body=("The fastest-growing Ebola outbreak on record: 12,021 cases, "
               "nearly half fatal. Fighting forces some responders to "
               "evacuate."),
         icon=icon_virus),
]

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 154], fill=GOLD)
draw_globe(d, 78, 74, 46, GOLD_SOFT)
f_title = font(SERIF_B, 40)
f_date = font(FONT_B, 29)
d.text((140, 26), "THE WORLD IN ONE PICTURE", font=f_title, fill=(255, 255, 255))
d.text((142, 92), "FRIDAY  27  NOVEMBER  2026", font=f_date, fill=GOLD_SOFT)
d.text((W - 30, 34), "6 STORIES", font=font(FONT_B, 24), fill=(255, 255, 255),
       anchor="ra")
d.text((W - 30, 70), "ONE DAY", font=font(FONT_B, 24), fill=GOLD_SOFT, anchor="ra")

# ---- story cards: 2 columns x 3 rows ----
M, GAP = 24, 14
cw = (W - 2 * M - GAP) // 2
ch = (H - 154 - 52 - 2 * GAP - M) // 3
top0 = 154 + M
f_tag = font(FONT_B, 17)
f_head = font(FONT_B, 23)
f_body = font(FONT_R, 17)

for i, s in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = M + col * (cw + GAP)
    y0 = top0 + row * (ch + GAP)
    x1, y1 = x0 + cw, y0 + ch
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD)
    d.rectangle([x0, y0 + 12, x0 + 9, y1 - 12], fill=s["accent"])
    # tag chip
    chip_w = d.textlength(s["tag"], font=f_tag) + 20
    d.rounded_rectangle([x0 + 22, y0 + 16, x0 + 22 + chip_w, y0 + 44], radius=11,
                        fill=s["accent"])
    d.text((x0 + 32, y0 + 30), s["tag"], font=f_tag, fill=(255, 255, 255),
           anchor="lm")
    # icon top-right
    s["icon"](d, x1 - 100, y0 + 14, 84, s["accent"])
    # headline (max 3 lines, kept clear of the icon at top-right)
    head_lines = wrap(d, s["head"], f_head, cw - 44 - 92)[:3]
    hy = y0 + 60
    for ln in head_lines:
        d.text((x0 + 22, hy), ln, font=f_head, fill=INK)
        hy += 28
    # body (max 3 lines)
    body_lines = wrap(d, s["body"], f_body, cw - 44)[:3]
    by = hy + 6
    for ln in body_lines:
        d.text((x0 + 22, by), ln, font=f_body, fill=(52, 64, 80))
        by += 23
    # thin rule above number
    d.line([x0 + 22, y1 - 34, x1 - 22, y1 - 34], fill=LINE, width=2)
    d.text((x0 + 22, y1 - 26), f"{i + 1:02d}", font=font(FONT_B, 15),
           fill=s["accent"])
    d.text((x1 - 22, y1 - 26), "Reuters · AP · NPR", font=font(FONT_R, 14),
           fill=MUTED, anchor="ra")

# ---- footer ----
fy = H - 52
d.rectangle([0, fy, W, H], fill=NAVY)
d.text((W // 2, fy + 26),
       "Stories reported 26\u201327 November 2026  ·  Sources: Reuters, Associated Press, NPR",
       font=font(FONT_R, 17), fill=(220, 224, 230), anchor="mm")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
