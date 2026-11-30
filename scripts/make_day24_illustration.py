#!/usr/bin/env python3
"""Day 24(2026-12-01) 블로그 삽화: 3D 병원 배경 + 종이인형 캐릭터 + 노란 메모지."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_paperdoll_illustration as m

m.IMG_DIR = Path(__file__).resolve().parents[1] / "content" / "2026-12-01-01" / "images_v2"
m.IMG_DIR.mkdir(parents=True, exist_ok=True)

s1 = m.blog_scene(
    "day24_v2_scene1_열측정.png",
    characters=[("adult_woman", 465, 245), ("boy", 330, 520)],
    note_lines=[("head", "아이 열 볼 때"), ("body", "체온 숫자보다 상태"), ("body", "눈 맞춤·목 가누기"),
                ("body", "물 마시고 소변 보기"), ("body", "울음에 힘이 있는지")],
    note_pos=(664, 140), tag_txt="소아 발열 · 관찰 우선",
)
s2 = m.blog_scene(
    "day24_v2_scene2_해열제용량.png",
    characters=[("adult_man", 470, 245), ("girl", 320, 520)],
    note_lines=[("head", "해열제 원칙"), ("body", "나이 아닌 몸무게 기준"), ("body", "아세트아미노펜 4~6시간"),
                ("body", "이부프로펜 6~8시간"), ("body", "먹인 시간 종이에 기록")],
    note_pos=(666, 132), tag_txt="해열제 · 용량과 간격",
)
s3 = m.blog_scene(
    "day24_v2_scene3_열성경련자세.png",
    characters=[("adult_woman", 465, 240), ("boy", 340, 520)],
    note_lines=[("head", "경련이 시작되면"), ("body", "시간부터 잼"), ("body", "옆으로 눕히기"),
                ("body", "입에 아무것도 넣지 않기"), ("body", "5분 넘으면 119")],
    note_pos=(666, 138), tag_txt="열성경련 · 5분 기준",
)
s4 = m.blog_scene(
    "day24_v2_scene4_응급신호.png",
    characters=[("grandma", 445, 240), ("girl", 325, 515)],
    note_lines=[("head", "바로 응급실"), ("body", "3개월 미만 38도"), ("body", "5분 넘는 경련"),
                ("body", "눌러도 안 사라지는 발진"), ("body", "6시간 소변 없음")],
    note_pos=(664, 136), tag_txt="응급 신호 · 재내원 기준",
)
c1 = m.blog_scene(
    "day24_v2_c1_열성경련분류.png",
    characters=[("doctor", 550, 505), ("boy", 350, 235)],
    note_lines=[("head", "열성경련 분류"), ("body", "단순형 전신성 15분 이내"), ("body", "복합형 국소성·15분 초과"),
                ("body", "24시간 내 2회 이상"), ("body", "3개월 미만은 전면 평가")],
    note_pos=(666, 138), tag_txt="발열 · 위험도 층화",
)
c2 = m.blog_scene(
    "day24_v2_c2_해열제병용.png",
    characters=[("doctor", 550, 505), ("adult_woman", 465, 225)],
    note_lines=[("head", "병용의 근거"), ("body", "단독보다 해열 지속"), ("body", "AAP 2011 일반 권장 안 함"),
                ("body", "용량·간격 각각 준수"), ("body", "하루 총량 한도 확인")],
    note_pos=(666, 140), tag_txt="해열제 · 병용 근거",
)
print(s1, s2, s3, s4, c1, c2, sep="\n")
