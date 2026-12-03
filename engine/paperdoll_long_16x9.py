#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""잘.의.정.바 / MedFact Check / 医療の真実チェック 16:9 롱폼 엔진 (2026-12-03 모션그래픽 개정).

1920x1080 가로 롱폼용 종이인형 레이아웃 + 모션그래픽.
- 상단 헤더 170px: 흰 바탕 + 제목(브랜드) + 브랜드·키워드 줄 + 진행률 바
- 본문 910px: 16:9 병원/주식 배경(Ken Burns) + 검은 테두리 2D 종이인형(호흡·끄덕임·스포트라이트 줌)
  + 삽화 카드(Ken Burns) + 노란 메모지(줄 단위 순차 등장) + 배지(팝인)
  + 애니메이션 인포그래픽(레이노 3단계 색 변화 / 일차성·이차성 비교표 / 응급 체크리스트)
- 장면 전환: 크로스 디졸브
- 하단: 자막 밴드(어두운 반투명) + 브랜드 하단 문구(작은 흰 pill)

음성은 paperdoll_video_engine의 Typecast 합성·립싱크·자막 유틸을 그대로 재사용한다.
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

from engine.paperdoll_video_engine import (  # noqa: F401
    FFMPEG_PATH, CHARS, BG_DIR, MOUTH_ANCHORS, ORANGE, INK, GREY,
    font, bold_text, fit_font, cover_crop, rounded_panel, char_sprite, shadow_sprite,
    mouth_sprite, face_color, synthesize, build_audio, load_voice_config,
)

W, H = 1920, 1080
FPS = 24
HEADER_H = 170
BODY_H = H - HEADER_H
CHAR_BASELINE = 900
CAPTION_CY = 958
FOOTER_Y = 1006
XFADE = 0.42          # 장면 전환 크로스 디졸브 길이(초)
KB_OVER = 1.15        # 배경 Ken Burns용 여유 배율

CLINIC_BG_4X3 = BG_DIR / "clinic_bg_4x3_선명원본.png"
STOCK_BG_4X3 = BG_DIR / "stock_bg_4x3.png"

BRAND = "잘.의.정.바"
TITLE = "잘못된 의료 정보 바로잡기"
FOOTER = "잘.의.정.바 · 자세한 칼럼은 댓글 참조"
SUBSCRIBE = "구독·알림·좋아요는 힘이 됩니다"

THEME = {"brand": BRAND, "title": TITLE, "footer": FOOTER, "subscribe": SUBSCRIBE,
         "bg": CLINIC_BG_4X3, "subtitle_prefix": ""}
BRAND_BG = {"올.주.선.이": STOCK_BG_4X3}


def set_theme(**kwargs):
    for key, value in kwargs.items():
        if key in THEME and value is not None:
            THEME[key] = value
    for key in ("bg", "bg_path"):
        _CACHE.pop(key, None)
    _HEADER.clear()
    _FOOTER.clear()
    _STAGE.clear()


_CACHE: dict = {}
_HEADER: dict = {}
_FOOTER: dict = {}
_STAGE: dict = {}


# ------------------------------------------------------------------ 이징
def _ease_out(p: float) -> float:
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def _ease_in_out(p: float) -> float:
    p = max(0.0, min(1.0, p))
    return p * p * (3 - 2 * p)


def _ease_back(p: float) -> float:
    p = max(0.0, min(1.0, p))
    c1 = 1.24
    return 1 + (c1 + 1) * (p - 1) ** 3 + c1 * (p - 1) ** 2


def _clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def _blit(dst: Image.Image, src: Image.Image, pos, alpha: float = 1.0):
    """알파를 곱해 RGBA 프레임에 얹는다. 알파 1이면 그대로 composite."""
    if alpha >= 0.995:
        dst.alpha_composite(src, (int(pos[0]), int(pos[1])))
    elif alpha > 0.004:
        mask = src.getchannel("A").point(lambda v: int(v * alpha))
        dst.paste(src, (int(pos[0]), int(pos[1])), mask)


# ------------------------------------------------------------------ 배경·레이어
def _bg_full() -> Image.Image:
    path = THEME.get("bg") or BRAND_BG.get(THEME.get("brand"), CLINIC_BG_4X3)
    if _CACHE.get("bg_path") != path:
        raw = Image.open(path).convert("RGB")
        fw, fh = int(W * KB_OVER), int(BODY_H * KB_OVER)
        bg = cover_crop(raw, fw, fh, bias=0.42)
        bg = bg.filter(ImageFilter.GaussianBlur(4))
        bg = ImageEnhance.Brightness(bg).enhance(0.94)
        _CACHE["bg"] = bg
        _CACHE["bg_path"] = path
    return _CACHE["bg"]


def kb_body(t: float, total: float) -> Image.Image:
    """전체 영상에 걸친 아주 느린 줌인·패닝 (Ken Burns)."""
    full = _bg_full()
    fw, fh = full.size
    p = t / max(1.0, total)
    span = 1.012 + 0.048 * (0.5 - 0.5 * math.cos(2 * math.pi * (p * 1.6 + 0.15)))
    vw, vh = W * span, BODY_H * span
    cx = fw * (0.5 + 0.035 * math.sin(2 * math.pi * (p * 1.15 + 0.05)))
    cy = fh * (0.47 + 0.025 * math.cos(2 * math.pi * (p * 0.95 + 0.2)))
    x0 = min(max(0.0, cx - vw / 2), fw - vw)
    y0 = min(max(0.0, cy - vh / 2), fh - vh)
    crop = full.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh)))
    return crop.resize((W, BODY_H), Image.BILINEAR)


