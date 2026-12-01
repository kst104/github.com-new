#!/usr/bin/env python3
"""Day 25(2026-12-02) 블로그 삽화: 3D 병원 배경 + 종이인형 캐릭터 + 노란 메모지."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_paperdoll_illustration as m

m.IMG_DIR = Path(__file__).resolve().parents[1] / "content" / "2026-12-02-01" / "images_v2"
m.IMG_DIR.mkdir(parents=True, exist_ok=True)

s1 = m.blog_scene(
    "day25_v2_scene1_심야흉통.png",
    characters=[("adult_man", 430, 300), ("adult_woman", 440, 690)],
    note_lines=[("head", "새벽 두 시, 같은 말"), ("body", "'체한 것 같다'"), ("body", "앉으면 낫는지"), ("body", "쉬면 낫는지"), ("body", "갑자기 최고조인지")],
    note_pos=(60, 132), tag_txt="심야 흉통 · 감별의 시작",
)
s2 = m.blog_scene(
    "day25_v2_scene2_역류.png",
    characters=[("adult_man", 470, 250)],
    note_lines=[("head", "역류성 식도염"), ("body", "식후·취침 시 작열감"), ("body", "앉으면 가라앉음"), ("body", "신물·마른기침 동반"), ("body", "수십 분~수 시간 기복")],
    note_pos=(650, 140), tag_txt="역류 · 자세로 변하는 통증",
)
s3 = m.blog_scene(
    "day25_v2_scene3_협심증.png",
    characters=[("grandpa", 460, 250)],
    note_lines=[("head", "협심증"), ("body", "5~15분 조이는 통증"), ("body", "왼팔·턱·어깨 방사"), ("body", "쉬면 완화"), ("body", "20분 넘으면 119")],
    note_pos=(650, 138), tag_txt="협심증 · 시간이 진단",
)
s4 = m.blog_scene(
    "day25_v2_scene4_응급신호.png",
    characters=[("grandma", 450, 250), ("adult_woman", 350, 645)],
    note_lines=[("head", "바로 119"), ("body", "20분 넘는 흉통"), ("body", "식은땀·호흡곤란"), ("body", "찢어지듯 등 통증"), ("body", "실신·팔맥박 차이")],
    note_pos=(660, 136), tag_txt="응급 신호 · 야간 흉통",
)
c1 = m.blog_scene(
    "day25_v2_c1_흉통감별.png",
    characters=[("doctor", 560, 505), ("adult_man", 430, 240)],
    note_lines=[("head", "흉통 감별의 축"), ("body", "어떻게 아픈가"), ("body", "언제·얼마나 갔나"), ("body", "무엇이 낫게 했나"), ("body", "역치가 달라졌나")],
    note_pos=(650, 138), tag_txt="야간 흉통 · 위험도 층화",
)
c2 = m.blog_scene(
    "day25_v2_c2_대동맥박리.png",
    characters=[("doctor", 560, 505), ("grandpa", 470, 225)],
    note_lines=[("head", "대동맥박리"), ("body", "찢어짐·최고조 시작"), ("body", "등 견갑골 사이로 이동"), ("body", "정상 심전도 31%"), ("body", "항혈전 전 CT 확인")],
    note_pos=(650, 140), tag_txt="급성 대동맥 증후군",
)
print(s1, s2, s3, s4, c1, c2, sep="\n")
