#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""올.주.선.이 13회차 (2026-12-04) 16:9 롱폼 — 시황·선물수급 통합 약 3분.

- 대본: work/stock-analysis ccd2283 · work/stock-future b1cc6d4 (12/4 원고)
- 캐스트: 보람(adult_man·도윤) ↔ 가온(adult_woman·다은), Typecast ssfm-v31
- 배경: stock_bg_4x3.png (주식시장 차트 칠판)
- 출력: 1920x1080 렌더 → 1280x720 다운스케일 (24fps, 20MB 이하)

사용:
    python3 build_olju_long_1204.py prepare
    python3 build_olju_long_1204.py part 0 3
    python3 build_olju_long_1204.py finish 3
    python3 build_olju_long_1204.py frames 12.5 60 120
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image, ImageDraw  # noqa: E402

import engine.paperdoll_long_16x9 as eng  # noqa: E402
from engine.paperdoll_long_16x9 import (  # noqa: E402
    L, INK, GREY, ORANGE, _card, bold_text, font, rounded_panel, render_video,
    set_theme, STOCK_BG_4X3, FFMPEG_PATH,
)
from engine.paperdoll_video_engine import (  # noqa: E402
    audio_envelope, load_voice_config, probe_duration, typecast_tts,
)

DAY = Path(__file__).resolve().parent
VID = DAY / "video"
SHOTS = DAY / "shots"
WS = ROOT.parents[1]
CAPS = WS / "downloads"

# ------------------------------------------------------------------ 그래픽 (엔진에 추가 등록)
GREEN = (32, 138, 74)
RED = (196, 62, 50)
NAVY = (26, 30, 38)


