#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 24 유튜브 쇼츠 (종이인형 레이아웃) — 잘.의.정.바
주제: 겨울철 소아 고열·열성경련 대처법 (해열제 교차복용과 응급실 신호)
블로그: https://m.blog.naver.com/kst104/224499175877
연출(2026-11-25 확정 4단): 환자 질문 → 닥터 온 클로즈업 설명 → 2~3인 대화 → Day 25 예고
음성: Typecast ssfm-v31 7캐릭터 보이스(닥터 온 상현 / 가온 다은 / 보람 도윤)
의학 안전선(검수봇 promokorea-dot 제안): 첫 경련은 5분을 기다리지 말고 바로 119.
  생후 12개월 미만으로 좁히지 않고 '처음 경련' 전체에 적용한다.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from engine.paperdoll_video_engine import render_paperdoll_shorts, probe_duration, set_theme, FFMPEG_PATH  # noqa: E402

DAY_DIR = BASE_DIR / "content" / "2026-12-01-01"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
TEMP = "/tmp/day24_paperdoll_build"
DOWNLOADS = Path("/workspace/downloads")
for d in (VID_DIR, PREVIEW):
    d.mkdir(parents=True, exist_ok=True)

OUT_MP4 = DOWNLOADS / "Day24_소아고열_열성경련_쇼츠.mp4"
GIF_OUT = DOWNLOADS / "Day24_소아고열_미리보기.gif"
TOPIC_KEYWORD = "소아 고열 · 열성경련"

DOCTOR_CU = {"name": "doctor", "height": 1000, "cx": 830, "crop": 0.60}
MOTHER_DOCTOR = [
    {"name": "adult_woman", "height": 650, "cx": 330},
    {"name": "doctor", "height": 720, "cx": 780},
]
GROUP = [
    {"name": "adult_woman", "height": 640, "cx": 180},
    {"name": "doctor", "height": 790, "cx": 540},
    {"name": "adult_man", "height": 620, "cx": 880},
]

BEATS = [
    {
        "chapter": "오늘의 질문",
        "caption": "첫 경련이면 5분 기다리지 말고 119",
        "speaker": "adult_woman",
        "text": "아이가 처음 경련했는데, 오 분을 기다리면 되나요?",
        "cast": MOTHER_DOCTOR,
        "keyword": "첫 경련은 바로 119",
    },
    {
        "chapter": "바로 답합니다",
        "caption": "첫 경련이면 나이와 상관없이 바로 119",
        "speaker": "doctor",
        "text": "아니요. 처음 경련이면 나이와 상관없이 바로 일일구입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["첫 경련은 바로 119", "5분 기다리지 않기", "나이 제한 없음"],
    },
    {
        "chapter": "열보다 반응",
        "caption": "39도보다 아이의 반응이 먼저입니다",
        "speaker": "doctor",
        "text": "삼십구 도라는 숫자보다, 아이의 반응을 먼저 보세요. 눈을 맞추고 목을 가누는지 보세요.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["눈 맞춤", "목 가누기", "소변·울음 힘"],
    },
    {
        "chapter": "해열제 기준",
        "caption": "해열제는 나이가 아니라 몸무게",
        "speaker": "doctor",
        "text": "해열제는 나이가 아니라 몸무게로 용량을 정합니다. 라벨의 농도부터 확인하세요.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["몸무게 mg/kg 기준", "시럽 농도 확인", "100·160mg/5mL 구분"],
    },
    {
        "chapter": "먹이는 간격",
        "caption": "아세트아미노펜 4~6시간 · 이부프로펜 6~8시간",
        "speaker": "doctor",
        "text": "아세트아미노펜은 사에서 육 시간, 이부프로펜은 육에서 여덟 시간 간격입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["아세트아미노펜 4~6시간", "이부프로펜 6~8시간", "한 약으로 되면 그것만"],
    },
    {
        "chapter": "교차복용",
        "caption": "집에서 번갈아 먹이는 건 권하지 않습니다",
        "speaker": "doctor",
        "text": "집에서 두 약을 번갈아 먹이는 방법은 권하지 않습니다. 먹인 시간을 적어 두세요.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["과량·혼동 위험", "먹인 시간 종이에 기록", "이틀 넘으면 진료"],
    },
    {
        "chapter": "경련이 났다면",
        "caption": "옆으로 눕히고 시간을 재세요",
        "speaker": "doctor",
        "text": "경련 중에는 아이를 옆으로 눕히고, 시간을 재세요. 입에는 아무것도 넣지 마세요.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["옆으로 눕히기", "휴대폰으로 시작 시각", "입에 아무것도 넣지 않기"],
    },
    {
        "chapter": "즉시 119",
        "caption": "5분이 넘거나 24시간 안에 반복되면 119",
        "speaker": "doctor",
        "text": "오 분이 넘거나, 하루 안에 다시 경련하면 즉시 일일구입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["5분 초과 → 119", "24시간 내 반복 → 119", "한쪽만 떨려도 119"],
    },
    {
        "chapter": "부모가 묻습니다",
        "caption": "입에 수건을 물려야 하나요?",
        "speaker": "adult_woman",
        "text": "경련할 때 입에 수건을 물려야 하나요?",
        "cast": MOTHER_DOCTOR,
    },
    {
        "chapter": "다음 편 예고",
        "caption": "다음 편: 밤에 가슴이 답답할 때",
        "speaker": "doctor",
        "text": "절대 넣지 마세요. 다음 편은 밤에 가슴이 답답할 때입니다.",
        "cast": GROUP,
        "nod": True,
        "badge": "다음 편 예고 · 심야 가슴 통증",
    },
]

