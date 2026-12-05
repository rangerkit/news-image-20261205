#!/usr/bin/env python3
"""Front-page painter for the 5 December 2026 edition of THE WORLD TODAY.

Workshop tool only: it renders entry.png, the single image that sums up
Saturday 5 December 2026. The submitted program (main.py) carries the
finished picture into /output untouched; all drawing happens here, ahead
of time, with Pillow.

Page plan (1024 x 1024, every block budgeted so the page never overflows):
  masthead, a lead story with a small drawn scene, six story cards in two
  columns, a strip of one-line briefs, and a dated footer.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
LEFT = 48
RIGHT = PAGE_W - 48
PAPER = (247, 242, 231)
INK = (24, 24, 28)
SOFT = (44, 44, 48)
FADED = (96, 92, 84)
ACCENT = (164, 32, 40)
SEA = (38, 92, 128)
SKY = (198, 222, 238)
SAND = (228, 208, 164)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def centred(d, y, text, fnt, fill=INK):
    w = d.textlength(text, font=fnt)
    d.text(((PAGE_W - w) / 2, y), text, font=fnt, fill=fill)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, fnt, width, leading, fill=INK):
    for line in wrap(d, text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(d, y, weight=2):
    d.rectangle([LEFT, y, RIGHT, y + weight], fill=INK)


def masthead(d):
    centred(d, 20, "THE WORLD TODAY", F(SERIF_B, 60))
    rule(d, 94, 4)
    rule(d, 103, 2)
    bar = F(SANS_B, 21)
    d.text((LEFT, 114), "Saturday 5 December 2026", font=bar, fill=INK)
    tag = "THE DAY IN ONE PICTURE"
    d.text((RIGHT - d.textlength(tag, font=bar), 114), tag, font=bar,
           fill=ACCENT)
    rule(d, 144, 2)
    return 158


def scene(d, x, y, w, h):
    """Flat panel: sky, sea, a stricken jet, a parachute, a rescue boat."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    sea_y = y + int(h * 0.60)
    d.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    for i in range(4):
        wy = sea_y + 8 + i * 8
        d.line([x + 16 + (i % 3) * 30, wy, x + 70 + (i % 3) * 30, wy],
               fill=(126, 178, 208), width=2)
    d.polygon([(x + w - 170, sea_y), (x + w - 70, sea_y - 18),
               (x + w, sea_y - 4), (x + w, sea_y)], fill=SAND)
    # jet silhouette, nose down, trailing smoke
    jx, jy = x + 66, y + 10
    d.polygon([(jx, jy + 30), (jx + 46, jy + 18), (jx + 58, jy + 30),
               (jx + 30, jy + 34), (jx + 40, jy + 48), (jx + 16, jy + 40)],
              fill=(50, 54, 62))
    for t in range(4):
        sx, sy = jx - 26 - t * 15, jy + 2 - t * 3
        r = 4 + t * 2
        d.ellipse([sx, sy, sx + r * 2, sy + r], fill=(170, 170, 174))
    # parachute with pilot, just above the water
    px, py = x + int(w * 0.52), sea_y - 40
    d.pieslice([px - 26, py - 18, px + 26, py + 18], 180, 360, fill=ACCENT)
    d.line([px - 22, py, px, py + 22], fill=INK, width=2)
    d.line([px + 22, py, px, py + 22], fill=INK, width=2)
    d.ellipse([px - 4, py + 20, px + 4, py + 28], fill=INK)
    d.ellipse([px - 18, sea_y + 6, px + 18, sea_y + 15], outline=ACCENT, width=2)
    # unmanned rescue boat
    bx, by = x + w - 150, sea_y + 18
    d.polygon([(bx, by), (bx + 92, by), (bx + 78, by + 14), (bx + 12, by + 14)],
              fill=(242, 242, 246))
    d.rectangle([bx + 30, by - 11, bx + 54, by], fill=(198, 62, 50))
    d.line([bx + 42, by - 11, bx + 42, by - 22], fill=INK, width=2)


