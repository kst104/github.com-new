#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 25 유튜브 쇼츠 (종이인형 레이아웃) — 잘.의.정.바
주제: 겨울철 심야 가슴 통증 — 역류성 식도염 vs 협심증·대동맥박리 구별법
블로그: https://m.blog.naver.com/kst104/224500673176
연출(2026-11-25 확정 4단): 환자 질문 → 닥터 온 클로즈업 설명 → 2~3인 대화 → Day 26 예고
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

DAY_DIR = BASE_DIR / "content" / "2026-12-02-01"
VID_DIR = DAY_DIR / "video"
PREVIEW = VID_DIR / "preview"
TEMP = "/tmp/day25_paperdoll_build"
DOWNLOADS = Path("/workspace/downloads")
for d in (VID_DIR, PREVIEW):
    d.mkdir(parents=True, exist_ok=True)

OUT_MP4 = DOWNLOADS / "Day25_심야흉통_쇼츠.mp4"
GIF_OUT = DOWNLOADS / "Day25_심야흉통_미리보기.gif"
TOPIC_KEYWORD = "심야 가슴 통증"

DOCTOR_CU = {"name": "doctor", "height": 1000, "cx": 830, "crop": 0.60}
PATIENT_DOCTOR = [
    {"name": "adult_man", "height": 650, "cx": 330},
    {"name": "doctor", "height": 720, "cx": 780},
]
WOMAN_DOCTOR = [
    {"name": "adult_woman", "height": 650, "cx": 330},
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
        "caption": "밤 가슴 답답, '체한 것 같다'고 넘기면",
        "speaker": "adult_man",
        "text": "밤에 가슴이 답답할 때, 체한 것 같다고 넘기면 안 되는 이유, 알고 계셨나요?",
        "cast": PATIENT_DOCTOR,
        "keyword": "체한 게 아닐 수 있어요",
    },
    {
        "chapter": "바로 답합니다",
        "caption": "그 '답답함', 심장 신호일 수 있습니다",
        "speaker": "doctor",
        "text": "체한 것 같다는 그 느낌, 심장이 보내는 신호일 수 있습니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["체한 느낌 = 증상 표현", "원인은 식도·심장·대동맥", "느낌만으로 판단 금지"],
    },
    {
        "chapter": "감별의 축",
        "caption": "어떻게·얼마나·무엇이 낫게 했나",
        "speaker": "doctor",
        "text": "병명보다 세 가지를 보세요. 어떻게 아팠는지, 얼마나 갔는지, 무엇이 낫게 했는지입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["어떻게 아픈가", "언제·얼마나 갔나", "무엇이 낫게 했나"],
    },
    {
        "chapter": "역류성 식도염",
        "caption": "앉으면 가라앉고 누우면 타는 듯",
        "speaker": "doctor",
        "text": "앉으면 가라앉고 누우면 타는 듯하면, 역류성 식도염입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["앉으면 가라앉음", "누우면 타는 듯", "신물·쓴맛·마른기침"],
    },
    {
        "chapter": "협심증",
        "caption": "5~15분 조이고 턱·왼팔로 번짐",
        "speaker": "doctor",
        "text": "힘쓸 때 오 분에서 십오 분 조이고, 턱과 왼팔로 번지면 협심증입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["힘쓸 때 5~15분", "조이고 짓누름", "턱·왼팔·어깨로 번짐"],
    },
    {
        "chapter": "대동맥박리",
        "caption": "갑자기 최고조, 등 견갑골 사이로",
        "speaker": "doctor",
        "text": "갑자기 최고조로 찢어지며 등 가운데로 번지면, 대동맥박리입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["갑자기 최고 강도", "찢어지듯 뜯어지듯", "등(견갑골 사이)으로 이동"],
    },
    {
        "chapter": "즉시 119",
        "caption": "20분 초과·식은땀·호흡곤란이면 119",
        "speaker": "doctor",
        "text": "이십 분을 넘기거나 식은땀과 호흡곤란이 붙으면 즉시 일일구입니다.",
        "cast": [DOCTOR_CU],
        "closeup": True,
        "memo": ["20분 넘으면 119", "식은땀·호흡곤란", "찢어지듯 등 통증"],
    },
    {
        "chapter": "환자가 묻습니다",
        "caption": "소화제 먹고 한 시간만 더?",
        "speaker": "adult_woman",
        "text": "소화제를 먹고 한 시간만 더 기다려 보면 안 될까요?",
        "cast": WOMAN_DOCTOR,
    },
    {
        "chapter": "절대 안 됩니다",
        "caption": "그 한 시간에 심장근육이 죽습니다",
        "speaker": "doctor",
        "text": "안 됩니다. 그 한 시간이 심장근육이 죽는 시간입니다.",
        "cast": WOMAN_DOCTOR,
    },
    {
        "chapter": "다음 편 예고",
        "caption": "다음 편: 손끝이 하얗게 변할 때",
        "speaker": "doctor",
        "text": "손끝이 하얗게 변했다가 파래지면, 추위 탓일까요?",
        "cast": GROUP,
        "nod": True,
        "badge": "다음 편 예고 · 레이노 증후군",
    },
]

