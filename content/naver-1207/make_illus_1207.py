#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/4 올.주.선.이 13회차 블로그 삽화 (1200x900) — 칠판 배경 + 보람·가온 종이인형 + 헤드라인."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/workspace/work/content-automation-engine/assets")
BG = ROOT / "backgrounds" / "stock_bg_4x3.png"
MAN = ROOT / "characters" / "adult_man_transparent.png"    # 보람
WOMAN = ROOT / "characters" / "adult_woman_transparent.png"  # 가온
OUT = Path("/workspace/work/content-automation-engine/content/naver-1207")
OUT.mkdir(parents=True, exist_ok=True)

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Bold.otf"
if not Path(FONT).exists():
    FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
IS_BOLD_FILE = "Bold" in FONT


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size)


def draw_bold(im, xy, txt, f, fill, w=2):
    d = ImageDraw.Draw(im)
    x, y = xy
    if IS_BOLD_FILE:
        d.text((x, y), txt, font=f, fill=fill)
        return
    for dx in range(-w, w + 1):
        for dy in range(-w, w + 1):
            d.text((x + dx, y + dy), txt, font=f, fill=fill)


def center_x(im, txt, f):
    d = ImageDraw.Draw(im)
    w = d.textlength(txt, font=f)
    return (im.width - w) / 2


def compose(headline, sub, out_name, accent=(255, 214, 102), head_size=58):
    bg = Image.open(BG).convert("RGBA")
    canvas = bg.copy()

    veil = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(veil)
    vd.rectangle([0, 0, canvas.width, 300], fill=(0, 0, 0, 95))
    vd.rectangle([0, 640, canvas.width, canvas.height], fill=(0, 0, 0, 75))
    canvas = Image.alpha_composite(canvas, veil.filter(ImageFilter.GaussianBlur(30)))

    man = Image.open(MAN).convert("RGBA")
    woman = Image.open(WOMAN).convert("RGBA")
    h = 460
    man = man.resize((int(man.width * h / man.height), h), Image.LANCZOS)
    woman = woman.resize((int(woman.width * h / woman.height), h), Image.LANCZOS)
    gap = 40
    total = man.width + woman.width + gap
    x0 = (canvas.width - total) // 2
    base_y = canvas.height - 10
    canvas.alpha_composite(man, (x0, base_y - man.height))
    canvas.alpha_composite(woman, (x0 + man.width + gap, base_y - woman.height))

    f_head = font(head_size)
    f_sub = font(36)
    y = 56
    for line in headline:
        draw_bold(canvas, (center_x(canvas, line, f_head), y), line, f_head, accent)
        y += head_size + 26
    y += 6
    for line in sub:
        draw_bold(canvas, (center_x(canvas, line, f_sub), y), line, f_sub, (255, 255, 255), w=1)
        y += 50

    canvas.convert("RGB").save(OUT / out_name, quality=95)
    print("saved", OUT / out_name, canvas.size)


compose(
    ["코스피 5,223.94  -0.34%"],
    ["보안 업종 +18.85% · 상한가 14개", "상승 625개 · 외국인 -5,863억"],
    "illus-market-1207.png",
)

compose(
    ["외국인 콜 +285억 · 풋 +50억"],
    ["선물 -1,884계약 · 미결제 -19,527", "베이시스 -0.44 · 감마 플립 761.9"],
    "illus-flow-1207.png",
)