NAMES = {"doctor": "닥터 온", "adult_man": "보람", "adult_woman": "가온", "boy": "몽이", "girl": "콩이"}


def write_script():
    total = sum(len(b["text"]) for b in BEATS)
    lines = [
        "# Day 24 유튜브 쇼츠 대본 — 소아 고열 · 열성경련",
        "",
        "- 원문: https://m.blog.naver.com/kst104/224499175877 (39도 열보다 위험한 건 아이의 상태입니다, 소아 고열과 열성경련 대처법)",
        "- 규격: 1080x1920 24fps, 60초 미만, 상단 1/5 헤더 + 하단 4/5 3D 병원 배경 종이인형",
        "- 캐스트: 가온(다은)·닥터 온(상현)·보람(도윤), Typecast ssfm-v31",
        f"- 대본 분량: {total}자",
        "- 의학 안전선: 첫 경련은 5분을 기다리지 말고 바로 119(생후 12개월 미만으로 좁히지 않음)",
        "",
        "| # | 화자 | 챕터 | 화면 자막 | 대사 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for i, b in enumerate(BEATS, 1):
        lines.append(f"| {i} | {NAMES[b['speaker']]} | {b['chapter']} | {b['caption']} | {b['text']} |")
    lines += [
        "",
        "## 연출 메모",
        "- 1비트: 엄마 가온이 '처음 경련했는데 5분을 기다리면 되나요'라고 묻고, 첫 화면 자막은 '첫 경련이면 5분 기다리지 말고 119'를 띄운다(검수봇 제안 훅).",
        "- 2비트: 닥터 온이 '처음 경련이면 나이와 상관없이 바로 119'라고 바로 답한다(질문 → 즉답 구조).",
        "- 3~8비트: 닥터 온 상반신 클로즈업 + 노란 메모지로 열보다 반응·몸무게 기준 용량·4~6/6~8시간 간격·교차복용 비권장·옆으로 눕히기·119 기준을 설명한다.",
        "- 9~10비트: 가온이 '입에 수건을 물려야 하나요'를 묻고, 닥터 온이 3인 앞에서 '절대 넣지 마세요'와 Day 25 심야 가슴 통증을 예고한다.",
        "- 숫자는 TTS 오독을 막기 위해 대본에서 한글 발음으로 적었다(오 분·일일구·삼십구 도·사에서 육 시간·여덟 시간).",
        "- 하단 문구: 잘.의.정.바 · 자세한 칼럼은 댓글 참조",
        "",
    ]
    (VID_DIR / "shorts_script.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"✅ 대본: {VID_DIR / 'shorts_script.md'} ({total}자)")


def write_times(timeline):
    rows = []
    for i, (b, tl) in enumerate(zip(BEATS, timeline), 1):
        mm, ss = divmod(int(round(tl["start"])), 60)
        rows.append({"beat": i, "start": f"{mm:02d}:{ss:02d}", "start_sec": tl["start"],
                     "duration": tl["dur"], "chapter": b["chapter"], "caption": b["caption"],
                     "speaker": NAMES[b["speaker"]]})
    data = {"beats": rows, "total_sec": timeline[-1]["end"]}
    (VID_DIR / "scene_times.json").write_text(json.dumps(data, ensure_ascii=False, indent=2),
                                              encoding="utf-8")
    print("\n비트별 시작 시각")
    for r in rows:
        print(f"  {r['start']}  {r['chapter']}  ({r['duration']}초)")


def make_preview(video: Path, total: float):
    subprocess.run([FFMPEG_PATH, "-y", "-i", str(video), "-vf",
                    "fps=1.6,scale=420:-1:flags=lanczos,split[s0][s1];"
                    "[s0]palettegen=max_colors=192[p];[s1][p]paletteuse=dither=bayer",
                    "-loop", "0", str(GIF_OUT)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.copy(GIF_OUT, PREVIEW / "moving_preview.gif")
    caps = []
    for idx, frac in enumerate([0.03, 0.14, 0.27, 0.41, 0.55, 0.70, 0.84, 0.95], 1):
        cap = PREVIEW / f"scene{idx}_preview.png"
        subprocess.run([FFMPEG_PATH, "-y", "-ss", f"{total * frac:.2f}", "-i", str(video),
                        "-frames:v", "1", str(cap)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        caps.append(cap)
    return caps


def main():
    set_theme(brand="잘.의.정.바")
    write_script()
    res = render_paperdoll_shorts(BEATS, str(OUT_MP4), TOPIC_KEYWORD, TEMP,
                                  keyword_by_beat=[b.get("keyword", "") for b in BEATS],
                                  gap=0.32, engine="typecast")
    print(f"\n✅ 렌더 완료: {OUT_MP4} ({res['total_sec']}초, {res['frames']}프레임)")
    shutil.copy(OUT_MP4, VID_DIR / "paperdoll_shorts_video.mp4")
    write_times(res["beats"])
    total = probe_duration(OUT_MP4)
    caps = make_preview(OUT_MP4, total)
    print(f"   - 실측 길이 {total:.2f}초")
    print(f"   - GIF {GIF_OUT} ({GIF_OUT.stat().st_size/1024/1024:.2f}MB)")
    for c in caps:
        print("   - 캡처", c)


if __name__ == "__main__":
    main()
