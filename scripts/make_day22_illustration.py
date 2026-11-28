#!/usr/bin/env python3
"""Day 22(2026-11-29) 블로그 삽화 5장: 3D 병원 배경 + 종이인형 캐릭터 + 노란 메모지."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_paperdoll_illustration as m

m.IMG_DIR = Path(__file__).resolve().parents[1] / "content" / "2026-11-29-01" / "images_v2"

s1 = m.blog_scene(
    "day22_v2_scene1_이마주름.png",
    characters=[("adult_man", 475, 225), ("doctor", 550, 505)],
    note_lines=[("head", "이마에 주름이"), ("body", "잡히면 중추성"), ("body", "안 잡히면 말초성"),
                ("body", "거울 3분 확인"), ("body", "뇌졸중 먼저")],
    note_pos=(668, 145), tag_txt="구안와사 · 이마 주름 감별",
)
s2 = m.blog_scene(
    "day22_v2_scene2_72시간.png",
    characters=[("grandpa", 470, 225), ("doctor", 545, 505)],
    note_lines=[("head", "벨마비 골든타임"), ("body", "발생 72시간 안에"), ("body", "스테로이드 시작"),
                ("body", "늦으면 회복률 ↓"), ("body", "3일 이내가 최선")],
    note_pos=(672, 150), tag_txt="벨마비 · 치료 시간창",
)
s3 = m.blog_scene(
    "day22_v2_scene3_눈보호.png",
    characters=[("grandma", 455, 205), ("doctor", 545, 505)],
    note_lines=[("head", "눈이 안 감기면"), ("body", "각막이 상합니다"), ("body", "낮 인공눈물"),
                ("body", "밤 안연고 + 테이프"), ("body", "통증·충혈은 안과")],
    note_pos=(676, 140), tag_txt="안구 노출 · 각막 보호",
)
c1 = m.blog_scene(
    "day22_v2_c1_감별.png",
    characters=[("adult_woman", 470, 215), ("doctor", 550, 505)],
    note_lines=[("head", "말초성 안면마비"), ("body", "60~80%가 벨마비"), ("body", "람세이-헌트 감별"),
                ("body", "뇌간경색 예외"), ("body", "외전신경 확인")],
    note_pos=(670, 148), tag_txt="급성 안면마비 · 감별",
)
c2 = m.blog_scene(
    "day22_v2_c2_치료창.png",
    characters=[("grandma", 465, 220), ("doctor", 548, 505)],
    note_lines=[("head", "치료 원칙"), ("body", "72시간 내 스테로이드"), ("body", "항바이러스 단독 X"),
                ("body", "눈 보호 필수"), ("body", "3개월 미회복 재평가")],
    note_pos=(674, 145), tag_txt="벨마비 · 근거 요약",
)
print(s1, s2, s3, c1, c2, sep="\n")
