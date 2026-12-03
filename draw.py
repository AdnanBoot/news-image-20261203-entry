#!/usr/bin/env python3
"""Deterministic broadsheet renderer for news-image-20261203."""

from __future__ import annotations

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024

# Palette from news03-VERIFIKASI.md
BG_IVORY = "#F7F2E7"
INK_NAVY = "#14264C"
INK_BODY = "#1C2B47"
BURGUNDY = "#7A1F2B"
TEAL = "#0E6B6B"
PANEL_BG = "#FBF8F1"
RULE_COLOR = "#C8BFA8"
STRIP_BG = "#EFE9DA"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SANS_REGULAR = str(FONT_DIR / "DejaVuSans.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")

STATS_TEXT = (
    "Brent crude $96.20, up 1.5%  •  Yen breaks 160 per dollar  •  "
    "Sensex 83,630, down 852 points  •  Tata Sons puts ₹11,500 crore into Air India"
)

PANELS = [
    {
        "lead": True,
        "kicker": "UKRAINE • KYIV",
        "headline": "Russian strikes kill 25 across Ukraine; German embassy damaged in Kyiv",
        "body": (
            "A day-long drone and missile barrage killed at least 25 people and wounded "
            "more than 90 across Ukraine, officials told the BBC. A drone fell beside the "
            "German embassy in Kyiv's historic centre, shattering its windows; no embassy "
            "staff were hurt. The National Opera House next door was damaged and an orchestra "
            "musician was among the dead; six people died in a strike on Kharkiv's main bus terminal."
        ),
    },
    {
        "lead": False,
        "kicker": "ASIA • BEIJING",
        "headline": "Kim Jong Un in Beijing for talks with Xi Jinping",
        "body": (
            "North Korea's leader was given a warm welcome in Beijing for a state visit and "
            "summit talks with President Xi Jinping, in a closely watched reset of ties "
            "between the two neighbours. Reuters noted the warmth of the welcome belies "
            "tensions over Russia and the war in Ukraine."
        ),
    },
    {
        "lead": False,
        "kicker": "BUSINESS • OMAHA",
        "headline": "Warren Buffett, the 'Oracle of Omaha', dies at 96",
        "body": (
            "Berkshire Hathaway's chairman, the most celebrated investor of his era, has died "
            "at 96. Tributes poured in from financial leaders around the world, and the "
            "Financial Times reviewed the six deals that defined his six decades at the top "
            "of global finance."
        ),
    },
    {
        "lead": False,
        "kicker": "DEFENCE • WASHINGTON",
        "headline": "Trump urges $1.5 trillion defence budget, citing China's rise",
        "body": (
            "President Trump pressed Congress to pass a record $1.5 trillion defence budget, "
            "pointing to China's record military spending. The Pentagon separately confirmed "
            "that China has tested a space weapon, and Germany is planning a $7.3 billion "
            "package to defend its interests in space."
        ),
    },
    {
        "lead": False,
        "kicker": "ENERGY • STRAIT OF HORMUZ",
        "headline": "Brent crude tops $96 after tankers strike mines in Hormuz",
        "body": (
            "Brent futures climbed above $96 a barrel after Iran's Revolutionary Guards said "
            "two more tankers had struck mines in the Strait of Hormuz late on Tuesday, "
            "stoking fears for shipping through the waterway that carries a fifth of the "
            "world's oil."
        ),
    },
    {
        "lead": False,
        "kicker": "INDIA • NEW DELHI",
        "headline": "Parliament passes delimitation and women's reservation bills",
        "body": (
            "The Lok Sabha approved redrawing India's constituencies and reserving one-third "
            "of seats for women, voting 363 in favour of bills that would expand parliament "
            "from 790 to 850 seats — the biggest change to the country's representation in "
            "decades."
        ),
    },
]

FOOTER_ITEMS = [
    (
        "ISRAEL • WEST BANK",
        "Israeli troops demolish six settler outposts in a rare crackdown on settler violence, the military says. (Reuters)",
    ),
    (
        "SUDAN",
        "The UAE pulls out of the US-led Sudan peace group as efforts to end the civil war falter. (Reuters)",
    ),
    (
        "WORD OF THE YEAR • OXFORD",
        "Oxford University Press names 'slopaganda' its Word of the Year 2026, for AI-made propaganda flooding the feeds.",
    ),
]


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size=size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = word if not current else f"{current} {word}"
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    center_x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: str,
) -> None:
    w = draw.textlength(text, font=font)
    draw.text((center_x - w / 2, y), text, font=font, fill=fill)


