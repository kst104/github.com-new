#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""올.주.선.이 2026-12-02 쇼츠 2편 (시황 / 선물·수급) — 종이인형 대화 쇼츠.

- 배경: stock_bg_9x16.png (주식시장 차트 칠판, 1080x1920)
- 캐스트: 보람(adult_man·도윤) ↔ 가온(adult_woman·다은), Typecast ssfm-v31
- 승태 님 캡처 3장을 컷으로 활용(shot)
- 방향(승태 님 확정): 오늘 ▲약상승 / 내일(12/3) ▲약상승~중상승
- 블로그: 시황 224501390575 / 수급 224501394266
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from engine.paperdoll_video_engine import (  # noqa: E402
    render_paperdoll_shorts, probe_duration, set_theme, FFMPEG_PATH,
)

WS = BASE_DIR.parents[1]
DAY_DIR = BASE_DIR / "content" / "2026-12-02-01"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
DOWNLOADS = WS / "downloads"
TEMP = str(BASE_DIR / "_tmp" / "oljusuni_1202_build")
CAP_DIR = WS / "downloads"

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

DIRECTION_CAPTION = "오늘 ▲약상승 · 내일 ▲약상승~중상승"

SHOT_MARKET = {
    "path": str(CAP_DIR / "oljusuni-1202-cap2.png"),
    "crop": [15, 95, 1125, 900],
    "box": [55, 470, 1025, 1210],
}
SHOT_GEX = {
    "path": str(CAP_DIR / "oljusuni-1202-cap1.png"),
    "crop": [10, 60, 742, 392],
    "box": [60, 470, 1020, 1080],
}
SHOT_LEVEL = {
    "path": str(CAP_DIR / "oljusuni-1202-cap3.png"),
    "crop": [40, 92, 470, 352],
    "box": [70, 470, 1010, 1160],
}

