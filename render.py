#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page summing up world news of
Sunday 6 December 2026. PIL only, deterministic output."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 84)
TEAL = (14, 110, 110)
GOLD = (176, 124, 20)
GREY = (90, 86, 78)
LINE = (120, 112, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(text, fnt, width):
    """Wrap text to fit width in pixels; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def tag_chip(d, x, y, text, color):
    f = font(SANS_B, 16)
    tw = f.getlength(text)
    d.rectangle([x, y, x + tw + 16, y + 24], fill=color)
    d.text((x + 8, y + 4), text, font=f, fill=(255, 255, 255))
    return tw + 16 + 10


def icon_satellite(d, x, y, s, fg, accent):
    # Earth arc bottom-left, satellite top-right, dashed beam between.
    d.ellipse([x, y + s * 0.55, x + s * 0.55, y + s * 1.1], fill=fg)
    d.arc([x, y + s * 0.55, x + s * 0.55, y + s * 1.1], 180, 360, fill=accent, width=3)
    cx, cy = x + s * 0.68, y + s * 0.28
    d.rectangle([cx - s * 0.16, cy - s * 0.05, cx - s * 0.05, cy + s * 0.05], fill=accent)
    d.rectangle([cx + s * 0.05, cy - s * 0.05, cx + s * 0.16, cy + s * 0.05], fill=accent)
    d.rectangle([cx - s * 0.05, cy - s * 0.05, cx + s * 0.05, cy + s * 0.05], fill=fg)
    for i in range(5):
        t = (i + 1) / 6.0
        px = x + s * 0.45 + (cx - x - s * 0.45) * t
        py = y + s * 0.62 + (cy - y - s * 0.62) * t
        if i % 2 == 0:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=accent)


def icon_jet(d, x, y, s, fg):
    pts = [(x + s * 0.9, y + s * 0.5), (x + s * 0.1, y + s * 0.25),
           (x + s * 0.35, y + s * 0.5), (x + s * 0.1, y + s * 0.75)]
    d.polygon(pts, fill=fg)
    d.line([x + s * 0.05, y + s * 0.5, x + s * 0.3, y + s * 0.5], fill=fg, width=3)


def icon_flame(d, x, y, s, fg):
    pts = [(x + s * 0.5, y + s * 0.02), (x + s * 0.68, y + s * 0.3),
           (x + s * 0.88, y + s * 0.55), (x + s * 0.82, y + s * 0.92),
           (x + s * 0.18, y + s * 0.92), (x + s * 0.12, y + s * 0.55),
           (x + s * 0.32, y + s * 0.3)]
    d.polygon(pts, fill=fg)
    d.polygon([(x + s * 0.5, y + s * 0.42), (x + s * 0.62, y + s * 0.62),
               (x + s * 0.58, y + s * 0.85), (x + s * 0.42, y + s * 0.85),
               (x + s * 0.38, y + s * 0.62)], fill=(255, 210, 90))


def icon_pick(d, x, y, s, fg):
    d.line([x + s * 0.15, y + s * 0.85, x + s * 0.85, y + s * 0.15], fill=fg, width=5)
    d.line([x + s * 0.15, y + s * 0.15, x + s * 0.85, y + s * 0.85], fill=fg, width=5)
    d.ellipse([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62], fill=fg)


def icon_ballot(d, x, y, s, fg):
    d.rectangle([x + s * 0.1, y + s * 0.45, x + s * 0.9, y + s * 0.95],
                outline=fg, width=4)
    d.line([x + s * 0.1, y + s * 0.45, x + s * 0.9, y + s * 0.45], fill=fg, width=4)
    d.ellipse([x + s * 0.38, y + s * 0.08, x + s * 0.62, y + s * 0.32], fill=fg)


def icon_chart(d, x, y, s, fg):
    d.line([x + s * 0.1, y + s * 0.9, x + s * 0.9, y + s * 0.9], fill=fg, width=4)
    for i, h in enumerate((0.35, 0.6, 0.45, 0.8)):
        bx = x + s * (0.15 + i * 0.2)
        d.rectangle([bx, y + s * (0.9 - h), bx + s * 0.12, y + s * 0.9], fill=fg)


ICONS = {
    "jet": icon_jet,
    "flame": icon_flame,
    "pick": icon_pick,
    "ballot": icon_ballot,
    "chart": icon_chart,
}

STORIES = [
    # tag, color, headline, summary, icon
    ("MIDDLE EAST", RED, "F-16 DOWN NEAR STRAIT OF HORMUZ",
     "A US Air Force F-16 went down off Oman on Friday. The pilot was "
     "rescued by an uncrewed drone boat, and the US is probing "
     "friendly fire.", "jet"),
    ("CHINA", TEAL, "TUNNEL FIRE IN CHINA KILLS 26",
     "A truck tyre caught fire in the Jikeng tunnel in Fujian late on "
     "Friday, trapping a busload of passengers in smoke.", "flame"),
    ("PAKISTAN", GOLD, "MINE ATTACK IN PAKISTAN KILLS 8",
     "Baloch militants stormed the Reko Diq copper-gold mine camp. "
     "Eight workers died, including one Australian and two "
     "South Africans.", "pick"),
    ("AFRICA", NAVY, "GAMBIA VOTES WITH MARBLES",
     "Gambians dropped glass marbles into drums to pick a president. "
     "Early results put incumbent Adama Barrow ahead with 49% of the "
     "votes counted so far.", "ballot"),
    ("ECONOMY", (90, 60, 110), "US JOBS FALL IN NOVEMBER",
     "US payrolls fell by 6,000 in November, against forecasts of a "
     "gain, in the latest sign of a cooling labour market.", "chart"),
]

LEAD_HEAD = "CHINA TESTS A WEAPON FIRED FROM SPACE"
LEAD_SUM = ("Reuters reports China used an orbiting satellite to fire a "
            "projectile at a missile launched from Earth in late October, "
            "a first. A top US admiral called it \u201cbrazen\u201d.")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36

    # Masthead
    d.line([mx, 26, W - mx, 26], fill=INK, width=3)
    d.text((W // 2, 38), "THE WORLD TODAY", font=font(SERIF, 58),
           fill=INK, anchor="ma")
    d.line([mx, 112, W - mx, 112], fill=INK, width=2)
    d.text((W // 2, 122), "SUNDAY 6 DECEMBER 2026",
           font=font(SANS_B, 30), fill=RED, anchor="ma")
    d.text((W // 2, 158), "SIX STORIES FROM AROUND THE WORLD",
           font=font(SANS, 19), fill=GREY, anchor="ma")
    d.line([mx, 190, W - mx, 190], fill=INK, width=3)

    # Lead story block
    ly = 206
    tag_chip(d, mx, ly, "SPACE / DEFENCE", RED)
    d.text((mx, ly + 34), "TOP STORY", font=font(SANS_B, 17), fill=GREY)
    head_f = font(SANS_B, 36)
    head_lines = wrap(LEAD_HEAD, head_f, 600)
    y = ly + 58
    y = draw_wrapped(d, mx, y, head_lines, head_f, INK, 44)
    sum_f = font(SANS, 22)
    sum_lines = wrap(LEAD_SUM, sum_f, 600)
    y += 8
    y = draw_wrapped(d, mx, y, sum_lines, sum_f, INK, 29)
    # Lead illustration panel (right)
    px, py, pw, ph = 668, ly, 320, 252
    d.rectangle([px, py, px + pw, py + ph], fill=NAVY)
    d.rectangle([px, py, px + pw, py + ph], outline=INK, width=2)
    d.text((px + pw // 2, py + 14), "SHIYAN-33 SATELLITE",
           font=font(SANS_B, 16), fill=(255, 255, 255), anchor="ma")
    icon_satellite(d, px + 40, py + 52, 170, (240, 240, 235), (255, 200, 80))
    d.line([mx, 470, W - mx, 470], fill=INK, width=2)

    # Grid of five stories: row 1 has three cells, row 2 has two wider cells.
    gap = 16
    top_w = (W - 2 * mx - 2 * gap) // 3
    bot_w = (W - 2 * mx - gap) // 2
    rows = [
        (486, 246, top_w),
        (748, 216, bot_w),
    ]
    cells = []
    for i, st in enumerate(STORIES):
        if i < 3:
            y0, h, w = rows[0]
            x0 = mx + i * (top_w + gap)
        else:
            y0, h, w = rows[1]
            x0 = mx + (i - 3) * (bot_w + gap)
        cells.append((x0, y0, w, h, st))

    for x0, y0, w, h, st in cells:
        tag, color, head, summ, icon = st
        d.rectangle([x0, y0, x0 + w, y0 + h], outline=LINE, width=2)
        d.rectangle([x0, y0, x0 + w, y0 + 6], fill=color)
        tag_chip(d, x0 + 12, y0 + 16, tag, color)
        ICONS[icon](d, x0 + w - 52, y0 + 14, 40, color)
        hf = font(SANS_B, 25)
        hl = wrap(head, hf, w - 24)
        yy = draw_wrapped(d, x0 + 12, y0 + 52, hl, hf, INK, 30)
        sf = font(SANS, 18)
        sl = wrap(summ, sf, w - 24)
        draw_wrapped(d, x0 + 12, yy + 6, sl, sf, (40, 40, 40), 24)

    # Footer
    d.line([mx, 978, W - mx, 978], fill=LINE, width=1)
    d.text((W // 2, 988), "Sources: Reuters, AP, The Lone Star Post  |  6 December 2026",
           font=font(SANS, 15), fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("wrote entry.png")
