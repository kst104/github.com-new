#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/3 올.주.선.이 통합 16:9 롱폼(720p) 썸네일 — 1280×720."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/workspace/work/content-automation-engine/assets")
BG = ROOT / "backgrounds" / "stock_bg_4x3.png"
MAN = ROOT / "characters" / "adult_man_transparent.png"
WOMAN = ROOT / "characters" / "adult_woman_transparent.png"
OUT = Path("/workspace/work/content-automation-engine/content/naver-1203")

FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Bold.otf"
if not Path(FONT).exists():
    FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
BOLD_FILE = "Bold" in FONT

W, H = 1280, 720


def font(s):
    return ImageFont.truetype(FONT, s)


SS = 4  # supersample: 이 폰트/PIL 조합은 일부 크기에서 글자 아래가 잘려 4배로 그린 뒤 줄인다


def text(im, xy, s, f, fill, anchor="la"):
    size = f.size
    big = ImageFont.truetype(FONT, size * SS)
    tmp = Image.new("RGBA", (int(size * SS * len(s) * 1.2) + 80, size * SS * 3), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.text((40, 40), s, font=big, fill=fill)
    bbox = tmp.getbbox()
    if bbox is None:
        return
    glyph = tmp.crop(bbox)
    glyph = glyph.resize((max(1, glyph.width // SS), max(1, glyph.height // SS)), Image.LANCZOS)
    x, y = xy
    if anchor.startswith("m"):
        x -= glyph.width // 2
    if anchor in ("mm", "lm"):
        y -= glyph.height // 2
    im.alpha_composite(glyph, (int(x), int(y)))


bg = Image.open(BG).convert("RGBA")
# 4:3 → 16:9 : crop vertically, keep center
ratio = W / H
h_crop = int(bg.width / ratio)
top = (bg.height - h_crop) // 2
canvas = bg.crop((0, top, bg.width, top + h_crop)).resize((W, H), Image.LANCZOS)

veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(veil)
vd.rectangle([0, 0, 700, H], fill=(0, 0, 0, 120))
canvas = Image.alpha_composite(canvas, veil.filter(ImageFilter.GaussianBlur(40)))

# characters on the right
man = Image.open(MAN).convert("RGBA")
woman = Image.open(WOMAN).convert("RGBA")
ch = 520
man = man.resize((int(man.width * ch / man.height), ch), Image.LANCZOS)
woman = woman.resize((int(woman.width * ch / woman.height), ch), Image.LANCZOS)
gap = 10
x0 = W - (man.width + woman.width + gap) - 40
base = H - 8
canvas.alpha_composite(man, (x0, base - man.height))
canvas.alpha_composite(woman, (x0 + man.width + gap, base - woman.height))

# left text block
text(canvas, (56, 54), "12/3 올.주.선.이", font(34), (255, 214, 102))
text(canvas, (56, 104), "코스피", font(46), (255, 255, 255))
text(canvas, (56, 162), "5,518.27", font(96), (255, 214, 102))
text(canvas, (56, 276), "+3.17%  5,500선 탈환", font(46), (52, 211, 153))
text(canvas, (56, 348), "외국인 +7,467억 · 기관 +7,321억", font(33), (255, 255, 255))
text(canvas, (56, 396), "개인 -2조4,043억 순매도", font(30), (203, 213, 225))
text(canvas, (56, 460), "외국인 선물 +1,873계약", font(33), (255, 255, 255))
text(canvas, (56, 506), "장 막판 -1,678계약 · 장초반 주의", font(30), (251, 146, 60))

# bottom direction strip
strip = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(strip)
sd.rectangle([0, H - 82, W, H], fill=(13, 18, 28, 215))
canvas = Image.alpha_composite(canvas, strip)
text(canvas, (56, H - 58), "오늘 주식 ▲ 중상승   ·   내일 주식 ▲ 보합~약상승   ·   선물 ▼ 보합~약하락",
     font(30), (255, 255, 255))

out = OUT / "thumb-longform-oljusuni-1203.png"
canvas.convert("RGB").save(out, quality=95)
print("saved", out, canvas.size)