# ---------------------------------------------------------------- 시황 편
MARKET_BEATS = [
    {"chapter": "오늘의 질문", "caption": "닷새째 상승인데, 왜 장중에 올린 걸 다 토해냈나요?",
     "text": "코스피가 닷새째 올랐는데, 왜 장중에 올린 걸 다 토해냈나요?",
     "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "답", "caption": "장중 5,461, 마감 5,348",
     "text": "장중에는 오천사백육십일까지 갔다가, 마감은 오천삼백사십팔이었습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "장중 5,461 → 마감 5,348"},
    {"chapter": "", "caption": "그래도 오른 건가요?",
     "text": "그래도 오른 건가요?", "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "소화", "caption": "1.22% 상승, 닷새 연속", 
     "text": "네, 일 점 이 이 퍼센트 올랐습니다. 다만 오른 힘은 매물을 받아내는 데 다 썼습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO,
     "memo": ["오늘의 숫자", "코스피 5,348.86 (+1.22%)", "장중 5,461.10 → 종가 반납", "코스닥 732.20 (+0.07%)"]},
    {"chapter": "수급", "caption": "개인이 팔고, 외국인·자사주가 받았다",
     "text": "개인과 기관이 팔았고, 외국인과 자사주가 받았습니다. 외국인 현물은 구천오백육십팔억입니다.",
     "speaker": "adult_man", "cast": [], "shot": SHOT_MARKET},
    {"chapter": "", "caption": "반도체 수급은요?",
     "text": "반도체 수급은요?", "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "다이버전스", "caption": "SK하이닉스 +20%, 반도체 수급 -8,191억",
     "text": "SK하이닉스가 저점 대비 이십 퍼센트 올라서 차익 물량이 나왔고, 반도체 수급은 마이너스 팔천백구십일억까지 벌어졌습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "-8,191억 다이버전스"},
    {"chapter": "테마", "caption": "전기·전력 추세 전환, 로봇은 하루 더",
     "text": "전기·전력은 추세 전환해서 반도체 소부장과 투톱입니다. 로봇은 하루만 더 눌리면 살 자리입니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO},
    {"chapter": "확인", "caption": "미국장 조정 때 기관이 들어오는지",
     "text": "핵심은 미국장이 조정 올 때 기관이 들어오는지입니다. 메인인 외국인 수급은 이탈이 없습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "다음 편", "caption": DIRECTION_CAPTION,
     "text": "오늘은 약상승, 내일은 약상승에서 중상승까지 봅니다. 다음 편은 수급입니다.",
     "speaker": "adult_man", "cast": END_SHOT,
     "badge": "다음 편 · 선물·수급 편에서 계속"},
]

# ---------------------------------------------------------------- 수급 편
FLOW_BEATS = [
    {"chapter": "오늘의 질문", "caption": "현물은 샀는데, 선물은 왜 안 샀나요?",
     "text": "외국인은 현물 구천오백육십팔억을 샀는데, 선물은 왜 안 샀나요?",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "답", "caption": "외국인 선물 -84계약, 사실상 무움직임",
     "text": "외국인 선물은 마이너스 팔십사 계약, 금액으로 이백십일억입니다. 사실상 움직임이 없었습니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO, "keyword": "외국인 선물 -84계약"},
    {"chapter": "감마", "caption": "총 GEX +6,187억, 플립 751.4",
     "text": "감마는 여전히 플러스입니다. 총 지이엑스 육천백팔십칠억, 플립은 칠백오십일입니다.",
     "speaker": "adult_woman", "cast": [], "shot": SHOT_GEX},
    {"chapter": "", "caption": "베이시스는요?",
     "text": "베이시스는요?", "speaker": "adult_man", "cast": TWO_SHOT},
    {"chapter": "베이시스", "caption": "이론값보다 1.18포인트 싸다",
     "text": "시장 베이시스는 마이너스 영 점 사구, 이론값보다 일 점 일팔포인트 싸게 거래됐습니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO,
     "memo": ["수급의 세 숫자", "미결제 159,812 (-4,810)", "베이시스 -0.49 (괴리 -1.18)", "투기지수 -20 (헷지·청산)"]},
    {"chapter": "주의", "caption": "12/3 위클리 만기, 쿠션이 절반으로",
     "text": "내일은 위클리 만기입니다. 감마 삼천백구십구억이 빠지면 쿠션은 이천구백팔십구억으로 줄어듭니다.",
     "speaker": "adult_man", "cast": [], "shot": SHOT_LEVEL, "keyword": "쿠션 -3,199억"},
    {"chapter": "", "caption": "그럼 내일은 뭘 보면 되죠?",
     "text": "그럼 내일은 뭘 보면 되죠?", "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "관전", "caption": "837.9 회복 · 825.3 사수",
     "text": "팔백삼십칠 점 구 회복과 팔백이십오 점 삼 사수를 보세요. 육천이백 다이렉트는 유효해서, 밀리면 사는 자리입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "837.9 회복 · 825.3 사수"},
    {"chapter": "", "caption": "내일 장에서 가장 먼저 볼 건?",
     "text": "그럼 내일 장에서 가장 먼저 볼 건 뭘까요?", "speaker": "adult_man", "cast": TWO_SHOT},
    {"chapter": "오늘과 내일", "caption": DIRECTION_CAPTION,
     "text": "개장 직후 외국인 선물이 순매수로 돌아서는지입니다. 오늘은 약상승, 내일은 약상승에서 중상승입니다.",
     "speaker": "adult_woman", "cast": END_SHOT,
     "badge": "이 글은 오후 4시까지의 수급으로 분석했습니다"},
]

NAMES = {"adult_man": "보람", "adult_woman": "가온"}


def write_script(name, title, beats, blog_url):
    rows = ["", "| # | 화자 | 챕터 | 화면 자막 | 대사 |", "| :--- | :--- | :--- | :--- | :--- |"]
    for i, b in enumerate(beats, 1):
        rows.append(f"| {i} | {NAMES[b['speaker']]} | {b['chapter'] or '-'} | {b['caption']} | {b['text']} |")
    body = [
        f"# 올.주.선.이 2026-12-02 쇼츠 대본 — {title}",
        "",
        f"- 원문: {blog_url}",
        "- 규격: 1080x1920 24fps, 60초 미만, 상단 헤더 + 하단 종이인형(차트 칠판 배경)",
        "- 캐스트: 보람(도윤) ↔ 가온(다은), Typecast ssfm-v31",
        f"- 방향(승태 님 확정): {DIRECTION_CAPTION} · 누적 적중률 없음",
        "- 컷: 승태 님 캡처(슬랙 #올주선이-캡처 12/2) 화면 삽입",
        "- 하단 고정: `자세한 칼럼은 댓글 참조` / 마지막 컷 방향 표시",
        *rows,
        "",
    ]
    p = VID_DIR / name
    p.write_text("\n".join(body), encoding="utf-8")
    print("대본:", p)


def render(beats, out_name, keyword, script_name, title, blog_url):
    write_script(script_name, title, beats, blog_url)
    out = DOWNLOADS / out_name
    res = render_paperdoll_shorts(beats, str(out), keyword, TEMP,
                                  keyword_by_beat=[b.get("keyword", "") for b in beats],
                                  gap=0.45, engine="typecast")
    total = probe_duration(out)
    cap = PREVIEW / f"{out.stem}_preview.png"
    subprocess.run([FFMPEG_PATH, "-y", "-ss", f"{total*0.5:.2f}", "-i", str(out),
                    "-frames:v", "1", str(cap)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.copy(out, VID_DIR / out_name)
    print(f"✅ {out_name}: {total:.2f}초 프레임 {res['frames']} → {cap}")
    return out, total


def main():
    set_theme(brand="올.주.선.이", title="올바른 주식·선물 이해하기",
              footer="자세한 칼럼은 댓글 참조",
              subscribe="구독·알림·좋아요는 힘이 됩니다")
    if os.environ.get("ONLY_FLOW") != "1":
        render(MARKET_BEATS, "2026-12-02-올주선이-시황-쇼츠.mp4", "코스피 5,348 마감",
               "shorts_script_market.md", "시황 편",
               "https://m.blog.naver.com/kst104/224501390575")
    render(FLOW_BEATS, "2026-12-02-올주선이-선물수급-쇼츠.mp4", "외국인 선물 -84계약",
           "shorts_script_flow.md", "선물·수급 편",
           "https://m.blog.naver.com/kst104/224501394266")


if __name__ == "__main__":
    main()