def lead(d, top):
    d.text((LEFT, top), "LEAD STORY · STRAIT OF HORMUZ", font=F(SANS_B, 20),
           fill=ACCENT)
    y = para(d, LEFT, top + 28, "F-16 DOWN IN THE STRAIT: PILOT SAVED BY A DRONE BOAT",
             F(SERIF_B, 35), RIGHT - LEFT, 42)
    scene(d, LEFT, y + 6, RIGHT - LEFT, 64)
    y += 78
    body = ("A US Air Force F-16 went down near the Strait of Hormuz and its pilot "
            "ejected off the coast of Oman. An unmanned drone boat reached him "
            "first; President Trump said he is \"in great shape\". The Pentagon "
            "suspects an Iranian missile; the cause is under investigation.")
    y = para(d, LEFT, y, body, F(SERIF, 20), RIGHT - LEFT, 26)
    rule(d, y + 8, 2)
    return y + 20


CARDS = [
    ("INDONESIA", "Papua Riots Kill 64 as Thousands Flee",
     "Two days of rioting tied to the Papua independence movement killed 64 "
     "people and drove thousands from their homes."),
    ("DIPLOMACY", "Envoys Fan Out as Abu Dhabi Talks End",
     "US mediators left for Moscow and Dublin to meet Putin and Zelensky "
     "after trilateral Ukraine talks ended in Abu Dhabi."),
    ("UNITED STATES", "Bolton Gets Six Months Over Secret Files",
     "Former national security adviser John Bolton was sentenced to six "
     "months in prison for keeping classified information."),
    ("RUSSIA", "Blast at Sarov Nuclear Centre Kills Five",
     "An explosion at Russia's main nuclear weapons research centre in "
     "Sarov killed five employees; no radiation leak was reported."),
    ("UKRAINE", "Missiles Slam Kyiv Homes: 2 Dead, 17 Hurt",
     "Russian ballistic missiles struck apartment blocks in Kyiv's "
     "Dniprovskyi district, killing at least two people."),
    ("VENEZUELA", "Gonzalez Returns Home From Exile",
     "Opposition leader Edmundo Gonzalez, widely seen as the winner of the "
     "2024 election, flew back from exile in Spain."),
]

BRIEFS = [
    ("MEDITERRANEAN", "23 migrants, four of them children, drown as their boat sinks off Tunisia"),
    ("TECHNOLOGY", "China-linked hackers breached CIA, FBI and Agriculture Department systems"),
    ("HEALTH", "US measles cases reach 6,943 in 2026, the highest annual toll since 1991"),
    ("SPORT · CHESS", "Sindarov leads world champion Gukesh 5.5-3.5 after game nine ends drawn"),
]


def card(d, x, y, w, kicker, headline, body):
    d.text((x, y), kicker, font=F(SANS_B, 16), fill=ACCENT)
    y = para(d, x, y + 21, headline, F(SERIF_B, 21), w, 24)
    y = para(d, x, y + 2, body, F(SERIF, 16), w, 19, fill=SOFT)
    return y


def grid(d, top):
    col_w = (RIGHT - LEFT - 32) // 2
    xs = [LEFT, LEFT + col_w + 32]
    ys = [top, top]
    for i, item in enumerate(CARDS):
        col = i % 2
        ys[col] = card(d, xs[col], ys[col], col_w, *item) + 11
    bottom = max(ys) - 11
    d.line([PAGE_W // 2, top + 2, PAGE_W // 2, bottom - 4],
           fill=(182, 174, 160), width=2)
    return bottom


def briefs(d, top):
    rule(d, top, 2)
    y = top + 10
    d.text((LEFT, y), "ALSO TODAY", font=F(SANS_B, 17), fill=INK)
    y += 24
    for kicker, text in BRIEFS:
        line = kicker + " — " + text
        y = para(d, LEFT, y, line, F(SERIF, 16), RIGHT - LEFT, 20) + 2
    return y


def footer(d, top):
    rule(d, top, 3)
    centred(d, top + 10,
            "Every story above was reported on Saturday 5 December 2026 · THE WORLD TODAY",
            F(SANS_B, 17))


def main():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, PAGE_W - 12, PAGE_H - 12], outline=INK, width=3)
    y = masthead(d)
    y = lead(d, y)
    y = grid(d, y)
    y = briefs(d, y + 8)
    footer(d, y + 4)
    img.save("entry.png", format="PNG", optimize=True)
    print("bottom margin:", PAGE_H - y)


if __name__ == "__main__":
    main()