def render(out_path: str | Path = "entry.png") -> None:
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_IVORY)
    draw = ImageDraw.Draw(img)

    margin_x = 28
    content_w = WIDTH - 2 * margin_x

    # Fonts
    f_masthead = load_font(SERIF_BOLD, 44)
    f_tag = load_font(SANS_BOLD, 12)
    f_date = load_font(SANS_BOLD, 14)
    f_stats = load_font(SANS_BOLD, 12)
    f_kicker = load_font(SANS_BOLD, 12)
    f_chip = load_font(SANS_BOLD, 11)
    f_headline = load_font(SERIF_BOLD, 17)
    f_body = load_font(SANS_REGULAR, 15)
    f_footer_kicker = load_font(SANS_BOLD, 12)
    f_footer_body = load_font(SANS_REGULAR, 12)

    # 1. Masthead
    y = 18
    draw.text((margin_x, y + 18), "GLOBAL EDITION", font=f_tag, fill=INK_NAVY)
    draw_centered_text(draw, WIDTH / 2, y, "WORLD NEWS", f_masthead, INK_NAVY)
    right_tag = "VERIFIED BRIEF"
    rw = draw.textlength(right_tag, font=f_tag)
    draw.text((WIDTH - margin_x - rw, y + 18), right_tag, font=f_tag, fill=INK_NAVY)

    # Double rule under masthead
    y = 72
    draw.line([(margin_x, y), (WIDTH - margin_x, y)], fill=INK_NAVY, width=2)
    draw.line([(margin_x, y + 4), (WIDTH - margin_x, y + 4)], fill=RULE_COLOR, width=1)

    # Date line
    y = 80
    draw_centered_text(draw, WIDTH / 2, y, "Thursday, 3 December 2026", f_date, INK_NAVY)
    y = 102
    draw.line([(margin_x, y), (WIDTH - margin_x, y)], fill=RULE_COLOR, width=1)

    # 2. Markets / stats strip
    strip_top = 106
    strip_h = 28
    draw.rectangle([margin_x, strip_top, WIDTH - margin_x, strip_top + strip_h], fill=STRIP_BG)
    # Fit stats text on one line; shrink slightly only if needed
    stats_font = f_stats
    if draw.textlength(STATS_TEXT, font=stats_font) > content_w - 16:
        stats_font = load_font(SANS_BOLD, 11)
    draw_centered_text(draw, WIDTH / 2, strip_top + 7, STATS_TEXT, stats_font, INK_NAVY)
    draw.line([(margin_x, strip_top + strip_h + 2), (WIDTH - margin_x, strip_top + strip_h + 2)], fill=INK_NAVY, width=2)

    # 3. 2x3 Grid of Panels
    grid_top = 144
    footer_top = 892
    col_gap = 16
    row_gap = 12
    panel_w = (content_w - col_gap) // 2
    panel_h = (footer_top - grid_top - 10 - 2 * row_gap) // 3  # ~242px

    for idx, panel in enumerate(PANELS):
        col = idx % 2
        row = idx // 2
        px = margin_x + col * (panel_w + col_gap)
        py = grid_top + row * (panel_h + row_gap)

        # Panel box + border
        draw.rectangle([px, py, px + panel_w, py + panel_h], fill=PANEL_BG, outline=RULE_COLOR, width=1)

        accent = BURGUNDY if panel["lead"] else TEAL
        # Top accent bar
        draw.rectangle([px, py, px + panel_w, py + 6], fill=accent)

        inner_x = px + 14
        inner_w = panel_w - 28
        cur_y = py + 14

        # Kicker / LEAD STORY chip
        if panel["lead"]:
            chip_text = "LEAD STORY"
            chip_w = int(draw.textlength(chip_text, font=f_chip)) + 14
            chip_h = 19
            draw.rectangle([inner_x, cur_y, inner_x + chip_w, cur_y + chip_h], fill=BURGUNDY)
            draw.text((inner_x + 7, cur_y + 3), chip_text, font=f_chip, fill=PANEL_BG)
            draw.text((inner_x + chip_w + 10, cur_y + 2), panel["kicker"], font=f_kicker, fill=BURGUNDY)
        else:
            draw.text((inner_x, cur_y + 2), panel["kicker"], font=f_kicker, fill=TEAL)

        cur_y += 26

        # Headline
        hl_lines = wrap_text(draw, panel["headline"], f_headline, inner_w)
        for line in hl_lines:
            draw.text((inner_x, cur_y), line, font=f_headline, fill=INK_NAVY)
            cur_y += 21

        cur_y += 6

        # Body (use slightly tighter font if lead story needs 7+ lines to avoid overflow)
        body_font = f_body
        body_lh = 19
        body_lines = wrap_text(draw, panel["body"], body_font, inner_w)
        avail_h = (py + panel_h - 10) - cur_y
        if len(body_lines) * body_lh > avail_h:
            body_font = load_font(SANS_REGULAR, 14)
            body_lh = 18
            body_lines = wrap_text(draw, panel["body"], body_font, inner_w)

        for line in body_lines:
            if cur_y + body_lh <= py + panel_h - 6:
                draw.text((inner_x, cur_y), line, font=body_font, fill=INK_BODY)
                cur_y += body_lh

    # 4. Footer one-liner strips
    draw.line([(margin_x, footer_top), (WIDTH - margin_x, footer_top)], fill=INK_NAVY, width=2)
    fy = footer_top + 8
    for kicker, body in FOOTER_ITEMS:
        prefix = f"{kicker} — "
        pw = draw.textlength(prefix, font=f_footer_kicker)
        # Wrap combined text across content_w
        words = body.split()
        first_line_words: list[str] = []
        rest_words: list[str] = []
        cur_w = pw
        overflowed = False
        for w in words:
            ww = draw.textlength(w + " ", font=f_footer_body)
            if not overflowed and cur_w + ww <= content_w:
                first_line_words.append(w)
                cur_w += ww
            else:
                overflowed = True
                rest_words.append(w)

        draw.text((margin_x, fy), prefix, font=f_footer_kicker, fill=TEAL)
        draw.text((margin_x + pw, fy), " ".join(first_line_words), font=f_footer_body, fill=INK_BODY)
        fy += 16
        if rest_words:
            for extra_line in wrap_text(draw, " ".join(rest_words), f_footer_body, content_w):
                draw.text((margin_x, fy), extra_line, font=f_footer_body, fill=INK_BODY)
                fy += 16
        fy += 4

    img.save(out_path, format="PNG", optimize=True)


if __name__ == "__main__":
    out = os.environ.get("DRAW_OUT", "entry.png")
    render(out)
