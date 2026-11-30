#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 23 유튜브 쇼츠 (종이인형 레이아웃) — 잘.의.정.바
주제: 코피에 고개를 뒤로 젖히면 안 되는 이유 · 겨울 코막힘과 축농증 구별법
블로그: https://m.blog.naver.com/kst104/224497669842
연출(2026-11-25 확정 4단): 환자 질문 → 닥터 온 클로즈업 설명 → 2~3인 대화 → Day 24 예고
음성: Typecast ssfm-v31 7캐릭터 보이스(닥터 온 상현 / 보람 도윤 / 가온 다은)
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from engine.paperdoll_video_engine import render_paperdoll_shorts, probe_duration, set_theme, FFMPEG_PATH  # noqa: E402

DAY_DIR = BASE_DIR / "content" / "2026-11-30-01"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
TEMP = "/tmp/day23_paperdoll_build"
DOWNLOADS = Path("/workspace/downloads")
for d in (VID_DIR, PREVIEW):
    d.mkdir(parents=True, exist_ok=True)

OUT_MP4 = DOWNLOADS / "Day23_코피지혈_축농증_쇼츠.mp4"
GIF_OUT = DOWNLOADS / "Day23_코피지혈_미리보기.gif"
TOPIC_KEYWORD = "코피 지혈 · 축농증"

DOCTOR_CU = {"name": "doctor", "height": 1000, "cx": 830, "crop": 0.60}
TWO_SHOT = [
    {"name": "adult_man", "height": 650, "cx": 330},
    {"name": "doctor", "height": 720, "cx": 780},
]
GROUP = [
    {"name": "adult_man", "height": 640, "cx": 180},
    {"name": "doctor", "height": 790, "cx": 540},
    {"name": "adult_woman", "height": 620, "cx": 880},
]

BEATS = [
    {
        "chapter": "오늘의 질문",
        "caption": "코피 나면 고개를 뒤로?",
        "speaker": "adult_man",
        "text": "코피가 났는데, 고개를 뒤로 젖히면 되나요?",
        "cast": TWO_SHOT,
        "keyword": "뒤로 젖히면 안 돼요",
    },
    {
        "chapter": "가장 흔한 실수",
        "caption": "피가 목으로 넘어가 토할 수 있습니다",
        "speaker": "doctor",
        "text": "아니요. 피가 목으로 넘어가 토하거나, 기도로 갈 수 있습니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["뒤로 젖히면", "피가 목으로 넘어감", "→ 구역·구토·기도 위험"],
    },
    {
        "chapter": "정답은 앞으로",
        "caption": "앉아서 앞 숙이고 콧방울 10분",
        "speaker": "doctor",
        "text": "앉아서 고개를 살짝 앞으로 숙이고, 콧방울을 십 분 꽉 누르세요.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["앉아서 앞 숙임", "콧방울 꽉 집기", "10분간 손 떼지 않기"],
    },
    {
        "chapter": "이건 하지 마세요",
        "caption": "피는 삼키지 말고 뱉으세요",
        "speaker": "doctor",
        "text": "피는 삼키지 말고 뱉으세요. 코뼈 위를 누르면 효과가 없습니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["피는 뱉어내기", "코뼈 위는 효과 없음", "20분 넘으면 응급실"],
    },
    {
        "chapter": "겨울 코막힘",
        "caption": "코막힘은 습도 문제일 수 있습니다",
        "speaker": "doctor",
        "text": "겨울 코막힘은 병이 아니라 습도 문제인 경우가 많습니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["실내 습도 40~60%", "물 조금씩 자주", "코는 한쪽씩 약하게"],
    },
    {
        "chapter": "감기 vs 축농증",
        "caption": "10일 넘게 안 낫는다면 축농증",
        "speaker": "doctor",
        "text": "코가 십 일 넘게 안 낫거나, 삼십구 도 열에 얼굴 통증이 사흘 이어지면 축농증입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["10일 이상 지속", "39도 열 + 얼굴 통증 3~4일", "좋아지다 다시 나빠짐"],
    },
    {
        "chapter": "응급실 신호",
        "caption": "눈 주위 부종 · 고열 · 목 뻣뻣함",
        "speaker": "doctor",
        "text": "눈이 붓고 시야가 흐려지거나, 이마가 붓고 눌러서 아프면 응급실입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["눈 붓고 시야 흐림", "이마 부종", "고열 + 목 뻣뻣함"],
    },
    {
        "chapter": "언제 병원에",
        "caption": "그럼 코피가 20분 넘게 안 멈추면요?",
        "speaker": "adult_man",
        "text": "그럼 코피가 이십 분 넘게 안 멈추면 병원에 가야죠?",
        "cast": TWO_SHOT,
    },
    {
        "chapter": "바로 응급실",
        "caption": "20분이면 바로 응급실입니다",
        "speaker": "doctor",
        "text": "네, 바로 응급실입니다. 항응고제를 먹고 있다면 더 서두르세요.",
        "cast": GROUP,
        "nod": True,
    },
    {
        "chapter": "다음 편 예고",
        "caption": "다음 편: 아이 고열과 열성경련",
        "speaker": "doctor",
        "text": "다음 편은 아이 고열과 열성경련 대처법입니다.",
        "cast": GROUP,
        "nod": True,
        "badge": "다음 편 예고 · 소아 고열과 열성경련",
    },
]

NAMES = {"doctor": "닥터 온", "adult_man": "보람", "adult_woman": "가온", "boy": "몽이", "girl": "콩이"}


def write_script():
    total = sum(len(b["text"]) for b in BEATS)
    lines = [
        "# Day 23 유튜브 쇼츠 대본 — 코피 지혈 · 겨울 코막힘과 축농증",
        "",
        "- 원문: https://m.blog.naver.com/kst104/224497669842 (코피에 고개를 뒤로 젖히면 안 되는 이유, 겨울 코막힘과 축농증 구별법)",
        "- 규격: 1080x1920 24fps, 60초 미만, 상단 1/5 헤더 + 하단 4/5 3D 병원 배경 종이인형",
        "- 캐스트: 보람(도윤)·닥터 온(상현)·가온(다은), Typecast ssfm-v31",
        f"- 대본 분량: {total}자",
        "",
        "| # | 화자 | 챕터 | 화면 자막 | 대사 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for i, b in enumerate(BEATS, 1):
        lines.append(f"| {i} | {NAMES[b['speaker']]} | {b['chapter']} | {b['caption']} | {b['text']} |")
    lines += [
        "",
        "## 연출 메모",
        "- 1비트: 보람이 코피 상황에서 고개를 뒤로 젖히는지 묻는다(환자 질문).",
        "- 2~7비트: 닥터 온 상반신 클로즈업 + 노란 메모지로 뒤로 젖히면 안 되는 이유·콧방울 10분·습도 40~60%·축농증 시간표·응급실 신호를 설명한다.",
        "- 8~10비트: 보람이 20분 기준을 되묻고, 닥터 온이 3인 앞에서 응급실 기준과 Day 24 소아 고열을 예고한다.",
        "- 숫자는 TTS 오독을 막기 위해 대본에서 한글 발음으로 적었다(십 분·이십 분·십 일·삼십구 도·사흘).",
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
