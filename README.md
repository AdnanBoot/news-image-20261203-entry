[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/AdnanBoot/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/AdnanBoot/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# World News — Thursday, 3 December 2026

Entry for the [make.fun `news-image-20261203`](https://make.fun/bounty/news-image-20261203) competition ("Sum up 3 December's world news in one image").

## Overview

`entry.png` is a deterministic 1024×1024 broadsheet rendered with Python and Pillow using DejaVu Serif Bold (masthead and headlines) and DejaVu Sans (body copy, kickers, stats strip, and footer).

- **Palette:** Ivory `#F7F2E7` background, Ink Navy `#14264C`, Burgundy `#7A1F2B` (lead story bar and `LEAD STORY` chip), Teal `#0E6B6B` (regional panels and footer kickers), Panel `#FBF8F1`, and Rules `#C8BFA8`.
- **Layout:** `WORLD NEWS` masthead with `GLOBAL EDITION` / `VERIFIED BRIEF` tags, `Thursday, 3 December 2026` dateline, markets/stats strip, a 2×3 panel grid (Ukraine/Kyiv lead story + Beijing, Omaha, Washington, Strait of Hormuz, and New Delhi), and three footer brief strips (Israel/West Bank, Sudan, and Oxford Word of the Year).

## Research & Verification

Every fact, headline, figure, and hedged phrasing in the broadsheet was cross-checked on 3 December 2026 against independent reporting from:

- **BBC**
- **Reuters**
- **OilPrice.com**
- **The Hindu**
- **Oxford University Press**

## Run Instructions

Verify `entry.png` integrity and copy it to the output directory (Python standard library only):

```bash
MAKEFUN_OUTPUT_DIR=/tmp/news03_out python3 main.py
```

Re-render `entry.png` deterministically (requires `Pillow` and DejaVu fonts in `/usr/share/fonts/truetype/dejavu`):

```bash
python3 draw.py
```
