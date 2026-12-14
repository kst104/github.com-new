#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/14 Day 37 잘.의.정.바 블로그 삽화 4장 (대중용 2 + 임상 2).

12/13 Day 36과 같은 구성:
  대형병원 3D 조감도 배경(blur) + 검은 테두리 2D 종이인형 + 노란 메모지 + 좌상단 라벨 칩.
출력: tmp/gh-new/content/jal-1214/img1.png ~ img4.png
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path("/workspace/work/content-automation-engine")
BG = ROOT / "assets/backgrounds/clinic_bg_4x3.png"
CHARS = ROOT / "assets/characters"
FONT_B = Path("/workspace/fonts/NanumGothic-Bold.ttf")
FONT_R = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf")
OUT = Path("/workspace/tmp/gh-new/content/jal-1214")

W, H = 1200, 900
MEMO = (255, 224, 102)
MEMO_EDGE = (240, 202, 66)
INK = (45, 38, 30)
LABEL_INK = (55, 48, 40)


def font(path, size):
    return ImageFont.truetype(str(path), size)


def rounded(size, radius, fill, outline=None, width=1):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=fill,
                        outline=outline, width=width)
    return img


def paste_with_shadow(canvas, img, xy, blur=10, alpha=70, offset=(0, 6)):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, alpha), (0, 0), img.getchannel("A"))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)),
                           (xy[0] + offset[0], xy[1] + offset[1]))
    canvas.alpha_composite(img, xy)


def base():
    bg = Image.open(BG).convert("RGB").resize((W, H), Image.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(4))
    bg = ImageEnhance.Brightness(bg).enhance(0.94)
    return bg.convert("RGBA")


def place_char(canvas, name, height, left, baseline):
    im = Image.open(CHARS / f"{name}_transparent.png").convert("RGBA")
    im = im.resize((int(im.width * height / im.height), height), Image.LANCZOS)
    paste_with_shadow(canvas, im, (left, baseline - height), blur=6, alpha=55, offset=(0, 5))


def label_chip(canvas, text):
    f = font(FONT_B, 23)
    box = rounded((int(f.getlength(text)) + 40, 48), 24, (255, 255, 255, 255))
    paste_with_shadow(canvas, box, (50, 52), blur=8, alpha=60, offset=(0, 4))
    ImageDraw.Draw(canvas).text((70, 63), text, font=f, fill=LABEL_INK)


def memo_card(canvas, title, lines, x=672, y=175, w=500):
    f_t = font(FONT_R, 31)
    f_b = font(FONT_R, 25)
    body = []
    for ln in lines:
        if f_b.getlength(ln) <= w - 72:
            body.append(ln)
            continue
        cur = ""
        for ch in ln:
            if f_b.getlength(cur + ch) > w - 72:
                body.append(cur)
                cur = ch
            else:
                cur += ch
        body.append(cur)
    h = 86 + 48 * len(body) + 18
    card = rounded((w, h), 16, MEMO + (255,), outline=MEMO_EDGE + (255,), width=3)
    paste_with_shadow(canvas, card, (x, y), blur=12, alpha=85, offset=(0, 7))
    d = ImageDraw.Draw(canvas)
    d.text((x + 30, y + 26), title, font=f_t, fill=INK, stroke_width=1, stroke_fill=INK)
    yy = y + 86
    for ln in body:
        d.text((x + 30, yy), ln, font=f_b, fill=INK)
        yy += 48
    tape = Image.new("RGBA", (150, 58), (234, 234, 232, 232))
    tape = tape.rotate(-3, expand=True, resample=Image.BICUBIC)
    canvas.alpha_composite(tape, (x + w // 2 - 75, y - 34))


def build(name, chip, chars, title, lines):
    canvas = base()
    heights = [470, 432, 404]
    lefts = [150, 350, 492]
    for i, c in enumerate(chars):
        place_char(canvas, c, heights[i], lefts[i], 812)
    label_chip(canvas, chip)
    memo_card(canvas, title, lines)
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{name}.png"
    canvas.convert("RGB").save(p, "PNG", optimize=True)
    print(p.name, p.stat().st_size)


if __name__ == "__main__":
    build("img1", "빙판길 낙상", ["doctor", "grandpa"],
          "부딪힌 뒤 3분",
          ["의식을 잃었나", "기억이 끊겼나", "두 번 넘게 토했나"])
    build("img2", "119·응급실", ["doctor", "adult_man"],
          "이럴 땐 바로 119",
          ["깨우기 어려운 졸림", "한쪽 팔다리 힘 빠짐", "말이 어눌해짐"])
    build("img3", "CT 결정 기준", ["doctor", "adult_woman"],
          "고위험 5·중위험 2",
          ["GCS 15 미만 2시간", "65세 이상·혈전약", "구토 2회·위험 기전"])
    build("img4", "혈전약 복용자", ["doctor", "grandma"],
          "8시간 안에 CT",
          ["지연 출혈 약 2%", "새 증상이면 즉시", "혼자 두지 않기"])
