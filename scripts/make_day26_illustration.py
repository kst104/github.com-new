#!/usr/bin/env python3
"""Day 26(2026-12-03) 블로그 삽화: 3D 병원 배경 + 종이인형 캐릭터 + 노란 메모지."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_paperdoll_illustration as m

m.IMG_DIR = Path(__file__).resolve().parents[1] / "content" / "2026-12-03-01" / "images_v2"
m.IMG_DIR.mkdir(parents=True, exist_ok=True)

s1 = m.blog_scene(
    "day26_v2_scene1_현장.png",
    characters=[("adult_woman", 430, 300), ("doctor", 470, 700)],
    note_lines=[("head", "같은 '손이 시리다'"), ("body", "색이 변하는가"), ("body", "한쪽만인가"), ("body", "손끝이 헐었나"), ("body", "언제 처음 생겼나")],
    note_pos=(60, 132), tag_txt="수족냉증 · 레이노의 시작",
)
s2 = m.blog_scene(
    "day26_v2_scene2_삼단계.png",
    characters=[("adult_woman", 470, 300)],
    note_lines=[("head", "레이노 3단계"), ("body", "흰색 · 혈관 수축"), ("body", "파란색 · 산소 부족"), ("body", "붉은색 · 재관류"), ("body", "15~30분 안에 회복")],
    note_pos=(650, 140), tag_txt="추위 · 손끝 색 변화",
)
s3 = m.blog_scene(
    "day26_v2_scene3_감별표.png",
    characters=[("grandma", 440, 270), ("adult_man", 470, 700)],
    note_lines=[("head", "일차성 vs 이차성"), ("body", "30세 이후 첫 발현"), ("body", "한쪽만 심함"), ("body", "엄지 침범"), ("body", "손끝 궤양·경화")],
    note_pos=(620, 136), tag_txt="감별 · 네 가지 축",
)
s4 = m.blog_scene(
    "day26_v2_scene4_생활관리.png",
    characters=[("grandpa", 450, 300), ("adult_woman", 420, 690)],
    note_lines=[("head", "집에서 할 일"), ("body", "몸통부터 따뜻하게"), ("body", "장갑 두 겹·손난로"), ("body", "금연이 약보다 먼저"), ("body", "코막힘약 피하기")],
    note_pos=(650, 138), tag_txt="보온 · 금연 · 생활 관리",
)
c1 = m.blog_scene(
    "day26_v2_c1_모세혈관경.png",
    characters=[("doctor", 560, 470), ("adult_woman", 430, 730)],
    note_lines=[("head", "손톱주름 모세혈관경"), ("body", "거대 모세혈관"), ("body", "무혈관 구역"), ("body", "출혈·배열 불규칙"), ("body", "경화증 패턴")],
    note_pos=(640, 140), tag_txt="이차성 레이노 · 첫 관문",
)
c2 = m.blog_scene(
    "day26_v2_c2_급성허혈.png",
    characters=[("doctor", 560, 480), ("adult_man", 440, 720)],
    note_lines=[("head", "급성 말단 허혈"), ("body", "보온·거상, 문지르지 않기"), ("body", "즉시 헤파린"), ("body", "프로스타사이클린 주입"), ("body", "6시간이 조직 생존")],
    note_pos=(640, 140), tag_txt="응급 · 재관류가 먼저",
)
print(s1, s2, s3, s4, c1, c2, sep="\n")