def _header_img(topic_keyword: str) -> Image.Image:
    key = ("h", THEME["brand"], THEME["title"], THEME["subscribe"], topic_keyword)
    if key in _HEADER:
        return _HEADER[key]
    img = Image.new("RGBA", (W, HEADER_H), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([64, 40, 74, 104], fill=ORANGE)
    f_title, _ = fit_font(THEME["title"], 1180, 52, 34)
    bold_text(d, (96, 44), THEME["title"], f_title, INK, weight=2)
    sub = f"{THEME['brand']} · {topic_keyword}" if topic_keyword else THEME["brand"]
    f_sub, _ = fit_font(sub, 1500, 32, 22)
    d.text((96, 108), sub, font=f_sub, fill=GREY)
    f_, bb = fit_font(THEME["subscribe"], 460, 26, 18)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    panel = rounded_panel((tw + 48, th + 26), (th + 26) // 2, ORANGE + (255,))
    img.alpha_composite(panel, (W - panel.width - 64, (HEADER_H - panel.height) // 2))
    d = ImageDraw.Draw(img)
    d.text((W - 64 - panel.width // 2, HEADER_H // 2), THEME["subscribe"], font=f_,
           fill=(255, 255, 255), anchor="mm")
    d.line([(0, HEADER_H - 4), (W, HEADER_H - 4)], fill=(226, 226, 226), width=4)
    _HEADER[key] = img
    return img


def _footer_img() -> Image.Image:
    key = ("f", THEME["footer"])
    if key in _FOOTER:
        return _FOOTER[key]
    f = font(23)
    text = THEME["footer"]
    bb = f.getbbox(text)
    tw = bb[2] - bb[0]
    canvas = Image.new("RGBA", (tw + 60, 64), (0, 0, 0, 0))
    panel = rounded_panel((tw + 36, 44), 12, (255, 255, 255, 165))
    canvas.alpha_composite(panel, (12, 6))
    d = ImageDraw.Draw(canvas)
    d.text((12 + panel.width // 2, 6 + 22), text, font=f, fill=(55, 55, 55, 255), anchor="mm")
    _FOOTER[key] = canvas
    return canvas


def _caption_img(text: str):
    text = (text or "").strip()
    if not text:
        return None, (0, 0)
    max_w = 1640
    f, bb = fit_font(text, max_w, 50, 30)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 40, 20
    pw = min(W - 120, tw + pad_x * 2)
    ph = th + pad_y * 2
    panel = rounded_panel((pw, ph), 14, (10, 10, 10, 178))
    bold_text(ImageDraw.Draw(panel), (pw // 2, ph // 2), text, f, (255, 255, 255), anchor="mm", weight=2)
    return panel, ((W - pw) // 2, CAPTION_CY - ph // 2)


def _banner_img(chapter: str):
    if not chapter:
        return None
    f, bb = fit_font(chapter, 900, 32, 22)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = 22, 12
    panel = rounded_panel((tw + pad_x * 2, th + pad_y * 2), 12, (20, 20, 20, 165))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle([0, 0, 6, panel.height - 1], radius=3, fill=ORANGE + (255,))
    d.text((pad_x + 8, pad_y), chapter, font=f, fill=(255, 255, 255, 248))
    return panel


def _badge_img(text: str):
    f, bb = fit_font(text, 1200, 30, 20)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    panel = rounded_panel((tw + 44, th + 24), 12, ORANGE + (245,))
    d = ImageDraw.Draw(panel)
    d.text((panel.width // 2, panel.height // 2), text, font=f, fill=(255, 255, 255), anchor="mm")
    return panel


# ------------------------------------------------------------------ 메모지
def _memo_parts(lines: list[str], width: int = 470):
    """노란 메모지를 (판, 줄 이미지들)로 나눠 줄 단위 순차 등장을 가능하게 한다."""
    head_f, body_f = font(30), font(25)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    rows = []          # (is_head, first, text)
    for i, ln in enumerate(lines):
        f = head_f if i == 0 else body_f
        cur, first = "", True
        for word in ln.split(" "):
            trial = (cur + " " + word).strip()
            if tmp.textlength(trial, font=f) <= width - 66 or not cur:
                cur = trial
            else:
                rows.append((i == 0, first, cur))
                first = False
                cur = word
        if cur:
            rows.append((i == 0, first, cur))

    height = 34 + sum(48 if h else 38 for h, _, _ in rows) + 18
    note = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    grad = Image.new("RGBA", (width, height))
    gd = ImageDraw.Draw(grad)
    top, bot = (255, 238, 138), (253, 216, 96)
    for yy in range(height):
        t = yy / max(1, height - 1)
        gd.line([(0, yy), (width, yy)],
                fill=tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3)) + (255,))
    mask = Image.new("L", (width, height), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, width - 1, height - 1], radius=14, fill=250)
    note.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(note)
    d.rounded_rectangle([1, 1, width - 2, height - 2], radius=14, outline=(214, 176, 44, 220), width=3)
    tape = Image.new("RGBA", (110, 34), (255, 252, 235, 135))
    note.alpha_composite(tape.rotate(-8, expand=True, resample=Image.BICUBIC), (24, -14))

    bullets = []
    cy = 24
    bi = 0
    for is_head, first, txt in rows:
        if is_head:
            bold_text(d, (32, cy), txt, head_f, (58, 38, 8, 255), weight=1)
            cy += 48
        else:
            # 줄 하나를 잘라 별도 이미지로 만든다(대사 타이밍에 맞춰 순차 등장)
            li = Image.new("RGBA", (width - 40, 40), (0, 0, 0, 0))
            ld = ImageDraw.Draw(li)
            if first:
                ld.ellipse([12, 13, 19, 20], fill=(120, 84, 20, 255))
            ld.text((32, 0), txt, font=body_f, fill=(46, 38, 26, 255))
            bullets.append((li, (20, cy - 2), bi))
            bi += 1
            cy += 38
    return note, bullets


# ------------------------------------------------------------------ 인포그래픽 (디자인 좌표계)
class L:
    """한 장면 안에서 시간에 맞춰 나타나는 레이어."""
    __slots__ = ("img", "pos", "t_in", "dur", "anim", "t_out", "_scaled", "base_alpha")

    def __init__(self, img, pos, t_in=0.0, dur=0.5, anim="fade", t_out=None, base_alpha=1.0):
        self.img = img
        self.pos = pos
        self.t_in = t_in
        self.dur = dur
        self.anim = anim
        self.t_out = t_out
        self.base_alpha = base_alpha
        self._scaled = {}


def _shadowed(img: Image.Image, pad=30, blur=13) -> tuple[Image.Image, int]:
    canvas = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + img.width, pad + img.height + 8],
                                        radius=26, fill=(0, 0, 0, 95))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(sh)
    canvas.alpha_composite(img, (pad, pad))
    return canvas, pad


def _card(w, h, radius=26, fill=(255, 255, 255, 246), border=(226, 226, 226, 255)):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle([3, 3, w - 4, h - 4], radius=radius, fill=fill,
                                         outline=border, width=3)
    return img


def _finger(w, h, color, edge):
    """손가락 모양: 그림자 + 둥근 막대 + 손톱 하이라이트."""
    pad = 12
    img = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + w, pad + h + 8], radius=w // 2,
                                        fill=(40, 40, 40, 95))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=w // 2, fill=color + (255,),
                        outline=edge + (255,), width=max(3, int(w * 0.04)))
    hi = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(hi).rounded_rectangle([pad + int(w * 0.16), pad + 16,
                                         pad + int(w * 0.40), pad + h - 22],
                                        radius=int(w * 0.12), fill=(255, 255, 255, 82))
    img.alpha_composite(hi)
    d.rounded_rectangle([pad + int(w * 0.24), pad + 20, pad + int(w * 0.76), pad + 84],
                        radius=22, fill=(255, 252, 246, 235), outline=edge + (210,), width=3)
    return img, pad


def graphic_raynaud(data: dict, focus: int | None = None):
    """레이노 3단계 색 변화 다이어그램 (흰색 → 파란색 → 붉은색)."""
    bw, bh, s = 1280, 660, 1.0
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (52, 24), data["title"], font(44), INK, weight=1)
    d.text((54, 88), data["sub"], font=font(24), fill=GREY)

    colors = [((252, 252, 248), (150, 150, 144)), ((96, 156, 216), (56, 110, 174)),
              ((216, 92, 80), (164, 50, 42))]
    layers: list[L] = []
    col_x = [int(bw * f) for f in (0.215, 0.5, 0.785)]
    fy, fh, fw = 236, 196, 104
    for i, (label, name, desc) in enumerate(data["stages"]):
        cx = col_x[i]
        t0 = 0.25 + i * 0.62
        dim = 0.4 if (focus is not None and i != focus) else 1.0
        badge = Image.new("RGBA", (54, 54), (0, 0, 0, 0))
        bd = ImageDraw.Draw(badge)
        bd.ellipse([0, 0, 53, 53], fill=(28, 28, 28, 255))
        bd.text((27, 26), str(i + 1), font=font(28), fill=(255, 255, 255), anchor="mm")
        layers.append(L(badge, (cx - 27, fy - 68), t0, 0.35, "pop", base_alpha=dim))
        fg, pad = _finger(fw, fh, *colors[i])
        layers.append(L(fg, (cx - fg.width // 2, fy - pad), t0 + 0.05, 0.5, "up", base_alpha=dim))
        bb = font(31).getbbox(name)
        nimg = Image.new("RGBA", (bb[2] - bb[0] + 6, bb[3] - bb[1] + 12), (0, 0, 0, 0))
        bold_text(ImageDraw.Draw(nimg), (3, 2 - bb[1]), name, font(31), INK, weight=1)
        layers.append(L(nimg, (cx - nimg.width // 2, fy + fh + 18), t0 + 0.2, 0.4, "up",
                        base_alpha=dim))
        bb2 = font(23).getbbox(desc)
        dimg = Image.new("RGBA", (bb2[2] - bb2[0] + 6, bb2[3] - bb2[1] + 12), (0, 0, 0, 0))
        ImageDraw.Draw(dimg).text((3, 2 - bb2[1]), desc, font=font(23), fill=GREY)
        layers.append(L(dimg, (cx - dimg.width // 2, fy + fh + 60), t0 + 0.3, 0.4, "up",
                        base_alpha=dim))
        if focus is not None and i == focus:
            ring = Image.new("RGBA", (fw + 40, fh + 40), (0, 0, 0, 0))
            ImageDraw.Draw(ring).rounded_rectangle([3, 3, fw + 36, fh + 36], radius=(fw + 40) // 2,
                                                  outline=(238, 108, 22, 255), width=6)
            layers.append(L(ring, (cx - ring.width // 2, fy - 20), 0.2, 0.4, "pop"))
    bb = font(26).getbbox(data["timer"])
    pw, ph = bb[2] - bb[0] + 52, bb[3] - bb[1] + 30
    pill = rounded_panel((pw, ph), ph // 2, (34, 34, 34, 242))
    ImageDraw.Draw(pill).text((pw // 2, ph // 2), data["timer"], font=font(26),
                              fill=(255, 255, 255), anchor="mm")
    layers.append(L(pill, ((bw - pw) // 2, bh - ph - 18), 2.25, 0.5, "pop"))
    return card, layers, (bw, bh)


def graphic_compare(data: dict, focus: int | None = None):
    """일차성 vs 이차성 감별 비교표 (항목 순차 점등)."""
    bw, bh = 1420, 700
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (48, 18), data["title"], font(42), INK, weight=1)

    lab_x, col1_x, col2_x = 46, 372, 900
    head_y, row_h = 104, 96
    left_w, right_w = col2_x - col1_x - 12, bw - col2_x - 40
    layers: list[L] = []
    h1 = _card(left_w, 70, radius=14, fill=(228, 245, 232, 255), border=(150, 200, 160, 255))
    bold_text(ImageDraw.Draw(h1), (left_w // 2, 35), data["left_head"], font(28),
              (28, 92, 46), anchor="mm", weight=1)
    h2 = _card(right_w, 70, radius=14, fill=(253, 231, 227, 255), border=(220, 150, 140, 255))
    bold_text(ImageDraw.Draw(h2), (right_w // 2, 35), data["right_head"], font(28),
              (150, 40, 30), anchor="mm", weight=1)
    layers.append(L(h1, (col1_x, head_y), 0.15, 0.45, "down"))
    layers.append(L(h2, (col2_x, head_y), 0.3, 0.45, "down"))

    y0 = 196
    for i, (lab, a, b) in enumerate(data["rows"]):
        y = y0 + i * row_h
        t0 = 0.75 + i * 0.72
        dim = 0.45 if (focus is not None and i != focus) else 1.0
        f_lab = fit_font(lab, col1_x - lab_x - 26, 27, 18)[0]
        limg = Image.new("RGBA", (col1_x - lab_x, 40), (0, 0, 0, 0))
        ImageDraw.Draw(limg).text((0, 0), lab, font=f_lab, fill=(70, 70, 70, 255))
        layers.append(L(limg, (lab_x, y + 24), t0, 0.4, "left", base_alpha=dim))
        a_img = Image.new("RGBA", (left_w, 56), (0, 0, 0, 0))
        ImageDraw.Draw(a_img).rounded_rectangle([0, 0, left_w - 1, 55], radius=12,
                                               fill=(240, 250, 242, 255))
        fa = fit_font(a, left_w - 26, 28, 17)[0]
        ImageDraw.Draw(a_img).text((left_w // 2, 28), a, font=fa, fill=(32, 96, 52), anchor="mm")
        layers.append(L(a_img, (col1_x, y + 4), t0 + 0.08, 0.4, "up", base_alpha=dim))
        b_img = Image.new("RGBA", (right_w, 56), (0, 0, 0, 0))
        ImageDraw.Draw(b_img).rounded_rectangle([0, 0, right_w - 1, 55], radius=12,
                                               fill=(255, 241, 236, 255))
        fb = fit_font(b, right_w - 26, 28, 17)[0]
        ImageDraw.Draw(b_img).text((right_w // 2, 28), b, font=fb, fill=(168, 52, 34), anchor="mm")
        layers.append(L(b_img, (col2_x, y + 4), t0 + 0.16, 0.4, "up", base_alpha=dim))
        hl = Image.new("RGBA", (right_w - 30, 4), ORANGE + (230,))
        layers.append(L(hl, (col2_x + 15, y + 64), t0 + 0.5, 0.35, "fade", base_alpha=dim))

    foot_f = fit_font(data["foot"], bw - 120, 26, 17)[0]
    bb = foot_f.getbbox(data["foot"])
    fw_, fh_ = bb[2] - bb[0] + 44, bb[3] - bb[1] + 28
    foot = rounded_panel((fw_, fh_), fh_ // 2, (34, 34, 34, 238))
    ImageDraw.Draw(foot).text((fw_ // 2, fh_ // 2), data["foot"], font=foot_f,
                              fill=(255, 255, 255), anchor="mm")
    layers.append(L(foot, ((bw - fw_) // 2, bh - fh_ - 20), 3.6, 0.5, "pop"))
    return card, layers, (bw, bh)


def graphic_checklist(data: dict, focus: int | None = None):
    """응급 위험 신호 체크리스트 (항목 순차 점등 + DO / DON'T 카드)."""
    bw, bh = 1280, 660
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (52, 22), data["title"], font(44), (150, 30, 26), weight=1)
    f_b = font(25)
    bb = f_b.getbbox(data["badge"])
    bwd, bhd = bb[2] - bb[0] + 40, bb[3] - bb[1] + 22
    badge = rounded_panel((bwd, bhd), bhd // 2, (196, 44, 36, 255))
    ImageDraw.Draw(badge).text((bwd // 2, bhd // 2), data["badge"], font=f_b,
                               fill=(255, 255, 255), anchor="mm")
    layers: list[L] = [L(badge, (bw - bwd - 40, 26), 0.15, 0.4, "pop")]

    y = 116
    box = 42
    for i, item in enumerate(data["items"]):
        t0 = 0.45 + i * 0.78
        dim = 0.45 if (focus is not None and i != focus) else 1.0
        f_i = fit_font(item, bw - 190, 32, 20)[0]
        row = Image.new("RGBA", (bw - 110, 60), (0, 0, 0, 0))
        rd = ImageDraw.Draw(row)
        rd.rounded_rectangle([0, 6, box, box + 6], radius=9, outline=(196, 44, 36, 255), width=3)
        rd.text((box + 22, 33), item, font=f_i, fill=(38, 30, 30), anchor="lm")
        layers.append(L(row, (56, y), t0, 0.4, "up", base_alpha=dim))
        check = Image.new("RGBA", (box, box), (0, 0, 0, 0))
        cd = ImageDraw.Draw(check)
        cd.rounded_rectangle([0, 0, box - 1, box - 1], radius=9, fill=(196, 44, 36, 255))
        cd.line([(10, 22), (18, 30), (32, 12)], fill=(255, 255, 255), width=5, joint="curve")
        layers.append(L(check, (56, y + 6), t0 + 0.28, 0.3, "pop", base_alpha=dim))
        y += 82

    cw, ch = (bw - 160) // 2, 112
    cy = bh - ch - 26
    do_card = _card(cw, ch, radius=18, fill=(232, 248, 236, 255), border=(140, 196, 152, 255))
    dd = ImageDraw.Draw(do_card)
    dd.ellipse([18, 20, 56, 58], fill=(38, 140, 74, 255))
    dd.line([(28, 40), (35, 48), (48, 30)], fill=(255, 255, 255), width=4, joint="curve")
    fd = fit_font(data["do"], cw - 84, 27, 17)[0]
    dd.text((70, 52), data["do"], font=fd, fill=(24, 84, 48), anchor="lm")
    dont_card = _card(cw, ch, radius=18, fill=(253, 237, 234, 255), border=(220, 152, 142, 255))
    nd = ImageDraw.Draw(dont_card)
    nd.ellipse([18, 20, 56, 58], fill=(190, 52, 42, 255))
    nd.line([(27, 29), (47, 49)], fill=(255, 255, 255), width=4)
    nd.line([(47, 29), (27, 49)], fill=(255, 255, 255), width=4)
    fn = fit_font(data["dont"], cw - 84, 27, 17)[0]
    nd.text((70, 52), data["dont"], font=fn, fill=(140, 34, 26), anchor="lm")
    layers.append(L(do_card, (56, cy), 3.0, 0.5, "up"))
    layers.append(L(dont_card, (56 + cw + 48, cy), 3.55, 0.5, "up"))
    return card, layers, (bw, bh)


GRAPHICS = {"raynaud3": graphic_raynaud, "compare": graphic_compare, "checklist": graphic_checklist}


def _scale_layers(layers, sx, sy):
    out = []
    for ly in layers:
        img = ly.img
        if abs(sx - 1) > 1e-3 or abs(sy - 1) > 1e-3:
            img = img.resize((max(1, int(img.width * sx)), max(1, int(img.height * sy))), Image.LANCZOS)
        out.append(L(img, (int(ly.pos[0] * sx), int(ly.pos[1] * sy)), ly.t_in, ly.dur, ly.anim,
                     ly.t_out, ly.base_alpha))
    return out


# ------------------------------------------------------------------ 무대(비트) 준비
def _char_scaled(name: str, height: int, step: int) -> Image.Image:
    key = ("cs", name, height, step)
    if key not in _CACHE:
        base = char_sprite(name, height)
        if step == 0:
            _CACHE[key] = base
        else:
            k = 1 + step * 0.005
            _CACHE[key] = base.resize((max(1, int(base.width * k)), max(1, int(base.height * k))),
                                      Image.BILINEAR)
    return _CACHE[key]


def _build_stage(idx: int, beat: dict, prev: dict | None, total: float) -> dict:
    stage: dict = {}
    stage["banner"] = _banner_img(beat.get("chapter", ""))
    stage["caption"], stage["caption_pos"] = _caption_img(beat.get("caption", ""))
    stage["badge"] = _badge_img(beat["badge"]) if beat.get("badge") else None
    stage["dur"] = float(beat.get("dur", 3.0))

    # 삽화 카드 (Ken Burns)
    if beat.get("illust"):
        box = tuple(beat.get("illust_box", (410, 176, 1510, 898)))
        bw, bh = box[2] - box[0], box[3] - box[1]
        src = Image.open(beat["illust"]).convert("RGB")
        big = cover_crop(src, bw, bh, bias=0.1)
        mask = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=18, fill=255)
        frame = Image.new("RGBA", (bw + 60, bh + 60), (0, 0, 0, 0))
        ImageDraw.Draw(frame).rounded_rectangle([30, 36, bw + 30, bh + 36], radius=22, fill=(0, 0, 0, 105))
        frame = frame.filter(ImageFilter.GaussianBlur(10))
        border = Image.new("RGBA", (bw + 60, bh + 60), (0, 0, 0, 0))
        ImageDraw.Draw(border).rounded_rectangle([30, 30, bw + 30, bh + 30], radius=18,
                                                outline=(255, 255, 255, 232), width=5)
        stage["card"] = {"big": big, "box": box, "bw": bw, "bh": bh, "mask": mask,
                         "shadow": frame, "border": border}

    # 메모지 (줄 단위 순차 등장)
    if beat.get("memo"):
        stage["memo"] = _memo_parts(beat["memo"], width=beat.get("memo_width", 470))

    # 인포그래픽
    if beat.get("graphic"):
        g = beat["graphic"]
        fn = GRAPHICS[g["type"]]
        box = tuple(g.get("box", (330, 200, 1590, 880)))
        bw, bh = box[2] - box[0], box[3] - box[1]
        card, layers, (dw, dh) = fn(g["data"], g.get("focus"))
        scale = min(bw / dw, bh / dh)
        if abs(scale - 1.0) > 1e-3:
            card = card.resize((max(1, int(dw * scale)), max(1, int(dh * scale))), Image.LANCZOS)
            layers = _scale_layers(layers, scale, scale)
        pad = max(16, int(30 * scale))
        sh_card, pad = _shadowed(card, pad=pad, blur=max(8, int(13 * scale)))
        cw, ch = card.size
        pos = (box[0] + (bw - cw) // 2, box[1] + (bh - ch) // 2)
        stage["graphic"] = {"card": sh_card, "layers": layers, "pos": pos,
                            "inner": (pos[0] + pad, pos[1] + pad)}

    # 캐스트: 이전 비트에 없던 캐릭터는 슬라이드 입장
    prev_names = {s["name"] for s in (prev or {}).get("cast", [])}
    cast = []
    for slot in beat.get("cast", []):
        cast.append({"name": slot["name"], "height": slot["height"], "cx": slot["cx"],
                     "new": slot["name"] not in prev_names,
                     "speaking": slot["name"] == beat.get("speaker")})
    stage["cast"] = cast
    stage["nod"] = bool(beat.get("nod"))
    stage["speaker"] = beat.get("speaker")
    stage["env"] = beat.get("env") or []
    return stage


def _stage(idx, beat, prev, total):
    key = (idx, id(beat))
    st = _STAGE.get(key)
    if st is None:
        st = _build_stage(idx, beat, prev, total)
        _STAGE[key] = st
    return st


# ------------------------------------------------------------------ 프레임
def render_beat(idx: int, beat: dict, prev: dict | None, local: float, t_global: float,
                total: float) -> Image.Image:
    stage = _stage(idx, beat, prev, total)
    frame = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    frame.paste(_header_img(THEME.get("_kw", "")), (0, 0))
    frame.paste(kb_body(t_global, total), (0, HEADER_H))

    dur = stage["dur"]
    # 챕터 배너: 왼쪽에서 슬라이드 인
    banner = stage.get("banner")
    if banner is not None and not beat.get("illust"):
        p = _ease_out(local / 0.5)
        _blit(frame, banner, (64 - int((1 - p) * 46), HEADER_H + 24), _clamp(local / 0.45))

    # 인포그래픽 카드
    g = stage.get("graphic")
    if g:
        card = g["card"]
        x0, y0 = g["pos"]
        p = _ease_out(local / 0.55)
        dy = int((1 - p) * 24)
        _blit(frame, card, (x0, y0 + dy), _clamp(local / 0.45))
        ix, iy = g["inner"]
        for ly in g["layers"]:
            _render_layer(frame, ly, local, (ix, iy + dy))

    # 삽화 카드 Ken Burns
    c = stage.get("card")
    if c:
        bw, bh, box = c["bw"], c["bh"], c["box"]
        prog = _clamp(local / max(1.0, dur))
        zoom = 1.0 + 0.09 * _ease_in_out(prog)
        cw, ch = int(bw / zoom), int(bh / zoom)
        bigw, bigh = c["big"].size
        cx = (bigw - cw) // 2 + int((prog - 0.5) * (bigw - cw) * 0.5)
        cy = (bigh - ch) // 2 - int((prog - 0.5) * (bigh - ch) * 0.5)
        cx = max(0, min(bigw - cw, cx))
        cy = max(0, min(bigh - ch, cy))
        crop = c["big"].crop((cx, cy, cx + cw, cy + ch)).resize((bw, bh), Image.BILINEAR)
        crop = crop.convert("RGBA")
        crop.putalpha(c["mask"])
        p = _ease_out(local / 0.55)
        dy = int((1 - p) * 26)
        _blit(frame, c["shadow"], (box[0] - 30, box[1] - 30 + dy), _clamp(local / 0.4))
        _blit(frame, crop, (box[0], box[1] + dy), _clamp(local / 0.4))
        _blit(frame, c["border"], (box[0] - 30, box[1] - 30 + dy), _clamp(local / 0.4))

    # 메모지
    m = stage.get("memo")
    if m:
        note, bullets = m
        p = _ease_out(local / 0.5)
        canvas = note.copy()
        for img, pos, bi in bullets:
            t0 = 0.35 + bi * 0.62
            q = _ease_out((local - t0) / 0.4)
            if q > 0:
                _blit(canvas, img, (pos[0], pos[1] + int((1 - q) * 10)), q)
        _blit(frame, canvas, (72 - int((1 - p) * 30), 276), _clamp(local / 0.45))

    # 배지
    if stage.get("badge"):
        b = stage["badge"]
        p = _ease_back(local / 0.45)
        _blit(frame, b, ((W - b.width) // 2, HEADER_H + 24 - int((1 - p) * 10)), _clamp(local / 0.3))

    # 캐릭터
    compose_cast(frame, stage, local)

    # 자막 밴드
    if stage.get("caption"):
        p = _clamp(local / 0.3)
        _blit(frame, stage["caption"], stage["caption_pos"], p)

    # 푸터
    fi = _footer_img()
    frame.alpha_composite(fi, ((W - fi.width) // 2, FOOTER_Y + 8))

    # 진행률 바
    track = _CACHE.get("track")
    if track is None:
        track = Image.new("RGBA", (W, 5), (255, 255, 255, 58))
        _CACHE["track"] = track
    frame.alpha_composite(track, (0, HEADER_H))
    bar_w = int(W * _clamp(t_global / max(1.0, total)))
    if bar_w > 0:
        d = ImageDraw.Draw(frame)
        d.rectangle([0, HEADER_H, bar_w, HEADER_H + 4], fill=ORANGE + (232,))
    return frame.convert("RGB")


def _render_layer(frame, ly: L, local: float, origin):
    p = (local - ly.t_in) / max(1e-3, ly.dur)
    if p <= 0:
        return
    p = _clamp(p)
    a = _ease_out(p) * ly.base_alpha
    if ly.t_out is not None and local > ly.t_out:
        a *= _clamp(1 - (local - ly.t_out) / 0.3)
    if a <= 0.01:
        return
    img = ly.img
    x, y = ly.pos
    if ly.anim == "up":
        y -= int((1 - p) * 24)
    elif ly.anim == "down":
        y += int((1 - p) * 24)
    elif ly.anim == "left":
        x -= int((1 - p) * 44)
    elif ly.anim == "right":
        x += int((1 - p) * 44)
    elif ly.anim == "pop":
        sc = 0.86 + 0.14 * _ease_back(p)
        step = round(sc, 2)
        if step not in ly._scaled:
            ly._scaled[step] = img.resize((max(1, int(img.width * step)), max(1, int(img.height * step))),
                                          Image.BILINEAR)
        img2 = ly._scaled[step]
        x += (img.width - img2.width) // 2
        y += (img.height - img2.height) // 2
        img = img2
    _blit(frame, img, (origin[0] + x, origin[1] + y), a)


def compose_cast(frame: Image.Image, stage: dict, local: float):
    dur = stage["dur"]
    for slot in stage.get("cast", []):
        name, height, cx = slot["name"], slot["height"], slot["cx"]
        speaking = slot["speaking"]
        phase = 0.0 if speaking else (cx % 360) / 57.3
        bob = 2.6 * math.sin(2 * math.pi * local / 3.8 + phase)
        sway = 0.8 * math.sin(2 * math.pi * local / 4.6 + phase)
        if speaking:
            # 말할 때는 살짝 끄덕이는 리듬을 더한다
            amp = 2.4 if stage.get("nod") else 1.6
            bob += amp * max(0.0, math.sin(2 * math.pi * local / 2.4))
        # 말하는 쪽은 살짝 확대(스포트라이트), 나머지는 살짝 축소
        target = 8 if speaking else -3
        e = _ease_out(local / 0.6)
        step = int(round(-3 + (target + 3) * e))
        sprite = _char_scaled(name, height, step)
        alpha = 1.0
        dx = 0
        dy = 0
        if slot.get("new"):
            p = _ease_out(local / 0.45)
            alpha = _clamp(local / 0.35)
            side = -1 if cx < W / 2 else 1
            dx = int(side * 54 * (1 - p))
            dy = int(26 * (1 - p))
        x = int(cx - sprite.width / 2 + sway + dx)
        y = int(CHAR_BASELINE - sprite.height + bob + dy)
        sh = shadow_sprite(int(sprite.width * 0.7))
        if alpha >= 0.9:
            frame.alpha_composite(sh, (int(cx - sh.width / 2), CHAR_BASELINE - 14))
        _blit(frame, sprite, (x, y), alpha)
        if speaking and local < dur and stage["env"]:
            fi = int(round(local * FPS))
            env = stage["env"]
            openness = env[fi] if 0 <= fi < len(env) else 0.0
            draw_mouth(frame, name, height * (1 + step * 0.005), x, y, openness)


def draw_mouth(frame: Image.Image, name: str, height: float, sprite_left: int, sprite_top: int,
               openness: float):
    mx, my, mw, mh = MOUTH_ANCHORS[name]
    key = ("srch", name)
    if key not in _CACHE:
        _CACHE[key] = Image.open(CHARS / f"{name}_transparent.png").height
    scale = height / _CACHE[key]
    m = mouth_sprite(name, openness)
    tw, th = max(1, int(m.width * scale)), max(1, int(m.height * scale))
    m = m.resize((tw, th), Image.LANCZOS)
    frame.alpha_composite(m, (int(sprite_left + mx * scale - tw / 2),
                              int(sprite_top + my * scale - th / 2)))


# ------------------------------------------------------------------ 렌더 루프
def render_frames(beats, timeline, out_raw, topic_keyword: str, f0: int = 0, f1: int | None = None):
    THEME["_kw"] = topic_keyword
    total = timeline[-1]["end"]
    n_frames = int(math.ceil(total * FPS)) if f1 is None else min(f1, int(math.ceil(total * FPS)))
    bounds = [tl["end"] for tl in timeline]
    idx = 0
    for f_i in range(f0, n_frames):
        t = f_i / FPS
        while idx < len(beats) - 1 and t >= bounds[idx]:
            idx += 1
        beat = beats[idx]
        local = t - timeline[idx]["start"]
        prev = beats[idx - 1] if idx > 0 else None
        frame = render_beat(idx, beat, prev, local, t, total)
        # 장면 전환: 앞 장면의 마지막 프레임으로 크로스 디졸브
        if idx > 0 and local < XFADE:
            last = _last_frame(idx - 1, beats, timeline, prev_prev=beats[idx - 2] if idx > 1 else None,
                               total=total)
            a = _ease_in_out(local / XFADE)
            frame = Image.blend(last, frame, a)
        out_raw.write(frame.tobytes())


def _last_frame(idx: int, beats, timeline, prev_prev, total) -> Image.Image:
    key = ("last", idx, id(beats[idx]))
    if key not in _CACHE:
        b = beats[idx]
        _CACHE[key] = render_beat(idx, b, prev_prev, timeline[idx]["dur"] - 1e-3,
                                  timeline[idx]["end"] - 1e-3, total)
    return _CACHE[key]


def _ffmpeg_writer(out_path: str, audio: str | None, preset="faster"):
    cmd = [FFMPEG_PATH, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    if audio:
        cmd += ["-i", str(audio)]
    cmd += ["-c:v", "libx264", "-preset", preset, "-crf", "21", "-pix_fmt", "yuv420p"]
    if audio:
        cmd += ["-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += ["-movflags", "+faststart", out_path]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def encode_segment(beats, timeline, out_path: str, topic_keyword: str, f0: int, f1: int,
                   audio: str | None = None):
    proc = _ffmpeg_writer(out_path, audio)
    render_frames(beats, timeline, proc.stdin, topic_keyword, f0, f1)
    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", "ignore")
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg 실패 rc={rc}\n{err[-1200:]}")
    return out_path


def render_video(beats: list[dict], timeline: list[dict], out_path: str, topic_keyword: str,
                 audio: str | None):
    proc = _ffmpeg_writer(out_path, audio, preset="veryfast")
    render_frames(beats, timeline, proc.stdin, topic_keyword)
    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", "ignore")
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg 실패 rc={rc}\n{err[-1500:]}")
    return {"out": out_path, "total_sec": round(timeline[-1]["end"], 2), "beats": timeline}


def render_longform(beats: list[dict], out_path: str, topic_keyword: str, temp_dir: str,
                    gap: float = 0.42):
    temp = Path(temp_dir)
    temp.mkdir(parents=True, exist_ok=True)
    voices = load_voice_config()
    beats = synthesize(beats, temp, voices, engine="typecast")
    timeline, acc = [], 0.0
    for b in beats:
        dur = max(1.8, b["dur"] + gap)
        timeline.append({"start": round(acc, 3), "end": round(acc + dur, 3), "dur": round(dur, 3)})
        acc += dur
    audio = temp / "voice_track.mp3"
    build_audio(beats, timeline, audio)
    return render_video(beats, timeline, out_path, topic_keyword, str(audio))


# ------------------------------------------------------------------ 자막
def write_srt(beats, timeline, out_path: Path):
    def ts(sec: float) -> str:
        ms = int(round(sec * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    lines = []
    for i, (b, tl) in enumerate(zip(beats, timeline), 1):
        lines.append(f"{i}\n{ts(tl['start'])} --> {ts(tl['start'] + b['dur'])}\n{b['text']}\n")
    out_path.write_text("\n".join(lines), encoding="utf-8")
