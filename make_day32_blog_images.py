#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/9 Day 32 잘.의.정.바 블로그 삽화 6장 (대중용 4 + 임상 2).

Day 31과 같은 구성:
  대형병원 3D 조감도 배경(blur) + 검은 테두리 2D 종이인형 + 노란 메모지 + 좌상단 라벨 칩.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path("/workspace/work/content-automation-engine")
BG = ROOT / "assets/backgrounds/clinic_bg_4x3.png"
CHARS = ROOT / "assets/characters"
FONT_B = Path("/workspace/fonts/NanumGothic-Bold.ttf")
FONT_R = Path("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf")
OUT = ROOT / "content/2026-12-09-01/images"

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
    pad = blur * 3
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
    build("day32_pub1_chest_signal", "심근경색 조기 신호", ["doctor", "grandpa"],
          "가슴 통증 3가지", ["가슴 압박감 · 조임", "턱 · 목 · 왼쪽 팔", "식은땀 · 창백 · 숨참"])
    build("day32_pub2_call_119", "그 순간 할 일", ["doctor", "adult_woman"],
          "즉시 119", ["직접 운전 금지", "가족 기다리지 않기", "밤 · 주말도 응급실"])
    build("day32_pub3_safecall", "119안심콜", ["doctor", "grandma"],
          "미리 등록해 둘 것", ["지병 · 수술 이력 · 복용약", "보호자 · 도우미 연락처", "등록한 번호로 신고"])
    build("day32_pub4_cpr", "의식이 없다면", ["doctor", "adult_man"],
          "119 + 가슴압박", ["어깨 두드려 반응 확인", "즉시 119 신고", "심폐소생술 · AED"])
    build("day32_clin1_d2b", "시간이 심근을 살린다", ["doctor", "adult_man"],
          "D2B 90분", ["내원 10분 내 12유도 ECG", "증상 시작 시각 확보", "재관류 가능 병원 이송"])
    build("day32_clin2_atypical", "놓치기 쉬운 군", ["doctor", "grandma"],
          "비전형 증상", ["당뇨 · 고령 · 여성", "호흡곤란 · 실신 · 소화불량", "고혈압 · 당뇨 · 이상지질혈증"])
