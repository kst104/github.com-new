#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""올.주.선.이 12/2 쇼츠 9:16 커스텀 썸네일 2종 (중앙 2:3 안전영역 배치).

출력: downloads/thumb-oljusuni-1202-market.png / -flow.png (1080x1920)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
SAFE = (150, 1770)          # 중앙 2:3 안전영역(세로)
BG = Path("/workspace/work/content-automation-engine/assets/backgrounds/stock_bg_9x16.png")
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
OUT = Path("/workspace/downloads")

BADGE_Y = 268
TEXT_Y = 790
INFO_Y = 1310
WHITE = (255, 255, 255)
YELLOW = (255, 214, 51)
ORANGE = (255, 106, 26)


def f(size):
    return ImageFont.truetype(FONT, size)


def fit(text, max_w, start=150, min_size=48):
    size = start
    while size > min_size:
        ft = f(size)
        if ft.getbbox(text)[2] <= max_w:
            return ft
        size -= 4
    return f(min_size)


def draw_center(d, y, text, font, fill, stroke=14, gap=44):
    bb = font.getbbox(text)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]
    d.text(((W - tw) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill,
           stroke_width=stroke, stroke_fill=(0, 0, 0))
    return y + th + gap


def pill(d, cx, y, text, font, pad_x=44, pad_y=20, fill=(0, 0, 0, 170), txt=WHITE):
    bb = font.getbbox(text)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    box = [cx - tw / 2 - pad_x, y, cx + tw / 2 + pad_x, y + th + pad_y * 2]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(box, radius=(box[3] - box[1]) / 2, fill=fill)
    return layer, (cx - tw / 2 - bb[0], y + pad_y - bb[1]), box


def build(out_path, badge, lines, info, bottom):
    base = Image.open(BG).convert("RGB").resize((W, H), Image.LANCZOS)
    base = base.filter(ImageFilter.GaussianBlur(3))

    # 어둡게 + 위아래 그라데이션
    dark = Image.new("RGBA", (W, H), (6, 10, 18, 146))
    base = Image.alpha_composite(base.convert("RGBA"), dark)
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        if y < 420:
            a = int(120 * (1 - y / 420))
        elif y > 1420:
            a = int(150 * ((y - 1420) / 500))
        else:
            a = 0
        if a:
            gd.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    base = Image.alpha_composite(base, grad)

    d = ImageDraw.Draw(base)

    # 상단 배지
    bf = f(62)
    layer, pos, box = pill(d, W / 2, BADGE_Y, badge, bf, fill=ORANGE + (255,), txt=(255, 255, 255))
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay2).rounded_rectangle(box, radius=(box[3] - box[1]) / 2, fill=ORANGE + (255,))
    base = Image.alpha_composite(base, lay2)
    d = ImageDraw.Draw(base)
    d.text(pos, badge, font=bf, fill=WHITE, stroke_width=4, stroke_fill=(120, 40, 0))

    # 중앙 큰 문구 (2~3줄)
    y = TEXT_Y
    for text, color, size in lines:
        fn = fit(text, 920, start=size)
        y = draw_center(d, y, text, fn, color)

    # 중간 정보 칩
    if info:
        inf = f(58)
        bb2 = inf.getbbox(info)
        tw2 = bb2[2] - bb2[0]
        ih = bb2[3] - bb2[1] + 40
        iy = INFO_Y
        lay4 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay4).rounded_rectangle(
            [W / 2 - tw2 / 2 - 40, iy, W / 2 + tw2 / 2 + 40, iy + ih], radius=ih / 2,
            fill=(0, 0, 0, 165))
        base = Image.alpha_composite(base, lay4)
        d = ImageDraw.Draw(base)
        d.text((W / 2 - tw2 / 2 - bb2[0], iy + 20 - bb2[1]), info, font=inf, fill=(255, 226, 120))

    # 하단 방향 pill
    bf2 = f(50)
    bb = bf2.getbbox(bottom)
    tw = bb[2] - bb[0]
    ph = bb[3] - bb[1] + 44
    py = 1560
    lay3 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay3).rounded_rectangle(
        [W / 2 - tw / 2 - 46, py, W / 2 + tw / 2 + 46, py + ph], radius=ph / 2,
        fill=(255, 255, 255, 235))
    base = Image.alpha_composite(base, lay3)
    d = ImageDraw.Draw(base)
    d.text((W / 2 - tw / 2 - bb[0], py + 22 - bb[1]), bottom, font=bf2, fill=(18, 18, 18))

    base.convert("RGB").save(out_path, quality=95)
    print("saved", out_path, base.size)


if __name__ == "__main__":
    build(OUT / "thumb-oljusuni-1202-market.png",
          "12/2 시황 · 11회차",
          [("SK하이닉스 +20% 뒤", WHITE, 118),
           ("차익실현 소화", YELLOW, 152),
           ("코스피 5,348 마감", WHITE, 126)],
          "외국인 +9,568억 · 반도체 수급 -8,191억",
          "오늘 ▲약상승 · 내일 ▲약상승~중상승")
    build(OUT / "thumb-oljusuni-1202-flow.png",
          "12/2 선물·수급 · 11회차",
          [("외국인 선물 -84계약", WHITE, 108),
           ("6,200 다이렉트", YELLOW, 148),
           ("밀리면 산다", WHITE, 140)],
          "미결제 -4,810 · 베이시스 -0.49",
          "오늘 ▲약상승 · 내일 ▲약상승~중상승")
