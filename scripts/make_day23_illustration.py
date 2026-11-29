#!/usr/bin/env python3
"""Day 23(2026-11-30) 블로그 삽화: 3D 병원 배경 + 종이인형 캐릭터 + 노란 메모지."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_paperdoll_illustration as m

m.IMG_DIR = Path(__file__).resolve().parents[1] / "content" / "2026-11-30-01" / "images_v2"
m.IMG_DIR.mkdir(parents=True, exist_ok=True)

s1 = m.blog_scene(
    "day23_v2_scene1_건조한실내.png",
    characters=[("adult_woman", 470, 220), ("doctor", 550, 505)],
    note_lines=[("head", "겨울 코막힘"), ("body", "실내 습도 40~60%"), ("body", "물 자주 마시기"),
                ("body", "코 세게 풀지 않기"), ("body", "10분 맞통풍")],
    note_pos=(668, 145), tag_txt="건조한 실내 · 코점막",
)
s2 = m.blog_scene(
    "day23_v2_scene2_축농증기준.png",
    characters=[("grandma", 465, 215), ("doctor", 548, 505)],
    note_lines=[("head", "세균성 의심 기준"), ("body", "10일 넘게 지속"), ("body", "39도 열 + 얼굴 통증"),
                ("body", "3~4일 계속"), ("body", "좋아지다 다시 악화")],
    note_pos=(664, 132), tag_txt="급성 부비동염 · 시간표",
)
s3 = m.blog_scene(
    "day23_v2_scene3_코피지혈.png",
    characters=[("adult_man", 470, 225), ("doctor", 550, 505)],
    note_lines=[("head", "코피 지혈"), ("body", "앉아서 앞으로 숙임"), ("body", "콧방울 10분 압박"),
                ("body", "입으로 숨쉬기"), ("body", "뒤로 젖히면 위험")],
    note_pos=(668, 145), tag_txt="비출혈 · 올바른 지혈",
)
s4 = m.blog_scene(
    "day23_v2_scene4_병원신호.png",
    characters=[("grandpa", 470, 220), ("doctor", 550, 505)],
    note_lines=[("head", "응급실로 갈 때"), ("body", "눈 주위 부종·시력 저하"), ("body", "이마가 붓고 아픔"),
                ("body", "고열 + 목 뻣뻣함"), ("body", "20분 넘는 코피")],
    note_pos=(666, 138), tag_txt="합병증 · 응급 신호",
)
c1 = m.blog_scene(
    "day23_v2_c1_비출혈단계.png",
    characters=[("adult_man", 470, 220), ("doctor", 552, 505)],
    note_lines=[("head", "지혈 단계"), ("body", "1 직접 압박 5~10분"), ("body", "2 국소 지혈제·소작"),
                ("body", "3 비강 패킹 2~3일"), ("body", "4 후방 패킹·색전술")],
    note_pos=(666, 138), tag_txt="비출혈 · 단계적 처치",
)
c2 = m.blog_scene(
    "day23_v2_c2_항생제기준.png",
    characters=[("adult_woman", 470, 218), ("doctor", 550, 505)],
    note_lines=[("head", "항생제 원칙"), ("body", "바이러스성엔 불필요"), ("body", "아목시-클라브 5~10일"),
                ("body", "3일 무반응이면 재평가"), ("body", "수축제 3일 제한")],
    note_pos=(668, 140), tag_txt="부비동염 · 항생제 적정",
)
print(s1, s2, s3, s4, c1, c2, sep="\n")