def _text_img(text, size, color, bold=False, pad=2):
    f = font(size)
    bb = f.getbbox(text)
    img = Image.new("RGBA", (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    if bold:
        bold_text(ImageDraw.Draw(img), (pad - bb[0], pad - bb[1]), text, f, color, weight=1)
    else:
        ImageDraw.Draw(img).text((pad - bb[0], pad - bb[1]), text, font=f, fill=color)
    return img


def _bar(w, h, color, radius=None):
    radius = radius if radius is not None else h // 2
    img = Image.new("RGBA", (max(2, w), h), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle([0, 0, max(2, w) - 1, h - 1], radius=radius, fill=color + (255,))
    return img


def graphic_flowbars(data, focus=None):
    """주체별 순매수/순매도 가로 막대 (외국인·기관·기타법인 vs 개인)."""
    bw, bh = 1000, 640
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (46, 18), data["title"], font(40), INK, weight=1)
    d.text((48, 80), data["sub"], font=font(22), fill=GREY)
    layers: list[L] = []
    axis, y0, row_h, bar_h = 612, 156, 92, 48
    scale = 190.0 / float(data.get("max", 24043))
    ax = Image.new("RGBA", (3, row_h * 4 + 24), (0, 0, 0, 0))
    ImageDraw.Draw(ax).line([(1, 0), (1, ax.height)], fill=(198, 198, 198, 255), width=3)
    layers.append(L(ax, (axis, y0 - 14), 0.2, 0.3, "fade"))
    for i, row in enumerate(data["rows"]):
        y = y0 + i * row_h
        t0 = 0.45 + i * 0.28
        lab = _text_img(row["label"], 27, (58, 58, 58), bold=True)
        layers.append(L(lab, (182 - lab.width, y + 12), t0, 0.35, "left"))
        amount = row["amount"]
        wpx = max(6, int(abs(amount) * scale))
        buy = amount > 0
        color = GREEN if buy else RED
        x0 = axis if buy else axis - wpx
        for s in range(1, 9):
            w = max(4, int(wpx * s / 8))
            xx = axis if buy else axis - w
            layers.append(L(_bar(w, bar_h, color), (xx, y + 6), t0 + 0.04 + s * 0.035, 0.02, "fade"))
        val = _text_img(row["value"], 28, color, bold=True)
        layers.append(L(val, (980 - val.width, y + 11), t0 + 0.55, 0.32, "up"))
    pill_f = font(23)
    note = data["foot"]
    bb = pill_f.getbbox(note)
    pw, ph = bb[2] - bb[0] + 46, bb[3] - bb[1] + 26
    pill = rounded_panel((pw, ph), ph // 2, (34, 34, 34, 240))
    ImageDraw.Draw(pill).text((pw // 2, ph // 2), note, font=pill_f, fill=(255, 255, 255), anchor="mm")
    layers.append(L(pill, ((bw - pw) // 2, bh - ph - 16), 2.0, 0.45, "pop"))
    return card, layers, (bw, bh)


def graphic_ladder(data, focus=None):
    """선물 지지·저항 사다리 (현재가 위치 강조)."""
    bw, bh = 900, 640
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (40, 16), data["title"], font(38), INK, weight=1)
    d.text((42, 74), data["sub"], font=font(21), fill=GREY)
    layers: list[L] = []
    y = 116
    for i, row in enumerate(data["rows"]):
        kind = row["kind"]
        h = 50
        t0 = 0.35 + i * 0.2
        if kind == "current":
            panel = _card(bw - 70, h, radius=12, fill=NAVY + (250,), border=(70, 76, 90, 255))
            txt_fill = (255, 255, 255)
            price_fill = (255, 214, 92)
        elif kind == "break":
            panel = _card(bw - 70, h, radius=12, fill=(255, 240, 232, 255), border=(232, 138, 62, 255))
            txt_fill = (150, 62, 18)
            price_fill = (176, 62, 14)
        elif kind == "r":
            panel = _card(bw - 70, h, radius=12, fill=(253, 238, 235, 255), border=(226, 168, 158, 255))
            txt_fill = (128, 48, 38)
            price_fill = (170, 44, 32)
        else:
            panel = _card(bw - 70, h, radius=12, fill=(234, 246, 238, 255), border=(158, 202, 172, 255))
            txt_fill = (30, 92, 56)
            price_fill = (22, 112, 62)
        pd = ImageDraw.Draw(panel)
        pd.text((20, h // 2), row["label"], font=font(24), fill=txt_fill, anchor="lm")
        bold_text(pd, (panel.width - 22, h // 2), row["price"], font(28), price_fill, anchor="rm", weight=1)
        layers.append(L(panel, (34, y), t0, 0.32, "up"))
        y += h + 4
    return card, layers, (bw, bh)


def graphic_direction(data, focus=None):
    """오늘/내일 × 주식/선물 방향 요약."""
    bw, bh = 1000, 520
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (46, 12), data["title"], font(40), INK, weight=1)
    d.text((48, 72), data["sub"], font=font(22), fill=GREY)
    layers: list[L] = []
    for pi, pdata in enumerate((data["today"], data["tomorrow"])):
        px = 40 + pi * 476
        pw, ph = 444, 300
        panel = _card(pw, ph, radius=18, fill=(250, 250, 250, 252), border=(224, 224, 224, 255))
        head = rounded_panel((pw - 28, 50), 12, (34, 34, 34, 255) if pi == 0 else ORANGE + (255,))
        ImageDraw.Draw(head).text(((pw - 28) // 2, 25), pdata["head"], font=font(24),
                                  fill=(255, 255, 255), anchor="mm")
        panel.alpha_composite(head, (14, 14))
        layers.append(L(panel, (px, 112), 0.2 + pi * 0.3, 0.4, "up"))
        for ri, row in enumerate(pdata["rows"]):
            up = row["dir"] == "up"
            color = (200, 46, 34) if up else (44, 82, 176)
            ry = 84 + ri * 88
            lab = _text_img(row["label"], 22, (96, 96, 96))
            layers.append(L(lab, (px + 30, 112 + ry), 0.7 + pi * 0.3 + ri * 0.28, 0.3, "fade"))
            val = _text_img(("▲ " if up else "▼ ") + row["value"], 30, color, bold=True)
            layers.append(L(val, (px + 30, 112 + ry + 30), 0.82 + pi * 0.3 + ri * 0.28, 0.32, "up"))
        note = _text_img(pdata["note"], 19, (132, 132, 132))
        layers.append(L(note, (px + 32, 112 + 254), 1.5 + pi * 0.3, 0.35, "fade"))
    pf = font(23)
    txt = data["foot"]
    bb = pf.getbbox(txt)
    pw2, ph2 = bb[2] - bb[0] + 52, bb[3] - bb[1] + 26
    pill = rounded_panel((pw2, ph2), ph2 // 2, ORANGE + (245,))
    ImageDraw.Draw(pill).text((pw2 // 2, ph2 // 2), txt, font=pf, fill=(255, 255, 255), anchor="mm")
    layers.append(L(pill, ((bw - pw2) // 2, bh - ph2 - 10), 2.0, 0.45, "pop"))
    return card, layers, (bw, bh)


def graphic_chips(data, focus=None):
    """주도주 일곱 갈래 칩 그리드."""
    bw, bh = 900, 640
    card = _card(bw, bh)
    d = ImageDraw.Draw(card)
    bold_text(d, (40, 16), data["title"], font(38), INK, weight=1)
    d.text((42, 74), data["sub"], font=font(21), fill=GREY)
    layers: list[L] = []
    cols, chip_w, chip_h, gap = 2, 396, 78, 16
    x0, y0 = 36, 118
    for i, item in enumerate(data["items"]):
        r, c = divmod(i, cols)
        x = x0 + c * (chip_w + gap)
        y = y0 + r * (chip_h + gap)
        chip = _card(chip_w, chip_h, radius=16,
                     fill=(255, 252, 244, 252) if i % 2 == 0 else (244, 248, 255, 252),
                     border=(232, 220, 196, 255) if i % 2 == 0 else (198, 214, 238, 255))
        cd = ImageDraw.Draw(chip)
        cd.rounded_rectangle([0, 0, 8, chip_h - 1], radius=4,
                            fill=(ORANGE if i % 2 == 0 else (58, 104, 186)) + (255,))
        f, bb = eng.fit_font(item, chip_w - 60, 28, 18)
        cd.text((30, chip_h // 2), item, font=f, fill=(38, 38, 38, 255), anchor="lm")
        layers.append(L(chip, (x, y), 0.3 + i * 0.17, 0.33, "pop"))
    pf = font(22)
    note = data["foot"]
    bb = pf.getbbox(note)
    pw, ph = bb[2] - bb[0] + 46, bb[3] - bb[1] + 26
    pill = rounded_panel((pw, ph), ph // 2, (196, 52, 40, 242))
    ImageDraw.Draw(pill).text((pw // 2, ph // 2), note, font=pf, fill=(255, 255, 255), anchor="mm")
    layers.append(L(pill, ((bw - pw) // 2, bh - ph - 16), 2.0, 0.45, "pop"))
    return card, layers, (bw, bh)


eng.GRAPHICS.update({"flowbars": graphic_flowbars, "ladder": graphic_ladder,
                     "direction": graphic_direction, "chips": graphic_chips})

# ------------------------------------------------------------------ 무대 좌표
TWO_SHOT = [{"name": "adult_man", "height": 620, "cx": 560},
            {"name": "adult_woman", "height": 600, "cx": 1320}]
SOLO_R = [{"name": "adult_man", "height": 615, "cx": 1375}]
SOLO_L = [{"name": "adult_woman", "height": 600, "cx": 1375}]
FULL_BOX = (330, 236, 1590, 880)
LEFT_BOX = (110, 236, 1010, 880)
ILLUST_CARD = (410, 186, 1510, 890)


def beat(speaker, chapter, caption, text, cast=None, srt=None, **kw):
    d = {"speaker": speaker, "chapter": chapter, "caption": caption, "text": text,
         "cast": cast if cast is not None else TWO_SHOT}
    if srt:
        d["srt"] = srt
    d.update(kw)
    return d


# ------------------------------------------------------------------ 대본 (보람 = adult_man, 가온 = adult_woman)
BEATS = [
    beat("adult_woman", "오늘의 질문", "하루에 3% 상승과 5% 하락, 무슨 일이었나",
         "오늘 코스피가 오 퍼센트 넘게 빠졌다면서요? 아침에는 삼 퍼센트 가까이 올랐다고 "
         "들었는데, 하루에 무슨 일이 있었어요?",
         srt="오늘 코스피가 5% 넘게 빠졌다면서요? 아침에는 3% 가까이 올랐다고 들었는데, 하루에 무슨 일이 있었어요?"),
    beat("adult_man", "1. 하루 만에 반전", "코스피 5,241.55 ▼5.01% · 6거래일 상승 마감",
         "코스피는 이백칠십육 점 칠이 포인트, 오 점 영일 퍼센트 내린 오천이백사십일 점 "
         "오오로 마감했습니다. 육 거래일 상승이 멈췄습니다.",
         badge="코스피 5,241.55 · ▼5.01%",
         srt="코스피는 276.72포인트, 5.01% 내린 5,241.55로 마감했습니다. 6거래일 상승이 멈췄습니다."),
    beat("adult_woman", "1. 하루 만에 반전", "아침에는 얼마나 올랐나",
         "아침에는 얼마나 올랐어요?"),
    beat("adult_man", "1. 하루 만에 반전", "고점 5,682.55 → 저점 5,226.87, 진폭 455.68pt",
         "장중 고점이 오천육백팔십이 점 오오, 저점이 오천이백이십육 점 팔칠이었습니다. "
         "하루에 사백오십오 포인트를 오간 겁니다.",
         cast=SOLO_R,
         memo=["하루에 다 겪은 하루", "시가 5,619.51 (+1.83%)", "고점 5,682.55 (+2.98%)",
               "저점 5,226.87 (-5.38%)", "진폭 455.68 포인트"],
         memo_width=560,
         srt="장중 고점 5,682.55, 저점 5,226.87. 하루에 455.68포인트를 오갔습니다."),
    beat("adult_woman", "2. 원인", "왜 갑자기 빠졌나",
         "원인이 뭐였어요?"),
    beat("adult_man", "2. 원인", "오픈AI 매출 목표 미달 보도 → AI 수익성 우려",
         "월스트리트저널이 오픈AI의 사분기 매출이 내부 목표에 못 미친다고 보도했습니다. "
         "오전 열한 시 사십삼 분에 지수가 하락으로 돌아섰습니다.",
         cast=SOLO_R,
         srt="월스트리트저널이 오픈AI의 4분기 매출이 목표에 못 미친다고 보도했습니다. 11시 43분 지수가 하락으로 돌아섰습니다.",
         memo=["원인은 미국발 뉴스 하나", "오픈AI 4분기 매출 목표 미달 보도",
               "AI 투자 수익성 우려 재점화", "11시 43분 하락 전환"],
         memo_width=560),
    beat("adult_man", "2. 원인", "6거래일 상승의 중심이 AI 인프라였다",
         "지난 육 거래일 상승의 중심이 에이아이 인프라였습니다. 전력, 전선, 데이터센터, "
         "반도체 한 줄기의 맨 앞에 오픈AI가 있었습니다.",
         cast=SOLO_R,
         srt="6거래일 상승의 중심이 AI 인프라였습니다. 전력, 전선, 데이터센터, 반도체 한 줄기의 맨 앞에 오픈AI가 있었습니다.",
         graphic={"type": "chips", "box": LEFT_BOX, "data": {
             "title": "AI 인프라 한 줄기", "sub": "오늘 하락이 집중된 자리",
             "items": ["반도체 (삼전·하닉·삼전기)", "전선·전력", "데이터센터",
                       "보안·AX", "2차전지", "로봇"],
             "foot": "사슬 밖 종목은 오늘도 버텼습니다"}}),
    beat("adult_woman", "3. 반도체", "반도체는 얼마나 빠졌나",
         "그럼 반도체는 얼마나 빠졌어요?"),
    beat("adult_man", "3. 반도체", "삼전 188,800(-6.07%) · 하닉 1,253,000(-6.28%)",
         "삼성전자가 육 점 영칠 퍼센트 내린 십팔만 팔천팔백 원, 에스케이하이닉스가 육 점 "
         "이팔 퍼센트 내린 백이십오만 삼천 원입니다. 삼성전기는 팔 점 구육 퍼센트 "
         "빠졌습니다.",
         cast=SOLO_R,
         srt="삼성전자 188,800원(-6.07%), SK하이닉스 1,253,000원(-6.28%), 삼성전기 965,000원(-8.96%).",
         badge="삼전 -6.07% · 하닉 -6.28% · 삼전기 -8.96%"),
    beat("adult_woman", "4. 수급", "외국인이 판 건가",
         "수급은 어땠어요? 외국인이 다 판 건가요?"),
    beat("adult_man", "4. 현물 수급", "외인 -9,264억 · 개인 -4,442억 vs 기관 +4,633억",
         "유가증권시장에서 외국인이 구천이백육십사억, 개인이 사천사백사십이억을 "
         "순매도했습니다. 기관이 사천육백삼십삼억, 기타법인이 구천삼백팔십칠억을 샀습니다.",
         cast=SOLO_R,
         srt="유가증권시장에서 외국인 -9,264억, 개인 -4,442억. 기관 +4,633억, 기타법인 +9,387억 순매수.",
         graphic={"type": "flowbars", "box": LEFT_BOX, "data": {
             "title": "현물 수급", "sub": "유가증권시장, 12/4 정규장 (한국거래소)",
             "max": 10000,
             "rows": [{"label": "외국인", "amount": -9264, "value": "-9,264억"},
                      {"label": "기관", "amount": 4633, "value": "+4,633억"},
                      {"label": "기타법인", "amount": 9387, "value": "+9,387억"},
                      {"label": "개인", "amount": -4442, "value": "-4,442억"}],
             "foot": "외국인·개인 매도  ↔  기관·기타법인 매수"}}),
    beat("adult_woman", "5. 선물 수급", "선물은 외국인이 샀다면서요",
         "그런데 선물은 외국인이 샀다면서요? 어떻게 그럴 수가 있죠?"),
    beat("adult_man", "5. 선물 수급", "외국인 선물 +1조5,640억, 기관 -1조7,470억",
         "외국인은 코스피200 선물을 일조 오천육백사십억 순매수했습니다. 현물에서 판 것보다 "
         "큽니다. 기관은 일조 칠천사백칠십억 팔았고, 개인은 천팔백십억을 샀습니다.",
         cast=SOLO_R,
         srt="외국인은 코스피200 선물을 1조 5,640억 순매수했습니다. 현물에서 판 9,264억보다 큽니다. 기관 -1조 7,470억, 개인 +1,810억.",
         graphic={"type": "flowbars", "box": LEFT_BOX, "data": {
             "title": "선물 수급", "sub": "코스피200 선물, 12/4 장 마감 후 집계",
             "max": 17470,
             "rows": [{"label": "외국인", "amount": 15640, "value": "+1조5,640억"},
                      {"label": "기관", "amount": -17470, "value": "-1조7,470억"},
                      {"label": "개인", "amount": 1810, "value": "+1,810억"}],
             "foot": "현물 매도와 선물 매수가 짝을 이뤘습니다"}}),
    beat("adult_woman", "5. 선물 수급", "현물 팔고 선물 산 것, 어떻게 봐야 하나",
         "현물을 팔고 선물을 샀다, 이건 어떻게 봐야 하나요?"),
    beat("adult_man", "5. 선물 수급", "이탈이 아니라 자리 옮기기, 베이시스 +0.65",
         "이탈이 아니라 자리 옮기기로 봅니다. 베이시스가 영 점 육오로 콘탱고를 "
         "유지했습니다. 선물이 비싸면 현물을 팔고 선물을 사는 쪽이 유리합니다.",
         badge="베이시스 +0.65 · 콘탱고 유지",
         srt="이탈이 아니라 자리 옮기기입니다. 베이시스 +0.65 콘탱고가 유지됐고, 선물이 비싸면 현물을 팔고 선물을 사는 쪽이 유리합니다."),
    beat("adult_woman", "6. 5,250", "5,250 지지는 괜찮은가",
         "그럼 조정은 어디까지 봐요? 오천이백오십 지지는 괜찮은가요?"),
    beat("adult_man", "6. 5,250", "저점 5,226.87 → 종가 5,241.55, 지지 확인",
         "장중에 오천이백이십육 점 팔칠까지 밀렸다가 오천이백사십일 점 오오로 "
         "마감했습니다. 오천이백오십 지지 판단은 유지합니다.",
         cast=SOLO_R,
         memo=["5,250 지지 구간", "장중 저점 5,226.87", "종가 5,241.55", "5,200 아래로는 내려가지 않음",
               "이 구간에서 매수 유입"],
         memo_width=560,
         srt="장중 5,226.87까지 밀렸다가 5,241.55로 마감했습니다. 5,250 지지 판단은 유지합니다."),
    beat("adult_woman", "7. 조정은 끝났나", "예상은 약하락이었다면서요",
         "예상은 약하락에서 보합이었다면서요?"),
    beat("adult_man", "7. 조정은 끝났나", "예상보다 깊었지만, 조정은 하루에 소화",
         "예상보다 훨씬 깊었습니다. 그런데 그 조정을 하루 만에 다 소화했습니다. 뉴스와 "
         "차익 물량을 함께 털어낸 겁니다.",
         cast=SOLO_R,
         srt="예상보다 훨씬 깊었습니다. 그런데 그 조정을 하루 만에 다 소화했습니다.",
         memo=["조정은 하루에 소화", "6거래일 상승 17.47%", "그중 3분의 1을 하루에 반납",
               "뉴스와 차익 물량을 함께 털어냄", "5,200선 사수"],
         memo_width=560),
    beat("adult_woman", "8. 월요일", "다음 주 월요일은 어떻게 보나",
         "그럼 다음 주 월요일은 어떻게 보세요?"),
    beat("adult_man", "8. 월요일", "미결제 -1,956계약, 새 숏이 아닌 롱 청산",
         "오늘 하락은 새 숏이 만든 것이 아니라 기존 롱이 털린 하락입니다. 미결제가 "
         "천구백오십육 계약 줄었고, 외국인은 선물을 크게 샀습니다.",
         cast=SOLO_R,
         badge="미결제 159,723계약 · -1,956",
         srt="새 숏이 아니라 기존 롱이 털린 하락입니다. 미결제가 1,956계약 줄었고, 외국인은 선물을 크게 샀습니다.",
         memo=["선물 813.30 (-5.32%)", "미결제 159,723계약 (-1,956)", "외국인 풋옵션 +9,431계약",
               "새 숏이 아닌 롱 청산", "남은 포지션은 가볍다"],
         memo_width=560),
    beat("adult_man", "8. 월요일", "6,200 다이렉트, 18.3% 남았다",
         "육천이백 다이렉트는 그대로입니다. 오늘 오천이백사십일이니 십팔 점 삼 퍼센트 "
         "남았습니다. 즐거운 마음으로 월요일 장을 맞이하시면 됩니다.",
         badge="6,200 다이렉트 · 18.3% 남음",
         srt="6,200 다이렉트는 그대로입니다. 오늘 5,241이니 18.3% 남았습니다. 즐거운 마음으로 월요일 장을 맞이하시면 됩니다."),
    beat("adult_woman", "정리", "오늘 정리해 주세요",
         "오늘 정리해 주세요."),
    beat("adult_man", "정리", "오늘 하락 · 월요일 상승·반등 기대",
         "오늘은 깊은 조정이었지만, 오천이백오십이 지지되고 외국인은 현물을 판 만큼 선물을 "
         "샀습니다. 월요일은 반등을 봅니다. 성공투자하세요.",
         cast=[],
         srt="오늘은 깊은 조정, 5,250 지지. 외국인은 현물을 판 만큼 선물을 샀습니다. 월요일은 반등을 봅니다. 성공투자하세요.",
         graphic={"type": "direction", "box": FULL_BOX, "data": {
             "title": "오늘과 다음 거래일의 방향", "sub": "주식과 선물을 나눠서 봅니다",
             "today": {"head": "오늘 12/4 (금)", "note": "코스피 5,241.55 (-5.01%)",
                      "rows": [
                 {"label": "주식", "value": "하락(깊은 조정)", "dir": "down"},
                 {"label": "선물", "value": "하락 (-5.32%)", "dir": "down"}]},
             "tomorrow": {"head": "월요일 12/7 (월)", "note": "5,250 지지 · 6,200 다이렉트 유지",
                         "rows": [
                 {"label": "주식", "value": "상승·반등 기대", "dir": "up"},
                 {"label": "선물", "value": "반등 기대", "dir": "up"}]},
             "foot": "현물을 판 만큼 선물을 샀다 · 이탈이 아닌 이동"}}),
    beat("adult_man", "정리", "이 글은 오후 4시까지의 수급으로 분석했습니다",
         "이 글은 오후 네 시까지의 수급으로 분석했습니다.",
         cast=TWO_SHOT, badge=None,
         srt="이 글은 오후 4시까지의 수급으로 분석했습니다."),
]

THEME = {"brand": "올.주.선.이", "title": "오늘의 시황과 선물 수급",
         "footer": "올.주.선.이 · 자세한 칼럼은 댓글 참조",
         "subscribe": "구독·알림·좋아요는 힘이 됩니다"}
KEYWORD = "코스피 5,241 · 오픈AI 쇼크"


# ------------------------------------------------------------------ 준비
def make_shots():
    SHOTS.mkdir(parents=True, exist_ok=True)
    from PIL import ImageEnhance
    bg = Image.open(ROOT / "assets/backgrounds/stock_bg_4x3.png").convert("RGB")
    bg = bg.resize((1340, 1005), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(1.55)
    bg = ImageEnhance.Contrast(bg).enhance(1.10)
    bg.save(SHOTS / "bg_stock_bright.png")
    print("  bg bg_stock_bright.png brightened")


def prepare():
    VID.mkdir(parents=True, exist_ok=True)
    voices = load_voice_config()
    tts_dir = VID / "tts"
    tts_dir.mkdir(parents=True, exist_ok=True)
    import hashlib
    man_path = tts_dir / "manifest.json"
    manifest = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    for i, b in enumerate(BEATS, 1):
        wav = tts_dir / f"beat_{i:02d}.wav"
        key = hashlib.sha1((b["speaker"] + "\n" + b["text"]).encode("utf-8")).hexdigest()[:12]
        if wav.exists() and wav.stat().st_size > 2000 and manifest.get(f"{i:02d}") == key:
            continue
        cfg = voices[b["speaker"]]["typecast"]
        typecast_tts(b["text"], wav, cfg)
        manifest[f"{i:02d}"] = key
        man_path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        print(f"  tts {i:02d} {b['speaker']} ok", flush=True)
    timeline, acc = [], 0.0
    for i, b in enumerate(BEATS, 1):
        wav = tts_dir / f"beat_{i:02d}.wav"
        b["audio"] = str(wav)
        b["dur"] = probe_duration(wav)
        dur = max(1.8, b["dur"] + 0.42)
        timeline.append({"start": round(acc, 3), "end": round(acc + dur, 3), "dur": round(dur, 3)})
        acc += dur
    from engine.paperdoll_video_engine import build_audio
    build_audio(BEATS, timeline, tts_dir / "voice_track.mp3")
    plan = {"total": round(acc, 3), "beats": [
        {k: v for k, v in b.items() if k != "env"} | {"start": tl["start"], "end": tl["end"], "dur": tl["dur"]}
        for b, tl in zip(BEATS, timeline)]}
    (VID / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"prepare total {acc:.1f}s ({int(acc // 60)}:{acc % 60:04.1f}), {len(BEATS)} beats", flush=True)
    for i, b in enumerate(BEATS, 1):
        print(f"  {i:02d} {b['dur']:5.1f}s {b['speaker']:<11} {b['caption'][:34]}")


def load_beats():
    plan = json.loads((VID / "plan.json").read_text(encoding="utf-8"))
    beats = [{k: v for k, v in b.items() if k not in ("env", "start", "end")} for b in plan["beats"]]
    timeline = [{"start": b["start"], "end": b["end"], "dur": b["dur"]} for b in plan["beats"]]
    for b in beats:
        b["env"] = audio_envelope(b["audio"])
    return beats, timeline


def render_parts(n: int, only: int | None = None):
    beats, timeline = load_beats()
    set_theme(**THEME, bg=SHOTS / "bg_stock_bright.png")
    total_frames = int(math.ceil(timeline[-1]["end"] * eng.FPS))
    step = int(math.ceil(total_frames / n))
    parts = VID / "parts"
    parts.mkdir(parents=True, exist_ok=True)
    for idx in range(n):
        if only is not None and idx != only:
            continue
        f0, f1 = idx * step, min(total_frames, (idx + 1) * step)
        if f0 >= f1:
            continue
        out = parts / f"part_{idx:02d}.mp4"
        eng.encode_segment(beats, timeline, str(out), KEYWORD, f0, f1, audio=None)
        print(f"part {idx} frames {f0}-{f1} done", flush=True)


def finish(n: int):
    beats, timeline = load_beats()
    parts = VID / "parts"
    lst = parts / "list.txt"
    lst.write_text("".join("file '%s'\n" % (parts / f"part_{i:02d}.mp4")
                           for i in range(n) if (parts / f"part_{i:02d}.mp4").exists()),
                   encoding="utf-8")
    silent = parts / "joined.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(silent)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    hd = VID / "olju_1204_1080.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-i", str(silent), "-i", str(VID / "tts" / "voice_track.mp3"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest",
                    "-movflags", "+faststart", str(hd)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = VID / "2026-12-04_올주선이_13회차_시황수급_720p.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-i", str(hd),
                    "-vf", "scale=1280:720:flags=lanczos",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "25",
                    "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", str(out)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    write_srt(beats, timeline, VID / "olju_1204_ko.srt")
    print(f"finish -> {out} ({out.stat().st_size / 1048576:.1f} MB), total {timeline[-1]['end']:.1f}s", flush=True)


def _ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _split_text(text: str, limit: int = 34) -> list[str]:
    """문장 단위 → 너무 길면 어절 기준으로 limit자 이하로 나눈다. 소수점(5,518.27)은 보호."""
    import re
    text = re.sub(r"(\d)\.(\d)", r"\1@\2", text)          # 5,518.27 → 5,518@27
    parts = [x.strip() for x in re.split(r"(?<=[.?!])\s+", text) if x.strip()]
    out = []
    for seg in parts:
        seg = seg.replace("@", ".")
        if len(seg) <= limit:
            out.append(seg)
            continue
        buf = ""
        for word in seg.split(" "):
            if len(buf) + len(word) + 1 > limit and buf:
                out.append(buf.strip())
                buf = word
            else:
                buf = (buf + " " + word).strip()
        if buf:
            out.append(buf.strip())
    return [x for x in out if x]


def write_srt(beats, timeline, path: Path):
    cues = []
    for b, tl in zip(beats, timeline):
        segs = _split_text(b.get("srt") or b["text"])
        total_chars = sum(len(s) for s in segs) or 1
        t = tl["start"]
        span = tl["dur"] - 0.12
        for s in segs:
            d = max(1.0, span * len(s) / total_chars)
            cues.append((t, min(tl["end"], t + d), s))
            t += d
    lines = []
    for i, (a, b_, txt) in enumerate(cues, 1):
        lines.append(f"{i}\n{_ts(a)} --> {_ts(b_)}\n{txt}\n")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"  srt {path.name}: {len(cues)} cues")


def frames(times: list[float]):
    beats, timeline = load_beats()
    set_theme(**THEME, bg=SHOTS / "bg_stock_bright.png")
    eng.THEME["_kw"] = KEYWORD
    outdir = VID / "preview"
    outdir.mkdir(exist_ok=True)
    bounds = [tl["end"] for tl in timeline]
    for t in times:
        idx = 0
        while idx < len(beats) - 1 and t >= bounds[idx]:
            idx += 1
        local = t - timeline[idx]["start"]
        prev = beats[idx - 1] if idx else None
        img = eng.render_beat(idx, beats[idx], prev, local, t, timeline[-1]["end"])
        p = outdir / f"f_{t:06.1f}s_b{idx + 1:02d}.png"
        img.save(p)
        print(p, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prepare":
        make_shots()
        prepare()
    elif cmd == "part":
        render_parts(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif cmd == "finish":
        finish(int(sys.argv[2]))
    elif cmd == "frames":
        frames([float(x) for x in sys.argv[2:]])
    else:
        raise SystemExit(__doc__)
