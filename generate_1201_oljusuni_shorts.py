#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""올.주.선.이 2026-12-01 쇼츠 2편 (시황 / 선물·수급) — 종이인형 대화 쇼츠.

- 배경: stock_bg_9x16.png (주식시장 차트 칠판, 1080x1920)
- 캐스트: 보람(adult_man·도윤) ↔ 가온(adult_woman·다은)
- 승태 님 캡처 3장 중 핵심 화면 2장을 컷으로 활용(shot)
- 방향: 오늘 ▲중상승 / 내일(12/2) ▲약상승 (승태 님 확정)
- 블로그: 시황 224500098578 / 수급 224500099891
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
DAY_DIR = BASE_DIR / "content" / "2026-12-01-02"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
DOWNLOADS = WS / "downloads"
TEMP = "/tmp/oljusuni_1201_build"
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

DIRECTION_CAPTION = "오늘 ▲중상승 · 내일 ▲약상승"

SHOT_MARKET = {
    "path": str(CAP_DIR / "oljusuni-1201-cap1.png"),
    "crop": [10, 55, 1125, 600],
    "box": [60, 470, 1020, 1200],
}
SHOT_FLOW = {
    "path": str(CAP_DIR / "oljusuni-1201-cap3.png"),
    "crop": [0, 18, 560, 382],
    "box": [60, 470, 1020, 1090],
}