NAMES = {"doctor": "닥터 온", "adult_man": "보람", "adult_woman": "가온", "boy": "몽이", "girl": "콩이"}


def write_script():
    total = sum(len(b["text"]) for b in BEATS)
    lines = [
        "# Day 25 유튜브 쇼츠 대본 — 심야 가슴 통증",
        "",
        "- 원문: https://m.blog.naver.com/kst104/224500673176 (밤에 가슴이 답답할 때 '체한 것 같다'고 넘기면 안 되는 이유)",
        "- 규격: 1080x1920 24fps, 60초 미만, 상단 1/5 헤더 + 하단 4/5 3D 병원 배경 종이인형",
        "- 캐스트: 보람(도윤)·닥터 온(상현)·가온(다은), Typecast ssfm-v31",
        f"- 대본 분량: {total}자",
        "- 의학 안전선: 20분 넘는 흉통·식은땀·호흡곤란은 즉시 119, 증상이 멈춰도 처음 겪은 조이는 흉통이면 진료",
        "",
        "| # | 화자 | 챕터 | 화면 자막 | 대사 |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for i, b in enumerate(BEATS, 1):
        lines.append(f"| {i} | {NAMES[b['speaker']]} | {b['chapter']} | {b['caption']} | {b['text']} |")
    lines += [
        "",
        "## 연출 메모",
        "- 1비트: 보람이 '밤에 가슴이 답답할 때 체한 것 같다고 넘기면 안 되는 이유'를 묻고, 첫 화면 자막은 '밤 가슴 답답, 체한 것 같다고 넘기면'을 띄운다(질문 먼저).",
        "- 2비트: 닥터 온이 '체한 것 같다는 그 느낌, 심장이 보내는 신호일 수 있습니다'로 바로 답한다(질문 → 즉답).",
        "- 3비트: 감별의 축(어떻게 아팠는지·얼마나 갔는지·무엇이 낫게 했는지)을 노란 메모지로 먼저 세운다.",
        "- 4~6비트: 역류성 식도염 / 협심증 / 대동맥박리 3줄 감별을 닥터 온 클로즈업 + 메모지로 한 비트씩.",
        "- 7비트: 20분 초과·식은땀·호흡곤란이면 즉시 119.",
        "- 8~9비트: 가온이 '소화제 먹고 한 시간만 더'를 묻고, 닥터 온이 2인 앞에서 '안 됩니다'로 끊는다.",
        "- 10비트: 3인 앞에서 Day 26 레이노 증후군을 질문으로 예고한다.",
        "- 숫자는 TTS 오독을 막기 위해 대본에서 한글 발음으로 적었다(오 분·십오 분·이십 분·일일구).",
        "- 하단 문구: 잘.의.정.바 · 자세한 칼럼은 댓글 참조",
        "",
        "## 삽화 판단",
        "- 제공된 삽화 6장은 1200x900 블로그용으로 캐릭터와 노란 메모지가 이미 들어 있어, 영상에 그대로 얹으면 종이인형·메모지가 이중으로 겹친다.",
        "- 그래서 영상은 Day 23·24와 같은 종이인형 + 노란 메모지 + 자막 구성으로 통일하고, 삽화는 블로그 본문용으로 그대로 둔다.",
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
