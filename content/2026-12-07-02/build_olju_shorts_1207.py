#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""올.주.선.이 2026-12-07 14회차 63초 9:16 쇼츠 — 「장 마감 1분 + 오늘의 관심주 2」

- 배경: stock_bg_9x16.png (주식시장 차트 칠판, 1080x1920)
- 캐스트: 보람(adult_man·도윤) ↔ 가온(adult_woman·다은), Typecast ssfm-v31
- 승태 님 캡처(12/7 슬랙 #올주선이-캡처)를 컷으로 활용
- 방향: 오늘 보합~약하락 / 내일 약상승~중상승 (누적 적률 표기 없음)
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

from engine.paperdoll_video_engine import (  # noqa: E402
    render_paperdoll_shorts, probe_duration, set_theme, FFMPEG_PATH,
)

WS = Path("/workspace")
DAY_DIR = WS / "work" / "oljusuni-1207"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
CAP = WS / "work" / "oljusuni-1207" / "captures"
TEMP = str(BASE_DIR / "_tmp" / "olju_1207_shorts")

for d in (VID_DIR, PREVIEW):
    d.mkdir(parents=True, exist_ok=True)

GAON_SOLO = [{"name": "adult_woman", "height": 660, "cx": 540}]
BORAM_SOLO = [{"name": "adult_man", "height": 780, "cx": 540}]
TWO_SHOT = [
    {"name": "adult_woman", "height": 620, "cx": 300},
    {"name": "adult_man", "height": 700, "cx": 790},
]
END_SHOT = [
    {"name": "adult_man", "height": 700, "cx": 330},
    {"name": "adult_woman", "height": 640, "cx": 780},
]

SHOT_OPTION = {
    "path": str(CAP / "F0CPWK1RN91.png"),
    "crop": [720, 355, 1105, 545],
    "box": [60, 500, 1020, 980],
}
SHOT_FLOW = {
    "path": str(CAP / "F0CQ0T2V2RL.png"),
    "crop": [8, 95, 300, 200],
    "box": [140, 560, 940, 860],
}

BEATS = [
    {"chapter": "오늘의 질문", "caption": "코스피 -0.34%, 왜 보안주 14개는 상한가였나?",
     "text": "코스피는 빠졌는데, 왜 보안주 열네 개는 상한가였을까요?",
     "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "답", "caption": "지수는 대형주가 눌렀고, 돈은 보안으로 갔다",
     "text": "지수는 대형주가 눌렀고, 시장은 보안으로 갔습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "코스피 5,223.94 (-0.34%)"},
    {"chapter": "장 마감", "caption": "상승 625개 · 하락 244개",
     "text": "코스피 오천이백이십삼, 약보합인데 상승 종목이 육백이십오 개였습니다.",
     "speaker": "adult_man", "cast": [],
     "memo": ["오늘의 숫자", "코스피 5,223.94 (-0.34%)", "상승 625 · 하락 244", "외국인 -5,863억"]},
    {"chapter": "보안", "caption": "보안 +18.85%, 상한가 14개",
     "text": "보안 업종은 십팔 퍼센트, 상한가가 열네 개 나왔습니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO, "keyword": "보안 +18.85% · 상한가 14개"},
    {"chapter": "이유", "caption": "LG엔솔 랜섬웨어, 전 세계 생산 중단",
     "text": "엘지엔솔 랜섬웨어로 전 세계 생산이 멈춘 여파입니다.",
     "speaker": "adult_man", "cast": [], "shot": SHOT_FLOW},
    {"chapter": "선물", "caption": "장 막판 매도, 오후 -4,331계약",
     "text": "선물은 장 막판 매도, 오후에 사천삼백삼십일 계약입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "옵션", "caption": "콜 +285억 · 풋 +50억 양매수",
     "text": "그런데 콜 이백팔십오억, 풋 오십억을 함께 샀습니다. 변동성을 산 겁니다.",
     "speaker": "adult_woman", "cast": [],
     "memo": ["옵션 양매수", "콜 +285억 · 풋 +50억", "만기 D-3 변동성"]},
    {"chapter": "주의", "caption": "내일 10시까지 역방향 조심",
     "text": "내일 열 시까지는 흐름과 반대로 움직일 수 있습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "오늘의 관심주 1", "caption": "엑스게이트 33,850원 (+6.78%)",
     "text": "관심주 첫 번째, 엑스게이트입니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO, "keyword": "엑스게이트 +6.78%"},
    {"chapter": "", "caption": "52주 최고 · 기관 6일 연속 순매수",
     "text": "삼만삼천팔백오십 원, 오십이 주 최고, 기관 엿새 연속 순매수입니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO},
    {"chapter": "오늘의 관심주 2", "caption": "삼성SDS 263,000원 (+10.50%)",
     "text": "두 번째, 삼성에스디에스입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "삼성SDS +10.50%"},
    {"chapter": "", "caption": "기관 +726억 5일 연속",
     "text": "이십육만 삼천 원, 십 점 오 퍼센트, 기관 칠백이십육억 닷새 연속입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "오늘과 내일", "caption": "오늘 ▼약보합 · 내일 ▲약상승~중상승",
     "text": "오늘은 약보합, 내일은 약상승에서 중상승을 봅니다.",
     "speaker": "adult_man", "cast": END_SHOT,
     "badge": "이 글은 오후 4시까지의 수급으로 분석했습니다"},
]


def main():
    set_theme(brand="올.주.선.이", title="올바른 주식·선물 이해하기",
              footer="자세한 칼럼은 댓글 참조",
              subscribe="구독·알림·좋아요는 힘이 됩니다")
    out = VID_DIR / "2026-12-07-올주선이-14회차-장마감-관심주.mp4"
    res = render_paperdoll_shorts(BEATS, str(out), "코스피 5,223 보안 강세",
                                  TEMP,
                                  keyword_by_beat=[b.get("keyword", "") for b in BEATS],
                                  gap=0.25, engine="typecast")
    total = probe_duration(out)
    print(f"total {total:.2f}s frames {res['frames']} -> {out}")
    # 검수용 프레임 그리드
    from PIL import Image
    times = [1.5, 5, 9, 13, 17, 21, 26, 31, 36, 41, 46, 50, 54, 58]
    frames = []
    for i, t in enumerate(times):
        p = PREVIEW / f"f{i:02d}.png"
        subprocess.run([FFMPEG_PATH, "-y", "-ss", str(min(t, total - 0.5)), "-i", str(out),
                        "-frames:v", "1", str(p)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        frames.append(p)
    thumbs = [Image.open(p).resize((270, 480), Image.LANCZOS) for p in frames]
    cols = 7
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 270, rows * 480), "white")
    for i, th in enumerate(thumbs):
        sheet.paste(th, ((i % cols) * 270, (i // cols) * 480))
    sheet.save(DAY_DIR / "check_grid.png")
    print("grid ->", DAY_DIR / "check_grid.png")


if __name__ == "__main__":
    main()