# ---------------------------------------------------------------- 시황 편
MARKET_BEATS = [
    {"chapter": "오늘의 질문", "caption": "코스피, 5,300을 넘었다가 다시 내려왔습니다",
     "text": "코스피가 오늘 오천삼백을 넘었다가 다시 내려왔습니다. 왜 그런 거죠?",
     "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "답", "caption": "장중 5,393, 마감 5,284",
     "text": "장중에는 오천삼백구십삼까지 갔는데, 마감은 오천이백팔십사였습니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "장중 5,393 → 마감 5,284"},
    {"chapter": "", "caption": "그럼 오늘도 오른 건가요?",
     "text": "그럼 오늘도 오른 건가요?", "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "4거래일", "caption": "1.21% 상승, 나흘 연속 12.5%",
     "text": "네, 일 점 이 일 퍼센트 올랐습니다. 나흘 연속이고, 누적으로는 십이 점 오 퍼센트입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO,
     "memo": ["오늘의 숫자", "코스피 5,284.58 (+1.21%)", "4거래일 연속 +12.5%", "코스닥 731.72 (-0.66%)"]},
    {"chapter": "수급", "caption": "외국인 9,331억 매수, 장 막판 선물 4,500억 매도",
     "text": "외국인은 현물 구천삼백삼십일억을 샀고, 장 막판에 선물 사천오백억을 팔았습니다.",
     "speaker": "adult_man", "cast": [], "shot": SHOT_MARKET},
    {"chapter": "", "caption": "막판에 왜 팔았을까요?",
     "text": "막판에 왜 팔았을까요?", "speaker": "adult_woman", "cast": TWO_SHOT},
    {"chapter": "청산", "caption": "미결제 4,730계약 감소, 새 매도가 아니다",
     "text": "미결제가 사천칠백삼십 계약 줄었습니다. 새로 판 게 아니라, 있던 걸 정리한 겁니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO, "keyword": "미결제 -4,730계약"},
    {"chapter": "두 구간", "caption": "09시 30분과 15시 30분, 두 번 흔들린다",
     "text": "그래서 아침 아홉 시 반과, 오후 세 시 반에 두 번 흔들리는 거군요.",
     "speaker": "adult_woman", "cast": GAON_SOLO},
    {"chapter": "", "caption": "선물 수급과 SK하이닉스 자사주가 결정",
     "text": "맞습니다. 그 두 구간은 선물 수급과 SK하이닉스 자사주 매입이 결정합니다. 눌림에서 담는 자리입니다.",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "다음 편", "caption": DIRECTION_CAPTION,
     "text": "오늘은 중상승, 내일은 약상승입니다. 다음 편은 수급으로 봅니다.",
     "speaker": "adult_man", "cast": END_SHOT,
     "badge": "다음 편 · 선물·수급 편에서 계속"},
]

# ---------------------------------------------------------------- 수급 편
FLOW_BEATS = [
    {"chapter": "오늘의 질문", "caption": "외국인은 현물을 사고 선물은 왜 팔았을까요?",
     "text": "외국인은 현물을 사고, 선물은 왜 팔았을까요?",
     "speaker": "adult_man", "cast": BORAM_SOLO},
    {"chapter": "답", "caption": "현물 +9,331억, 장 막판 선물 -4,500억",
     "text": "현물은 구천삼백삼십일억을 샀고, 선물은 장 막판에 사천오백억을 팔았습니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO, "keyword": "선물 -4,500억"},
    {"chapter": "감마", "caption": "총 GEX +4,775억, 플립 734.2",
     "text": "그런데 감마는 여전히 플러스입니다. 총 지이엑스는 사천칠백칠십오억, 플립은 칠백삼십사입니다.",
     "speaker": "adult_woman", "cast": [], "shot": SHOT_FLOW},
    {"chapter": "", "caption": "베이시스는요?",
     "text": "베이시스는요?", "speaker": "adult_man", "cast": TWO_SHOT},
    {"chapter": "베이시스", "caption": "어제 -1.81에서 -0.06으로",
     "text": "어제 마이너스 일 점 팔일에서, 오늘 마이너스 영 점 영육까지 좁혀졌습니다. 매도 압력이 빠진 자리입니다.",
     "speaker": "adult_woman", "cast": GAON_SOLO,
     "memo": ["수급의 세 숫자", "베이시스 -1.81 → -0.06", "미결제 164,622 (-4,730)", "투기지수 -20 (청산 우위)"]},
    {"chapter": "", "caption": "그럼 내일은 뭘 보면 되죠?",
     "text": "그럼 내일은 뭘 보면 되죠?", "speaker": "adult_man", "cast": TWO_SHOT},
    {"chapter": "내일 볼 것", "caption": "820.50 위 시작 · 미결제 반등 · 외국인 선물 순매수",
     "text": "팔백이십 점 오 위에서 시작하는지, 미결제가 다시 느는지, 외국인 선물이 순매수로 돌아서는지 보세요.",
     "speaker": "adult_woman", "cast": GAON_SOLO},
    {"chapter": "오늘과 내일", "caption": DIRECTION_CAPTION,
     "text": "오늘은 중상승, 내일은 약상승입니다.",
     "speaker": "adult_man", "cast": END_SHOT,
     "badge": "이 글은 오후 4시까지의 수급으로 분석했습니다"},
]

NAMES = {"adult_man": "보람", "adult_woman": "가온"}


def write_script(name, title, beats, blog_url):
    rows = ["", "| # | 화자 | 챕터 | 화면 자막 | 대사 |", "| :--- | :--- | :--- | :--- | :--- |"]
    for i, b in enumerate(beats, 1):
        rows.append(f"| {i} | {NAMES[b['speaker']]} | {b['chapter'] or '-'} | {b['caption']} | {b['text']} |")
    body = [
        f"# 올.주.선.이 2026-12-01 쇼츠 대본 — {title}",
        "",
        f"- 원문: {blog_url}",
        "- 규격: 1080x1920 24fps, 60초 미만, 상단 헤더 + 하단 종이인형(칠판 배경)",
        "- 캐스트: 보람(도윤) ↔ 가온(다은), Typecast ssfm-v31",
        "- 방향: 오늘 ▲중상승 / 내일(12/2) ▲약상승 · 누적 적중률 없음",
        "- 컷: 승태 님 캡처(슬랙 #올주선이-캡처) 화면 1컷 삽입",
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
        render(MARKET_BEATS, "2026-12-01-올주선이-시황-쇼츠.mp4", "코스피 5,284 마감",
               "shorts_script_market.md", "시황 편",
               "https://m.blog.naver.com/kst104/224500098578")
    render(FLOW_BEATS, "2026-12-01-올주선이-선물수급-쇼츠.mp4", "외국인 선물 4,500억",
           "shorts_script_flow.md", "선물·수급 편",
           "https://m.blog.naver.com/kst104/224500099891")


if __name__ == "__main__":
    main()
