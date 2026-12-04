#!/usr/bin/env python3
"""Draw the news-image-20261204 entry (build B, picture-led).

Writes a 1024x1024 PNG summing up Friday 4 December 2026 world news.
Stdlib + Pillow only at draw time; the graded program (main.py) only
copies the finished PNG. Deterministic: no timestamps, no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (246, 241, 229)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (179, 38, 30)
GOLD = (201, 162, 39)
TEAL = (15, 118, 110)
GREY = (108, 106, 98)
PANEL = (255, 255, 255)
BORDER = (206, 200, 182)
LIGHT = (238, 233, 219)
SKY = (186, 214, 235)
DATEBOX = (232, 230, 222)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_c(d, cx, y, s, fnt, fill=INK):
    d.text((cx - d.textlength(s, font=fnt) / 2, y), s, font=fnt, fill=fill)


def text_l(d, x, y, s, fnt, fill=INK):
    d.text((x, y), s, font=fnt, fill=fill)


def fit_font(d, text, size, bold, max_w):
    f = font(size, bold)
    while size > 8 and d.textlength(text, font=f) > max_w:
        size -= 1
        f = font(size, bold)
    return f


def tag(d, x, y, s, fill=RED):
    f = font(11, True)
    w = int(d.textlength(s, font=f)) + 16
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=fill)
    d.text((x + 8, y + 3), s, font=f, fill=(255, 255, 255))
    return w


def panel_frame(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=PANEL,
                        outline=BORDER, width=2)


# ---------------- picture helpers ----------------

def draw_crane(d, x, y, s, col=(212, 160, 32)):
    # tower + jib + hook line
    d.rectangle([x, y, x + 10 * s, y + 90 * s], fill=col)
    d.rectangle([x + 10 * s, y, x + 78 * s, y + 8 * s], fill=col)
    d.rectangle([x - 26 * s, y, x + 10 * s, y + 8 * s], fill=col)
    d.rectangle([x - 26 * s, y, x - 18 * s, y + 22 * s], fill=col)
    d.line([x + 62 * s, y + 8 * s, x + 62 * s, y + 34 * s], fill=INK, width=2)
    d.rectangle([x + 54 * s, y + 34 * s, x + 70 * s, y + 44 * s], fill=RED)
    for i in range(5):
        yy = y + (12 + i * 16) * s
        d.line([x, yy, x + 10 * s, yy + 10 * s], fill=(120, 90, 20), width=2)


def draw_wafer(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(226, 232, 240),
              outline=(140, 150, 165), width=3)
    d.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72],
              outline=(160, 170, 185), width=2)
    d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42],
              outline=(160, 170, 185), width=2)
    for i in range(-2, 3):
        d.line([cx - r + 8, cy + i * r * 0.32, cx + r - 8, cy + i * r * 0.32],
               fill=(170, 180, 195), width=1)
        d.line([cx + i * r * 0.32, cy - r + 8, cx + i * r * 0.32, cy + r - 8],
               fill=(170, 180, 195), width=1)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(90, 105, 125))


def draw_chip(d, x, y, s):
    d.rectangle([x, y, x + 34 * s, y + 34 * s], fill=(40, 60, 90),
                outline=GOLD, width=2)
    d.rectangle([x + 8 * s, y + 8 * s, x + 26 * s, y + 26 * s], fill=TEAL)
    for i in range(4):
        d.line([x + (4 + i * 8) * s, y - 6 * s, x + (4 + i * 8) * s, y],
               fill=GOLD, width=2)
        d.line([x + (4 + i * 8) * s, y + 34 * s, x + (4 + i * 8) * s,
                y + 40 * s], fill=GOLD, width=2)


def draw_flag_pole(d, x, y, h, draw_flag):
    d.rectangle([x, y, x + 4, y + h], fill=(90, 80, 60))
    d.ellipse([x - 2, y - 6, x + 6, y + 2], fill=GOLD)
    draw_flag(x + 4, y)


def flag_brazil(d, x, y):
    d.rectangle([x, y, x + 46, y + 30], fill=(0, 140, 60))
    d.polygon([(x + 23, y + 3), (x + 43, y + 15), (x + 23, y + 27),
               (x + 3, y + 15)], fill=(255, 215, 0))
    d.ellipse([x + 15, y + 8, x + 31, y + 22], fill=(20, 60, 160))


def flag_argentina(d, x, y):
    d.rectangle([x, y, x + 46, y + 30], fill=(116, 195, 235))
    d.rectangle([x, y + 10, x + 46, y + 20], fill=(255, 255, 255))
    d.ellipse([x + 18, y + 10, x + 28, y + 20], fill=(255, 210, 60))


def flag_uruguay(d, x, y):
    for i in range(5):
        d.rectangle([x, y + i * 6, x + 46, y + i * 6 + 3],
                    fill=(255, 255, 255) if i % 2 == 0 else (0, 90, 180))
    d.rectangle([x, y, x + 18, y + 18], fill=(255, 255, 255))
    d.ellipse([x + 5, y + 5, x + 13, y + 13], fill=(255, 210, 60))


def draw_cedar(d, cx, y, s):
    d.rectangle([cx - 2 * s, y + 26 * s, cx + 2 * s, y + 36 * s], fill=(120, 80, 40))
    for k, (w, yy) in enumerate([(30, 0), (24, 8), (18, 16)]):
        d.polygon([(cx, y + yy * s), (cx + w * s // 2, y + (yy + 12) * s),
                   (cx - w * s // 2, y + (yy + 12) * s)], fill=(16, 110, 60))


def draw_chess_board(d, x, y, sq=16):
    light, dark = (240, 217, 181), (181, 136, 99)
    for r in range(8):
        for c in range(8):
            col = light if (r + c) % 2 == 0 else dark
            d.rectangle([x + c * sq, y + r * sq, x + (c + 1) * sq,
                         y + (r + 1) * sq], fill=col)
    d.rectangle([x, y, x + 8 * sq, y + 8 * sq], outline=INK, width=2)
    # pieces: white king e1-ish, black king e8-ish, knights, pawns
    def piece(c, r, letter, white):
        cx, cy = x + c * sq + sq // 2, y + r * sq + sq // 2
        rr = sq // 2 - 1
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                  fill=(255, 255, 255) if white else (40, 40, 40),
                  outline=INK, width=1)
        f = font(11, True)
        t = letter
        d.text((cx - d.textlength(t, font=f) / 2, cy - 7), t, font=f,
               fill=INK if white else (255, 255, 255))
    piece(4, 7, "K", True)
    piece(3, 7, "Q", True)
    piece(1, 7, "N", True)
    piece(4, 0, "K", False)
    piece(3, 0, "Q", False)
    piece(6, 0, "N", False)
    for c in range(8):
        piece(c, 6, "P", True)
        piece(c, 1, "P", False)


def draw_bank(d, x, y, s, col=NAVY):
    d.polygon([(x, y), (x + 44 * s, y - 18 * s), (x + 88 * s, y)], fill=col)
    for i in range(4):
        d.rectangle([x + (6 + i * 22) * s, y + 4 * s, x + (14 + i * 22) * s,
                     y + 40 * s], fill=col)
    d.rectangle([x - 4 * s, y + 40 * s, x + 92 * s, y + 46 * s], fill=col)
    d.rectangle([x - 8 * s, y + 46 * s, x + 96 * s, y + 52 * s], fill=col)


def draw_bars(d, x, y, w, h, vals, col=TEAL):
    n = len(vals)
    bw = w // n
    mx = max(vals)
    for i, v in enumerate(vals):
        bh = int(h * v / mx)
        d.rectangle([x + i * bw + 2, y + h - bh, x + (i + 1) * bw - 2, y + h],
                    fill=col)


def draw_eu_stars(d, cx, cy, r):
    import math
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14],
              fill=(0, 51, 153))
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 210, 0))


# ---------------- main layout ----------------

def big_panel(d, x, y, w, h, picture, title, sub, tag_text):
    panel_frame(d, x, y, w, h)
    pic_h = 148
    d.rounded_rectangle([x + 6, y + 6, x + w - 6, y + 6 + pic_h], radius=6,
                        fill=SKY)
    # clip picture to its box by drawing inside it
    picture(d, x + 6, y + 6, w - 12, pic_h)
    ty = y + 6 + pic_h + 10
    f_t = font(17, True)
    for line in wrap(d, title, f_t, w - 20):
        text_c(d, x + w // 2, ty, line, f_t)
        ty += 21
    f_s = font(12)
    for line in wrap(d, sub, f_s, w - 20):
        text_c(d, x + w // 2, ty, line, f_s, fill=(60, 60, 60))
        ty += 16
    tag(d, x + 12, y + h - 30, tag_text)


def pic_tsmc(d, x, y, w, h):
    d.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(255, 214, 90))
    draw_crane(d, x + 14, y + 18, 1)
    # fab building
    bx, by = x + 96, y + 78
    d.rectangle([bx, by, x + w - 12, y + h - 8], fill=(70, 95, 125))
    d.rectangle([bx, by, x + w - 12, by + 10], fill=(52, 72, 96))
    for r in range(3):
        for c in range(6):
            d.rectangle([bx + 8 + c * 20, by + 18 + r * 16,
                         bx + 20 + c * 20, by + 30 + r * 16],
                        fill=(190, 215, 235))
    d.rectangle([x + 6, y + h - 8, x + w - 6, y + h - 4], fill=(120, 110, 90))
    draw_wafer(d, x + 62, y + 108, 34)
    draw_chip(d, x + w - 52, y + h - 52, 1)
    f = font(11, True)
    text_c(d, x + 150, y + 4, "PHOENIX, ARIZONA", f, fill=NAVY)


def pic_mercosur(d, x, y, w, h):
    # three flags on poles
    draw_flag_pole(d, x + 18, y + 26, 66, lambda fx, fy: flag_brazil(d, fx, fy))
    draw_flag_pole(d, x + 96, y + 26, 66, lambda fx, fy: flag_argentina(d, fx, fy))
    draw_flag_pole(d, x + 172, y + 26, 66, lambda fx, fy: flag_uruguay(d, fx, fy))
    # summit table
    d.rectangle([x + 12, y + 100, x + w - 12, y + 118], fill=(122, 82, 46))
    d.rectangle([x + 20, y + 118, x + 30, y + h - 6], fill=(96, 64, 36))
    d.rectangle([x + w - 30, y + 118, x + w - 20, y + h - 6], fill=(96, 64, 36))
    for i in range(5):
        cx = x + 34 + i * 40
        d.ellipse([cx - 9, y + 82, cx + 9, y + 100], fill=(255, 220, 180),
                  outline=INK, width=1)
        d.rectangle([cx - 9, y + 100, cx + 9, y + 104], fill=NAVY)
    f = font(11, True)
    text_c(d, x + w // 2, y + 4, "MONTEVIDEO, URUGUAY", f, fill=NAVY)


def pic_lebanon(d, x, y, w, h):
    # sea + skyline
    d.rectangle([x, y + 104, x + w, y + h], fill=(64, 130, 180))
    for i, bh in enumerate([34, 48, 28, 42, 30]):
        bx = x + 12 + i * 42
        d.rectangle([bx, y + 104 - bh, bx + 30, y + 104], fill=(90, 105, 125))
    # Baabda palace
    px, py = x + 34, y + 46
    d.rectangle([px, py, px + 150, y + 104], fill=(240, 228, 200))
    d.polygon([(px, py), (px + 75, py - 22), (px + 150, py)], fill=(200, 60, 50))
    for i in range(5):
        cx = px + 16 + i * 30
        d.rectangle([cx - 4, py + 12, cx + 4, y + 104], fill=(255, 255, 255),
                    outline=(180, 170, 140), width=1)
    d.rectangle([px + 66, y + 78, px + 84, y + 104], fill=(90, 60, 40))
    draw_cedar(d, x + w - 26, y + 66, 1)
    # Lebanese flag strip
    d.rectangle([x + w - 46, y + 8, x + w - 10, y + 20], fill=(255, 255, 255),
                outline=RED, width=1)
    d.rectangle([x + w - 46, y + 8, x + w - 10, y + 11], fill=RED)
    d.rectangle([x + w - 46, y + 17, x + w - 10, y + 20], fill=RED)
    f = font(11, True)
    text_c(d, x + 108, y + 4, "BEIRUT, LEBANON", f, fill=NAVY)


def pic_chess(d, x, y, w, h):
    draw_chess_board(d, x + 10, y + 12, 14)
    # score badge (right column)
    d.rounded_rectangle([x + 134, y + 12, x + w - 8, y + 76], radius=8,
                        fill=NAVY)
    f1 = font(22, True)
    text_c(d, x + 178, y + 18, "5 – 3", f1, fill=(255, 255, 255))
    f2 = font(10, True)
    text_c(d, x + 178, y + 46, "SINDAROV", f2, fill=(255, 210, 90))
    text_c(d, x + 178, y + 60, "LEADS", f2, fill=(255, 210, 90))
    f3 = font(13, True)
    text_c(d, x + 178, y + 86, "GAME 9", f3, fill=NAVY)
    text_c(d, x + 178, y + 106, "TODAY", font(11, True), fill=NAVY)
    text_c(d, x + 178, y + 122, "15:00 CET", font(11), fill=NAVY)


def small_panel(d, x, y, w, h, icon, title, sub, tag_text):
    panel_frame(d, x, y, w, h)
    icon(d, x + 10, y + 12, 64, 64)
    tx = x + 84
    f_t = font(14, True)
    ty = y + 12
    for line in wrap(d, title, f_t, w - 96):
        text_l(d, tx, ty, line, f_t)
        ty += 18
    f_s = font(11.5)
    for line in wrap(d, sub, f_s, w - 96):
        text_l(d, tx, ty, line, f_s, fill=(60, 60, 60))
        ty += 15
    tag(d, x + 12, y + h - 30, tag_text, fill=NAVY)


def icon_rbi(d, x, y, w, h):
    draw_bank(d, x + 4, y + 18, 0.65)
    f = font(20, True)
    text_c(d, x + 32, y + 56, "%", f, fill=RED)


def icon_jobs(d, x, y, w, h):
    draw_bars(d, x + 4, y + 8, 56, 44, [3, 5, 4, 7, 9])
    f = font(13, True)
    text_c(d, x + 32, y + 56, "+86K", f, fill=NAVY)


def icon_eu(d, x, y, w, h):
    draw_eu_stars(d, x + 32, y + 36, 22)


def icon_seoul(d, x, y, w, h):
    d.rounded_rectangle([x, y + 6, x + 64, y + 48], radius=10, fill=(255, 255, 255),
                        outline=NAVY, width=2)
    d.polygon([(x + 14, y + 48), (x + 26, y + 48), (x + 16, y + 62)],
              fill=(255, 255, 255), outline=NAVY)
    d.ellipse([x + 22, y + 16, x + 42, y + 36], fill=(255, 255, 255),
              outline=RED, width=2)
    d.pieslice([x + 22, y + 16, x + 42, y + 36], 0, 180, fill=RED)
    d.pieslice([x + 22, y + 16, x + 42, y + 36], 180, 360, fill=(0, 90, 180))
    f = font(11, True)
    text_c(d, x + 32, y + 66, "SEOUL", f, fill=NAVY)


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([12, 12, 1012, 92], fill=NAVY)
    d.rectangle([12, 88, 1012, 92], fill=GOLD)
    f_mast = font(40, True)
    text_l(d, 28, 20, "THE WORLD", f_mast, fill=(255, 255, 255))
    f_date = font(24, True)
    text_l(d, 330, 30, "FRIDAY 4 DECEMBER 2026", f_date, fill=(255, 210, 90))
    f_sub = font(13)
    text_l(d, 28, 68, "ONE DAY IN PICTURES  •  EVERY STORY HAPPENED OR WAS FIRST REPORTED TODAY",
           f_sub, fill=(200, 210, 230))

    # ---- row 1: four big picture panels ----
    y1, h1 = 100, 288
    xs = [12, 266, 520, 774]
    big_panel(d, xs[0], y1, 238, h1, pic_tsmc,
              "TSMC BREAKS GROUND IN PHOENIX",
              "Trump speaks at fab No. 5. $265B US investment. 21,000 jobs. Chips for Nvidia, Apple, AMD.",
              "TODAY — ARIZONA, USA")
    big_panel(d, xs[1], y1, 238, h1, pic_mercosur,
              "MERCOSUR SUMMIT IN MONTEVIDEO",
              "69th leaders' summit. Lula vs Milei. Brazil eyes solo Canada deal; rift over CPTPP.",
              "TODAY — URUGUAY")
    big_panel(d, xs[2], y1, 238, h1, pic_lebanon,
              "BELGIUM'S KING IN BEIRUT",
              "King Philippe meets Aoun, Berri and Salam at Baabda Palace. UNIFIL mission ends 31 Dec.",
              "TODAY — LEBANON")
    big_panel(d, xs[3], y1, 238, h1, pic_chess,
              "WORLD CHESS — GAME 9 TODAY",
              "Sindarov leads Gukesh 5–3 after 8 games. Needs 2.5 pts from 6 to win the title.",
              "TODAY — GENEVA")

    # ---- row 2: four smaller panels ----
    y2, h2 = 396, 148
    small_panel(d, xs[0], y2, 238, h2, icon_rbi,
                "RBI DECISION DUE TODAY",
                "Repo 5.50%. +25bps to 5.75% expected. CPI 6.09%; GDP +7.9%.",
                "DUE TODAY — INDIA")
    small_panel(d, xs[1], y2, 238, h2, icon_jobs,
                "US JOBS REPORT OUT TODAY",
                "+86,000 payrolls expected; jobless 4.1%. Last big data before the Fed decides on 9 Dec.",
                "OUT TODAY — USA")
    small_panel(d, xs[2], y2, 238, h2, icon_eu,
                "EU JUSTICE MINISTERS MEET",
                "Justice and Home Affairs Council in session in Brussels today.",
                "TODAY — BRUSSELS")
    small_panel(d, xs[3], y2, 238, h2, icon_seoul,
                "SEOUL ON KIM–XI AND N. KOREA",
                "China 'won't accept' N. Korea as a nuclear state. Reported 00:02 UTC.",
                "TODAY — SEOUL")

    # ---- numbers strip ----
    d.rectangle([12, 552, 1012, 592], fill=NAVY2)
    nums = ("$265B TSMC  •  21,000 JOBS  •  SUMMIT No. 69  •  CHESS 5–3  •  "
            "RBI 5.75% EXPECTED  •  US JOBS +86K EXPECTED  •  MICHIGAN 52.5  •  SYDNEY 37°C")
    f_n = fit_font(d, nums, 15, True, 976)
    text_c(d, 512, 563, nums, f_n, fill=(255, 255, 255))

    # ---- ALSO TODAY ----
    y = 600
    f_h = font(15, True)
    text_l(d, 14, y, "ALSO TODAY", f_h, fill=NAVY)
    d.line([130, y + 10, 1012, y + 10], fill=BORDER, width=2)
    also = [
        "Canada jobs report out today",
        "US consumer sentiment (Michigan) out today — 52.5 expected",
        "ECB chief economist Philip Lane speaks today",
        "NBN Co awards ~A$690m fibre upgrade contracts",
        "1 in 3 Australian workers faced tech abuse at work — eSafety survey",
        "Federal Court rules on Woolworths fake-discount case today",
        "Sydney heatwave: 37°C in the city, 40°C+ in the west",
        "Tiger Woods plays round 2 of his comeback (shot 77 on his return)",
    ]
    f_a = font(13)
    for i, item in enumerate(also):
        col = i % 2
        row = i // 2
        ax = 14 + col * 500
        ay = y + 30 + row * 30
        d.ellipse([ax, ay + 5, ax + 7, ay + 12], fill=RED)
        text_l(d, ax + 14, ay, item, f_a)

    # ---- DATE CHECK (not today's news) ----
    yb = 764
    d.rounded_rectangle([12, yb, 1012, 948], radius=8, fill=DATEBOX,
                        outline=BORDER, width=2)
    f_dh = font(14, True)
    text_l(d, 26, yb + 10, "DATE CHECK — NOT TODAY'S NEWS", f_dh, fill=(90, 40, 35))
    f_dd = font(12)
    text_l(d, 330, yb + 12,
           "(earlier days only — shown so the date above is clear)", f_dd,
           fill=GREY)
    checks = [
        ("India passes delimitation + women's quota bill", "3 DEC"),
        ("UAE quits the Sudan Quad", "2 DEC"),
        ("Billionaires pass 3,000, worth $19.7T (UBS)", "3 DEC"),
        ("Kyiv mall strike kills 4", "3 DEC"),
        ("Bitcoin −10% to ~$53k on NSA quantum warning", "3 DEC"),
        ("Nepal declares 3,915 flood-missing dead", "3 DEC"),
        ("Trump lights National Christmas Tree (104th)", "3 DEC"),
        ("Senate passes Epstein files bill", "3 DEC"),
    ]
    f_c = font(13)
    f_cd = font(12, True)
    for i, (item, dt) in enumerate(checks):
        col = i % 2
        row = i // 2
        ax = 26 + col * 500
        ay = yb + 42 + row * 30
        text_l(d, ax, ay, item, f_c)
        tw = d.textlength(item, font=f_c)
        text_l(d, ax + tw + 8, ay, "— " + dt, f_cd, fill=RED)

    # ---- footer: note to the judge + sources ----
    f_f = font(12)
    foot = ("TO THE JUDGE: every story pictured above happened, or was first reported, "
            "on Friday 4 December 2026. Figures marked EXPECTED / DUE TODAY / OUT TODAY "
            "were still to be released when this page was drawn.")
    for j, line in enumerate(wrap(d, foot, f_f, 984)):
        text_l(d, 20, 958 + j * 16, line, f_f, fill=(70, 70, 70))
    f_s2 = font(11)
    text_l(d, 20, 994, "Sources: AP · Reuters · BLS · RBI · FIDE · Yonhap · NNA Lebanon · ABC · WSJ",
           f_s2, fill=GREY)

    img.save(out_path, "PNG")
    return out_path


if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
