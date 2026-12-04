#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정거장 표지 판(placard) 생성기 — 언어별 ko·en·ja.

2026-12-04 승태 님 확정 표준: 화면 **우상단** 종이 팻말 `정거장 N · 원인`,
도착 0.10초 전에 오렌지 테두리 + `도착` 꼬리표로 강조. 이 모듈은 표지 PNG만
만들고, 브리지에 얹는 일은 `signs_v2.py`가 한다(Day 24 표준과 같은 판).

    python3 signs.py ko            # 표지 PNG 8장 -> signs/  (approach/arrived 각 4개)
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
FONT = os.environ.get("PAPERCRAFT_FONT") or next(
    (p for p in ("/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
                 "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
                 "/System/Library/Fonts/AppleSDGothicNeo.ttc") if Path(p).exists()),
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
)

W, H = 1920, 1080
INK = (42, 33, 24)
ORANGE = (214, 96, 40)
PAPER = (250, 245, 233)
BORDER = (126, 108, 84)


# ---------------------------------------------------------------- 언어 표기
WORDS = {
    "ko": ["원인", "진단", "치료", "예방 · 주의"],
    "en": ["Cause", "Diagnosis", "Treatment", "Prevention"],
    "ja": ["原因", "診断", "治療", "予防・注意"],
}
FMT = {
    "ko": ("정거장 {n} · {w}", "도착"),
    "en": ("Stop {n} · {w}", "ARRIVED"),
    "ja": ("停留所{n} · {w}", "到着"),
}

# 브리지 이름 → 도착 정거장 번호 (정거장 5 = 병원 도착 엔딩이라 표지 없음)
STOP_OF = {"op": 1, "b12": 2, "b23": 3, "b34": 4}
SIGNED = ("op", "b12", "b23", "b34")


def timeline() -> dict:
    src = (HERE / "timeline.js").read_text(encoding="utf-8")
    return json.loads(src[src.index("{"):src.rindex("}") + 1])


def station_starts() -> dict[int, float]:
    tl = timeline()
    return {s["n"]: float(s["start"]) for s in tl["stations"]}


# ---------------------------------------------------------------- 표지 판
def _fit(d: ImageDraw.ImageDraw, text: str, max_w: int, hi: int, lo: int):
    """패널 폭 안에 들어오는 가장 큰 글자 크기."""
    for size in range(hi, lo - 1, -2):
        f = ImageFont.truetype(FONT, size)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=2)
        if bb[2] - bb[0] <= max_w:
            return f, bb
    f = ImageFont.truetype(FONT, lo)
    return f, d.textbbox((0, 0), text, font=f, stroke_width=2)


def placard(lang: str, stop_no: int, arrived: bool = False) -> Image.Image:
    """전체 프레임(1920×1080) 크기의 투명 PNG. 우상단에 정거장 표지 판."""
    words = WORDS[lang]
    text = FMT[lang][0].format(n=stop_no, w=words[stop_no - 1])
    tag = FMT[lang][1]

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    probe = ImageDraw.Draw(img)

    pad_x, pad_y = 42, 26
    max_text = 1100
    f, bb = _fit(probe, text, max_text, 76, 42)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]

    bar = 14
    panel_w = bar + pad_x + tw + pad_x
    panel_h = th + pad_y * 2
    margin_r, margin_t = 84, 46
    x0 = W - margin_r - panel_w
    y0 = margin_t
    x1, y1 = x0 + panel_w, y0 + panel_h

    # 그림자
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 6, y0 + 14, x1 + 6, y1 + 14],
                                         radius=18, fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(sh)
    img.alpha_composite(shadow)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=PAPER + (250,),
                        outline=ORANGE + (255,) if arrived else BORDER + (235,),
                        width=5 if arrived else 3)
    # 종이 결
    for y in range(int(y0) + 8, int(y1) - 6, 7):
        d.line([(x0 + bar + 6, y), (x1 - 12, y)], fill=(226, 214, 194, 70))
    # 왼쪽 오렌지 바(브랜드 표식)
    d.rounded_rectangle([x0 + 9, y0 + 9, x0 + 9 + bar, y1 - 9], radius=6,
                        fill=ORANGE + (255,))
    # 글자
    d.text((x0 + bar + pad_x, y0 + pad_y - bb[1]), text, font=f,
           fill=INK + (255,), stroke_width=2, stroke_fill=INK + (255,))
    # 도착 강조: 아래 오렌지 밑줄
    if arrived:
        d.rounded_rectangle([x0 + bar + pad_x + 2, y1 - 12,
                             x0 + bar + pad_x + 2 + tw, y1 - 6],
                            radius=3, fill=ORANGE + (255,))
        # '도착' 꼬리표
        tf = ImageFont.truetype(FONT, 32)
        tbb = d.textbbox((0, 0), tag, font=tf, stroke_width=1)
        tagw = (tbb[2] - tbb[0]) + 34
        tagh = (tbb[3] - tbb[1]) + 22
        tx1, ty0 = x1 - 10, y1 + 12
        d.rounded_rectangle([tx1 - tagw, ty0, tx1, ty0 + tagh], radius=10,
                            fill=ORANGE + (250,))
        d.text((tx1 - tagw + 17, ty0 + 11 - tbb[1]), tag, font=tf,
               fill=(255, 255, 255, 255))
    return img


def write_placards(lang: str, out_dir: Path) -> dict[str, tuple[Path, Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    made = {}
    for name, n in STOP_OF.items():
        a = out_dir / f"sign_{lang}_{name}_approach.png"
        b = out_dir / f"sign_{lang}_{name}_arrived.png"
        placard(lang, n, False).save(a)
        placard(lang, n, True).save(b)
        made[name] = (a, b)
    return made


if __name__ == "__main__":
    import sys
    lang = sys.argv[1] if len(sys.argv) > 1 else "ko"
    made = write_placards(lang, HERE / "signs")
    for k, v in made.items():
        print(f"  {k}: {v[0].name} / {v[1].name}")
