#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 26 (2026-12-03) 16:9 롱폼 3개 언어 대본 + 빌드.

- KO: 잘.의.정.바 (수족냉증과 레이노 현상)
- EN: MedFact Check (미국 현지화 — 911, 화씨)
- JA: 医療の真実チェック (일본 현지화 — 119, 爪郭毛細血管顕微鏡)

사용:
    python3 build_long26.py ko|en|ja
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from engine.paperdoll_long_16x9 import (  # noqa: E402
    render_longform, set_theme, write_srt, CLINIC_BG_4X3,
)

DAY = ROOT / "content" / "2026-12-03-01"
IMG = DAY / "images_v2"

# Typecast 보이스 (영·일 더빙용). 한국어는 voices.json 그대로 쓴다.
VOICE_EN = {
    "doctor": {"voice_id": "tc_67edd8ff659e800a322a5877", "voice_name": "Doug", "model": "ssfm-v31",
               "language": "eng", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.06},
    "adult_man": {"voice_id": "tc_672c5f5ce59fac2a48faeaee", "voice_name": "Dylan", "model": "ssfm-v31",
                  "language": "eng", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.06},
    "adult_woman": {"voice_id": "tc_6763aa9308bfb62a22f42f3d", "voice_name": "Paige", "model": "ssfm-v31",
                    "language": "eng", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.06},
}
VOICE_JA = {
    "doctor": {"voice_id": "tc_62a8974c6fe31dc29ac53b0d", "voice_name": "Kenta Yoshida", "model": "ssfm-v31",
               "language": "jpn", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.05},
    "adult_man": {"voice_id": "tc_62baac31e1c614d37b9160e3", "voice_name": "Ryouta Takahashi", "model": "ssfm-v31",
                  "language": "jpn", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.05},
    "adult_woman": {"voice_id": "tc_62b17ef6695ad26f7fb8e7f3", "voice_name": "Haruna Suzuki", "model": "ssfm-v31",
                    "language": "jpn", "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": 1.05},
}

DOCTOR = [{"name": "doctor", "height": 600, "cx": 1230}]
DOCTOR_MEMO = [{"name": "doctor", "height": 600, "cx": 1420}]
WOMAN_DOCTOR = [{"name": "adult_woman", "height": 560, "cx": 470},
                {"name": "doctor", "height": 625, "cx": 1300}]
MAN_DOCTOR = [{"name": "adult_man", "height": 585, "cx": 470},
              {"name": "doctor", "height": 625, "cx": 1300}]
WOMAN = [{"name": "adult_woman", "height": 620, "cx": 960}]
MAN = [{"name": "adult_man", "height": 630, "cx": 960}]

ILLUST_CARD = (410, 176, 1510, 898)


def beat(speaker, chapter, caption, text, cast=None, **kw):
    d = {"speaker": speaker, "chapter": chapter, "caption": caption, "text": text,
         "cast": cast if cast is not None else DOCTOR}
    d.update(kw)
    return d


# ------------------------------------------------------------------ 한국어
KO = [
    beat("adult_woman", "오늘의 질문", "장갑을 벗었더니 손가락 세 개가 하얗게",
         "장갑을 벗고 버스 정류장에서 오 분쯤 기다렸어요. 그런데 손이 시린 게 아니라 "
         "손가락 세 개가 하얗게 변했다가 파래지더라고요. 처음 있는 일이라 무서워서 왔습니다.", WOMAN),
    beat("doctor", "바로 답합니다", "색이 변했다면 체질이 아니라 혈관 반응",
         "그건 단순한 수족냉증이 아닐 수 있습니다. 손가락 색이 흰색, 파란색, 붉은색으로 "
         "변하는 발작이 있으면 레이노 현상이라고 부릅니다."),
    beat("doctor", "1. 수족냉증이라는 말", "체질·빈혈·갑상선 — 색은 변하지 않는다",
         "수족냉증은 진단명이 아니라 증상 이름입니다. 체지방이 적거나 혈압이 낮은 체질, 빈혈, "
         "갑상선 기능 저하증이 대표적입니다. 이런 경우에는 손발이 차갑게 느껴질 뿐 색이 변하지는 않습니다.",
         DOCTOR_MEMO,
         memo=["수족냉증은 진단명이 아니다", "체질·빈혈·갑상선 저하", "추위에 예민한 교감신경",
               "색이 변하면 레이노 현상"]),
    beat("doctor", "2. 응급실의 두 사람", "같은 말, 갈린 것은 색 변화와 손끝 상태",
         "지난주 응급실에 두 사람이 왔습니다. 둘 다 손이 시리다고 했지만, 갈린 것은 색 변화의 양상과 "
         "손끝의 상태였습니다.", [], illust=str(IMG / "day26_v2_scene1_현장.png"), illust_box=ILLUST_CARD),
    beat("doctor", "2. 응급실의 두 사람", "서른여섯 살 — 검사 정상, 일차성 레이노",
         "서른여섯 살 여성은 손톱주름 모세혈관경도 정상, 항핵항체도 음성이었습니다. 일차성 레이노로 "
         "진단하고 보온 수칙과 필요할 때 쓰는 약을 처방했습니다.", WOMAN_DOCTOR),
    beat("adult_man", "2. 응급실의 두 사람", "마흔다섯 살, 하루 한 갑 반 — 손끝이 검게",
         "저는 담배를 하루 한 갑 반 피우고, 삼 년 전부터 겨울만 되면 손끝이 하얗게 변하고 저렸어요. "
         "이번에는 둘째 손가락 끝이 헐어서 검게 변했습니다.", MAN_DOCTOR),
    beat("doctor", "2. 응급실의 두 사람", "모세혈관 확장·소실, 항핵항체 양성 — 이차성",
         "모세혈관경에서 확장된 모세혈관과 사라진 구역이 보였고, 항핵항체가 양성이었습니다. "
         "류마티스내과로 의뢰해 전신경화증을 평가하게 했습니다.", MAN_DOCTOR),
    beat("doctor", "3. 레이노의 세 단계", "흰색 → 파란색 → 붉은색, 15~30분에 풀림",
         "레이노 발작은 흰색, 파란색, 붉은색 세 단계를 거칩니다. 보통 십오 분에서 삼십 분 안에 원래대로 돌아옵니다.",
         [], illust=str(IMG / "day26_v2_scene2_삼단계.png"), illust_box=ILLUST_CARD),
    beat("doctor", "3. 레이노의 세 단계", "1단계 흰색 — 저리고 감각이 없다",
         "첫 단계는 흰색입니다. 혈관이 조여 피가 거의 통하지 않아 손가락이 밀랍처럼 하얗게 되고 감각이 둔해집니다. "
         "이어 파란색 단계에서는 남은 피에서 산소가 빠져나가 파랗게 보이고 통증이 시작됩니다."),
    beat("doctor", "3. 레이노의 세 단계", "3단계 붉은색 — 가장 화끈거린다",
         "혈관이 다시 열리면 피가 몰려 들어와 붉게 붓고, 이때가 가장 아프고 화끈거립니다. "
         "세 단계가 항상 다 나타나는 것은 아니라는 점이 중요합니다."),
    beat("doctor", "3. 레이노의 세 단계", "추위·스트레스로 시작해 몇십 분 안에 풀리면 레이노",
         "흰색만, 또는 파란색만 나타나는 경우도 많습니다. 그래서 세 색이 다 변해야 레이노라고 생각하면 놓칩니다. "
         "추위나 스트레스로 손가락 끝에서 시작해 몇 분에서 몇십 분 안에 풀리는 색 변화가 있으면 레이노로 봅니다."),
    beat("doctor", "4. 일차성과 이차성", "나이·좌우·엄지·손끝, 네 가지가 가른다",
         "그럼 이것이 단순한 체질인지, 다른 병의 신호인지 어떻게 가릴까요. "
         "전체 레이노 환자의 팔십에서 구십 퍼센트는 일차성이라 큰 걱정을 할 필요가 없습니다.",
         [], illust=str(IMG / "day26_v2_scene3_감별표.png"), illust_box=ILLUST_CARD),
    beat("doctor", "4. 일차성과 이차성", "30세 이후·한쪽만·엄지·손끝 궤양이면 의심",
         "문제는 나머지 십에서 이십 퍼센트를 골라내는 일입니다. 첫 발병 나이, 좌우 차이, 엄지손가락, "
         "손끝 손상. 서른 살 이후에 처음 생겼거나, 한쪽만 심하거나, 엄지까지 하얗게 변하면 "
         "일차성으로 넘기면 안 됩니다.", DOCTOR_MEMO,
         memo=["갈리는 네 가지", "30세 이후 첫 발병", "한쪽 손만 심함", "엄지손가락 침범", "손끝 궤양·반흔"]),
    beat("doctor", "4. 일차성과 이차성", "결합조직질환·혈관폐색·혈액·약물 네 갈래",
         "이차성 레이노의 원인은 네 갈래입니다. 전신경화증 같은 결합조직질환, 버거병이나 동맥경화 같은 혈관 폐색, "
         "한랭글로불린혈증처럼 피가 진해지는 혈액 질환, 그리고 베타차단제나 슈도에페드린 같은 약물입니다."),
    beat("adult_woman", "5. 병원에 가야 할 때", "그럼 저는 어떤 검사를 받나요?",
         "그럼 저 같은 경우는 병원에서 어떤 검사를 받아야 하나요?", WOMAN),
    beat("doctor", "5. 병원에 가야 할 때", "30세 이후·한쪽·손끝 궤양·피부 경화",
         "서른 살 이후에 처음 생겼거나, 한쪽만 심하거나, 손끝이 헐었거나, 손가락 피부가 두꺼워지고 굳는 느낌이 "
         "있으면 진료를 받으십시오. 관절통이나 입마름, 삼킴 곤란이 함께 있어도 마찬가지입니다."),
    beat("doctor", "5. 응급 신호", "갑자기 시커멓게, 감각 없음 — 즉시 응급실",
         "응급은 따로 있습니다. 손끝이 갑자기 시커멓게 변하고 통증이 심해지며 감각이 없어지는 경우입니다. "
         "급성 허혈이고, 몇 시간 안에 혈류를 되살리지 못하면 손가락을 잃을 수 있습니다.",
         [], illust=str(IMG / "day26_v2_c2_급성허혈.png"), illust_box=ILLUST_CARD),
    beat("doctor", "5. 응급 신호", "문지르지 말고 40도 이하 따뜻한 물",
         "이때는 손을 따뜻하게 하되 세게 문질러 대지 마십시오. 문지르면 손상된 조직이 더 망가집니다. "
         "사십 도 이하의 따뜻한 물에 담그고 바로 응급실로 가십시오."),
    beat("doctor", "6. 집에서 하는 관리", "손만 데우지 말고 몸통을 데우십시오",
         "일차성이라면 생활 관리만으로 발작의 빈도와 강도를 크게 줄일 수 있습니다. 핵심은 손끝 온도를 "
         "갑자기 떨어뜨리지 않는 것입니다. 몸통을 따뜻하게 하고, 장갑은 두 겹으로 끼고, 냉동식품을 꺼낼 때도 "
         "장갑을 끼십시오. 금연은 약보다 먼저입니다.",
         [], illust=str(IMG / "day26_v2_scene4_생활관리.png"), illust_box=ILLUST_CARD),
    beat("doctor", "6. 집에서 하는 관리", "감기약의 슈도에페드린을 확인하십시오",
         "카페인과 코막힘약도 줄이십시오. 감기약을 고를 때는 슈도에페드린이 들어 있는지 확인하고, "
         "약사에게 손발이 시린 증상이 있다고 말하십시오. 스트레스 관리도 치료의 일부입니다."),
    beat("doctor", "7. 병원에서 보는 것", "손톱주름 모세혈관경 — 첫 검사",
         "병원에서는 먼저 증상의 양상을 묻고, 손톱주름 모세혈관을 확대해 봅니다. 비용이 적게 들고 즉시 결과를 "
         "볼 수 있어 감별의 출발점이 됩니다. 혈액검사로 항핵항체와 전신경화증 특이 항체를 확인합니다.",
         [], illust=str(IMG / "day26_v2_c1_모세혈관경.png"), illust_box=ILLUST_CARD),
    beat("doctor", "7. 병원에서 보는 것", "일차성은 생활관리, 이차성은 원인 치료",
         "일차성은 생활 관리로 충분한 경우가 많고, 발작이 잦아 일상이 불편하면 니페디핀 같은 칼슘통로차단제를 "
         "씁니다. 이차성은 원인 질환의 치료가 우선이고, 손끝 궤양이 있으면 혈관확장제를 더합니다."),
    beat("doctor", "정리", "색이 변하는지, 나이·좌우·엄지·손끝",
         "정리합니다. 손이 시릴 때 색이 변하는지 보십시오. 변한다면 나이, 좌우 차이, 엄지손가락, 손끝 상처 "
         "네 가지를 확인하십시오. 하나라도 걸리면 류마티스내과나 혈관외과에서 진료를 받으십시오."),
    beat("doctor", "다음 편", "다음 편 — 아침에 손이 붓고 뻣뻣할 때",
         "수족냉증은 대개 병이 아닙니다. 하지만 손끝 색이 변한다면 몸이 보내는 다른 신호일 수 있습니다. "
         "다음 편에서는 아침에 손이 붓고 뻣뻣할 때, 류마티스 관절염과 손목터널증후군을 어떻게 구분하는지 "
         "말씀드리겠습니다."),
]

# ------------------------------------------------------------------ 영어 (미국)
EN = [
    beat("adult_woman", "The question", "Three fingers turned white on the way to work",
         "I took my gloves off at the bus stop and waited about five minutes. My hands did not just feel cold. "
         "Three fingers turned white, then blue. It has never happened before, so I came in.", WOMAN),
    beat("doctor", "The answer", "Color change is a blood vessel response",
         "That is probably not just cold hands. When fingers turn white, then blue, then red in attacks, "
         "we call it Raynaud's phenomenon."),
    beat("doctor", "1. \"Cold hands\" is a symptom", "Low body fat, anemia, thyroid — no color change",
         "Cold hands is a symptom, not a diagnosis. Low body fat, low blood pressure, anemia and an underactive "
         "thyroid can all make hands feel cold, but the color does not change.", DOCTOR_MEMO,
         memo=["Cold hands is not a diagnosis", "Body type, anemia, thyroid", "A sensitive sympathetic response",
               "Color change means Raynaud's"]),
    beat("doctor", "2. Two patients, one phrase", "What differed was color and the fingertips",
         "Two people came to the emergency department last week. Both said my hands feel cold. What differed was "
         "the pattern of color change and the state of the fingertips.",
         [], illust=str(IMG / "day26_v2_scene1_현장.png"), illust_box=ILLUST_CARD),
    beat("doctor", "2. Two patients, one phrase", "Age 36 — normal tests, primary Raynaud's",
         "The 36-year-old woman had a normal nailfold capillaroscopy and a negative ANA. We diagnosed primary "
         "Raynaud's and gave her warming measures plus a medication for frequent attacks.", WOMAN_DOCTOR),
    beat("adult_man", "2. Two patients, one phrase", "Age 45, 1.5 packs a day — a black fingertip",
         "I smoke a pack and a half a day. For three years my fingertips went white and numb every winter. "
         "This time the tip of my index finger ulcerated and turned black.", MAN_DOCTOR),
    beat("doctor", "2. Two patients, one phrase", "Dilated and dropout capillaries, positive ANA",
         "His capillaroscopy showed dilated capillaries and dropout areas, and his ANA was positive. We referred "
         "him to rheumatology for a systemic sclerosis evaluation.", MAN_DOCTOR),
    beat("doctor", "3. The three phases", "White, then blue, then red — 15 to 30 minutes",
         "A Raynaud's attack goes through white, blue and red. It usually resolves within fifteen to thirty minutes.",
         [], illust=str(IMG / "day26_v2_scene2_삼단계.png"), illust_box=ILLUST_CARD),
    beat("doctor", "3. The three phases", "Phase one, white — numb, no feeling",
         "First the finger turns white. The artery clamps down, almost no blood gets through, the finger looks "
         "like wax and feels numb. Then it turns blue as oxygen leaves the trapped blood, and pain begins."),
    beat("doctor", "3. The three phases", "Phase three, red — the burning part",
         "When the vessels reopen, blood floods back in, the finger swells and turns red, and that is the most "
         "painful, burning part. Not every attack shows all three colors."),
    beat("doctor", "3. The three phases", "Cold or stress, fingertips, minutes to resolve",
         "Many people only turn white, or only blue. So do not wait for all three. Color change triggered by cold "
         "or stress, starting at the fingertips, resolving within minutes to tens of minutes, is Raynaud's."),
    beat("doctor", "4. Primary or secondary", "Age, one side, thumb, fingertips",
         "So how do we tell a sensitive body from another disease? Eighty to ninety percent of Raynaud's is primary, "
         "so most people do not need to worry. The job is finding the other ten to twenty percent.",
         [], illust=str(IMG / "day26_v2_scene3_감별표.png"), illust_box=ILLUST_CARD),
    beat("doctor", "4. Primary or secondary", "After 30, one hand, thumb, fingertip ulcers",
         "Four things separate them: age at onset, one side versus both, the thumb, and fingertip damage. If it "
         "started after age thirty, if one hand is much worse, or if the thumb turns white too, do not call it "
         "primary.", DOCTOR_MEMO,
         memo=["Four things to check", "First symptoms after 30", "One hand worse than the other",
               "Thumb involved", "Fingertip ulcers or scars"]),
    beat("doctor", "4. Primary or secondary", "Connective tissue, vessels, blood, drugs",
         "Secondary causes fall into four groups. Connective tissue disease such as scleroderma. Vascular "
         "occlusion such as Buerger's disease or atherosclerosis. Blood disorders such as cryoglobulinemia. "
         "And drugs such as beta blockers or pseudoephedrine."),
    beat("adult_woman", "5. When to see a doctor", "So what tests do I need?",
         "So what should I do? Do I need tests?", WOMAN),
    beat("doctor", "5. When to see a doctor", "After 30, one hand, ulcers, tight skin",
         "See a doctor if it started after thirty, if one hand is much worse, if a fingertip ulcerated, or if the "
         "skin of your fingers is thickening and tight. Joint pain, a dry mouth or trouble swallowing matter too."),
    beat("doctor", "5. Emergency signs", "Sudden black fingertip — the ER now",
         "The emergency is different. A fingertip that suddenly turns black, with severe pain and no feeling, is "
         "acute ischemia. If blood flow is not restored within hours, you can lose the finger.",
         [], illust=str(IMG / "day26_v2_c2_급성허혈.png"), illust_box=ILLUST_CARD),
    beat("doctor", "5. Emergency signs", "Keep it warm, do not rub, call 911",
         "Keep the hand warm, but do not rub it. Rubbing damages the tissue further. Soak it in warm water under "
         "104 degrees Fahrenheit and get to an emergency department. If you cannot get there safely, call 911."),
    beat("doctor", "6. Care at home", "Warm your body, not just your hands",
         "For primary Raynaud's, lifestyle changes alone cut attacks a lot. Warm your core, wear two layers of "
         "gloves, and wear gloves when you take food out of the freezer. Quitting smoking matters more than any pill.",
         [], illust=str(IMG / "day26_v2_scene4_생활관리.png"), illust_box=ILLUST_CARD),
    beat("doctor", "6. Care at home", "Check cold medicine for pseudoephedrine",
         "Cut back on caffeine and decongestants. Check cold medicines for pseudoephedrine and tell the pharmacist "
         "that your hands turn color in the cold. Managing stress is part of treatment too."),
    beat("doctor", "7. What the clinic does", "Nailfold capillaroscopy — the first test",
         "In clinic we ask about the pattern, then look at the nailfold capillaries under a magnifier. It is cheap, "
         "gives an answer immediately, and is where the workup starts. Blood tests check ANA and scleroderma antibodies.",
         [], illust=str(IMG / "day26_v2_c1_모세혈관경.png"), illust_box=ILLUST_CARD),
    beat("doctor", "7. What the clinic does", "Primary: lifestyle, secondary: treat the cause",
         "Primary cases often need only lifestyle care. Frequent attacks get a calcium channel blocker such as "
         "nifedipine. Secondary cases are treated by addressing the cause, and fingertip ulcers get vasodilators."),
    beat("doctor", "Summary", "Watch the color, then check four things",
         "To sum up. Watch whether the color changes. If it does, check age at onset, one side versus both, the thumb "
         "and fingertip sores. If any of those fits, see a rheumatologist or a vascular specialist."),
    beat("doctor", "Next episode", "Next — swollen, stiff hands in the morning",
         "Most cold hands are not a disease. But if the color changes, it can be your body sending another signal. "
         "Next time, how to tell rheumatoid arthritis from carpal tunnel syndrome when your hands are swollen and "
         "stiff in the morning."),
]

# ------------------------------------------------------------------ 일본어
JA = [
    beat("adult_woman", "今日の質問", "手袋を外したら指三本が白くなった",
         "バス停で手袋を外して五分ほど待ちました。冷たいだけではなくて、指三本が白くなって、それから青くなったんです。"
         "初めてのことで怖くて来ました。", WOMAN),
    beat("doctor", "すぐに答えます", "色が変わるなら冷え性ではなく血管の反応",
         "それは単なる冷え性ではないかもしれません。指が白、青、赤と変わる発作があれば、レイノー現象と呼びます。"),
    beat("doctor", "1. 冷え性という言葉", "体質・貧血・甲状腺 — 色は変わらない",
         "手足の冷えは診断名ではなく症状の名前です。体脂肪が少ない、血圧が低い、貧血、甲状腺機能低下症などで"
         "冷たく感じますが、色は変わりません。", DOCTOR_MEMO,
         memo=["冷え性は診断名ではない", "体質・貧血・甲状腺", "寒さに敏感な交感神経", "色が変わるならレイノー"]),
    beat("doctor", "2. 救急外来の二人", "同じ言葉、違ったのは色と指先",
         "先週、救急外来に二人が来ました。どちらも手が冷たいと言いましたが、違ったのは色の変化と指先の状態でした。",
         [], illust=str(IMG / "day26_v2_scene1_현장.png"), illust_box=ILLUST_CARD),
    beat("doctor", "2. 救急外来の二人", "三十六歳 — 検査正常、原発性レイノー",
         "三十六歳の女性は爪郭毛細血管顕微鏡も正常、抗核抗体も陰性でした。原発性レイノー現象と診断し、"
         "保温の指導と発作が多いときの薬を処方しました。", WOMAN_DOCTOR),
    beat("adult_man", "2. 救急外来の二人", "四十五歳・一日一箱半 — 指先が黒く",
         "一日一箱半たばこを吸っています。三年前から冬になると指先が白くなってしびれます。"
         "今回は人差し指の先が潰れて黒くなりました。", MAN_DOCTOR),
    beat("doctor", "2. 救急外来の二人", "毛細血管の拡張と消失、抗核抗体陽性",
         "毛細血管の拡張と、血管が消えた区域が見られ、抗核抗体も陽性でした。リウマチ科に紹介し、"
         "全身性強皮症の評価を受けてもらいました。", MAN_DOCTOR),
    beat("doctor", "3. 三つの段階", "白 → 青 → 赤、十五〜三十分で戻る",
         "レイノー発作は白、青、赤の三段階をたどります。ふつう十五分から三十分で元に戻ります。",
         [], illust=str(IMG / "day26_v2_scene2_삼단계.png"), illust_box=ILLUST_CARD),
    beat("doctor", "3. 三つの段階", "第一段階は白 — しびれて感覚がない",
         "最初は白です。血管が締まって血がほとんど通らず、指がろうのように白くなって感覚が鈍くなります。"
         "続いて青くなり、閉じ込められた血から酸素が抜けて、痛みが出ます。"),
    beat("doctor", "3. 三つの段階", "第三段階は赤 — 一番熱く痛む",
         "血管が開くと血が一気に戻り、赤く腫れて、ここが一番痛く熱く感じます。"
         "三つの色がいつも全部出るわけではありません。"),
    beat("doctor", "3. 三つの段階", "寒さ・緊張、指先から、数十分で戻る",
         "白だけ、青だけということも多いです。三色そろわないとレイノーではない、と考えないでください。"
         "寒さや緊張で指先から始まり、数分から数十分で戻る色の変化がレイノー現象です。"),
    beat("doctor", "4. 原発性と続発性", "年齢・片側・親指・指先の四つ",
         "では、体質なのか別の病気のサインなのか、どう見分けるか。レイノー現象の八〜九割は原発性で、"
         "心配はいりません。問題は残りの一〜二割を見つけることです。",
         [], illust=str(IMG / "day26_v2_scene3_감별표.png"), illust_box=ILLUST_CARD),
    beat("doctor", "4. 原発性と続発性", "三十歳以降・片側だけ・親指・指先の潰瘍",
         "発症年齢、左右差、親指、指先の傷。三十歳以降に始まった、片側だけ強い、親指まで白くなる、"
         "このいずれかがあれば原発性として済ませてはいけません。", DOCTOR_MEMO,
         memo=["見分ける四つ", "三十歳以降の発症", "片側だけ強い", "親指も白くなる", "指先の潰瘍・瘢痕"]),
    beat("doctor", "4. 原発性と続発性", "膠原病・血管閉塞・血液・薬剤の四つ",
         "続発性の原因は四つに分かれます。全身性強皮症などの膠原病、バージャー病や動脈硬化などの血管閉塞、"
         "クリオグロブリン血症などの血液疾患、そしてベータ遮断薬やプソイドエフェドリンなどの薬剤です。"),
    beat("adult_woman", "5. 受診の目安", "私はどんな検査を受けるんですか",
         "では、私は病院でどんな検査を受ければいいんでしょうか。", WOMAN),
    beat("doctor", "5. 受診の目安", "三十歳以降・片側・潰瘍・皮膚の硬化",
         "三十歳以降に始まった、片側だけ強い、指先が潰れた、指の皮膚が厚く硬くなってきた。"
         "このいずれかがあれば受診してください。関節痛や口の渇き、飲み込みにくさがあっても同じです。"),
    beat("doctor", "5. 救急のサイン", "急に黒くなり感覚がない — すぐ救急へ",
         "緊急は別です。指先が急に黒くなり、痛みが強くなって感覚がなくなる場合です。急性の虚血で、"
         "数時間以内に血流を戻せないと指を失うことがあります。",
         [], illust=str(IMG / "day26_v2_c2_급성허혈.png"), illust_box=ILLUST_CARD),
    beat("doctor", "5. 救急のサイン", "こすらず、四十度以下のぬるま湯",
         "手は温めますが、強くこすらないでください。こすると損傷した組織がさらに傷みます。"
         "四十度以下のぬるま湯につけて、すぐ救急外来へ。日本では一一九番です。"),
    beat("doctor", "6. 家でのケア", "手だけでなく体を温める",
         "原発性なら、生活の工夫だけで発作の回数と強さを大きく減らせます。体を温める、手袋は二重に、"
         "冷凍食品を出すときも手袋、そして禁煙です。禁煙は薬より優先します。",
         [], illust=str(IMG / "day26_v2_scene4_생활관리.png"), illust_box=ILLUST_CARD),
    beat("doctor", "6. 家でのケア", "風邪薬のプソイドエフェドリンを確認",
         "カフェインと鼻づまりの薬も控えめに。風邪薬はプソイドエフェドリンが入っていないか確認し、"
         "手足の色が変わることを薬剤師に伝えてください。ストレス管理も治療の一部です。"),
    beat("doctor", "7. 病院で見ること", "爪郭毛細血管顕微鏡 — 最初の検査",
         "診察では症状の経過を聞き、爪の根元の毛細血管を拡大して見ます。費用が少なく、その場で結果が分かる、"
         "鑑別の出発点です。血液検査で抗核抗体と強皮症特異抗体を調べます。",
         [], illust=str(IMG / "day26_v2_c1_모세혈관경.png"), illust_box=ILLUST_CARD),
    beat("doctor", "7. 病院で見ること", "原発性は生活指導、続発性は原因の治療",
         "原発性は生活指導で足りることが多く、発作が頻繁ならニフェジピンなどのカルシウム拮抗薬を使います。"
         "続発性は原因の治療が優先で、指先の潰瘍には血管拡張薬を追加します。"),
    beat("doctor", "まとめ", "色が変わるか、年齢・左右・親指・指先",
         "まとめます。手が冷たいとき、色が変わるかどうかを見てください。変わるなら、発症年齢、左右差、"
         "親指、指先の傷の四つを確認してください。"),
    beat("doctor", "次回", "次回 — 朝に手が腫れてこわばるとき",
         "冷え性のほとんどは病気ではありません。ただ、指先の色が変わるなら、体からの別のサインかもしれません。"
         "次回は、朝に手が腫れてこわばるとき、関節リウマチと手根管症候群をどう見分けるかをお話しします。"),
]

# ------------------------------------------------------------------ 모션 인포그래픽
# 12-03: 정지 삽화 대신 대사 타이밍에 맞춰 점등되는 애니메이션 카드를 넣는다.
FULL_BOX = (330, 250, 1590, 890)      # 캐릭터 없는 비트: 화면 중앙
LEFT_BOX = (110, 250, 1010, 890)      # 의사가 오른쪽에 서는 비트: 왼쪽 절반
CMP_BOX = (250, 250, 1670, 890)

GRAPHIC_DATA = {
    "ko": {
        "raynaud3": {
            "title": "레이노 3단계 색 변화",
            "sub": "혈관 수축 → 산소 부족 → 재관류",
            "stages": [("1단계", "흰색", "혈관이 조여 피가 멈춤"),
                       ("2단계", "파란색", "산소가 빠져나감"),
                       ("3단계", "붉은색", "피가 다시 몰려옴")],
            "timer": "15~30분 안에 회복",
        },
        "compare": {
            "title": "일차성 vs 이차성 — 네 가지로 가른다",
            "left_head": "일차성 · 80~90%", "right_head": "이차성 · 10~20%",
            "rows": [("첫 발병 나이", "30세 이전", "30세 이후"),
                     ("좌우 차이", "양손 비슷", "한쪽만 심함"),
                     ("엄지손가락", "거의 침범 없음", "엄지까지 하얗게"),
                     ("손끝", "정상", "궤양·반흔")],
            "foot": "하나라도 해당하면 류마티스내과·혈관외과",
        },
        "checklist": {
            "title": "응급 신호", "badge": "즉시 응급실",
            "items": ["손끝이 갑자기 시커멓게", "통증이 점점 심해짐", "손끝 감각이 없어짐"],
            "do": "40도 이하 따뜻한 물", "dont": "세게 문지르지 않기",
        },
    },
    "en": {
        "raynaud3": {
            "title": "The three phases",
            "sub": "Vessel spasm → no oxygen → blood returns",
            "stages": [("Phase 1", "White", "Artery clamps down"),
                       ("Phase 2", "Blue", "Oxygen runs out"),
                       ("Phase 3", "Red", "Blood floods back")],
            "timer": "Resolves in 15–30 minutes",
        },
        "compare": {
            "title": "Primary vs secondary — four questions",
            "left_head": "Primary · 80–90%", "right_head": "Secondary · 10–20%",
            "rows": [("Age at onset", "Before 30", "After 30"),
                     ("Sides", "Both hands alike", "One much worse"),
                     ("Thumb", "Rarely involved", "Turns white too"),
                     ("Fingertips", "Normal", "Ulcers · scars")],
            "foot": "Any one → rheumatology or vascular clinic",
        },
        "checklist": {
            "title": "Emergency signs", "badge": "ER now",
            "items": ["Fingertip suddenly turns black", "Pain getting worse",
                      "No feeling in the fingertip"],
            "do": "Warm water under 104°F", "dont": "Do not rub it hard",
        },
    },
    "ja": {
        "raynaud3": {
            "title": "レイノーの三段階",
            "sub": "血管収縮 → 酸素不足 → 血流再開",
            "stages": [("第一段階", "白", "血管が締まり血流停止"),
                       ("第二段階", "青", "酸素が抜ける"),
                       ("第三段階", "赤", "血が戻る")],
            "timer": "15〜30分で回復",
        },
        "compare": {
            "title": "原発性 vs 続発性 — 四つの質問",
            "left_head": "原発性 · 80〜90%", "right_head": "続発性 · 10〜20%",
            "rows": [("発症年齢", "30歳未満", "30歳以降"),
                     ("左右差", "両手とも同じ", "片側だけ強い"),
                     ("親指", "ほとんどない", "親指も白くなる"),
                     ("指先", "正常", "潰瘍・瘢痕")],
            "foot": "一つでもあればリウマチ科・血管外科へ",
        },
        "checklist": {
            "title": "救急のサイン", "badge": "すぐ救急へ",
            "items": ["指先が急に黒くなる", "痛みが強くなる", "感覚がなくなる"],
            "do": "40度以下のぬるま湯", "dont": "強くこすらない",
        },
    },
}

# 비트 번호(1부터) → (그래픽 종류, 강조 단계, 박스)
GRAPHIC_PLAN = {
    8: ("raynaud3", None, FULL_BOX),
    9: ("raynaud3", 0, LEFT_BOX),
    10: ("raynaud3", 2, LEFT_BOX),
    12: ("compare", None, CMP_BOX),
    17: ("checklist", None, FULL_BOX),
    18: ("checklist", None, LEFT_BOX),
}


def attach_graphics(lang: str, beats: list[dict]) -> None:
    """애니메이션 인포그래픽 정의를 해당 비트에 붙인다(정지 삽화는 걷어낸다)."""
    data = GRAPHIC_DATA[lang]
    for idx, (kind, focus, box) in GRAPHIC_PLAN.items():
        beats[idx - 1].pop("illust", None)
        beats[idx - 1]["graphic"] = {"type": kind, "focus": focus, "box": box,
                                     "data": data[kind]}


CONFIG = {
    "ko": {
        "beats": KO,
        "voices": None,
        "theme": {"brand": "잘.의.정.바", "title": "잘못된 의료 정보 바로잡기",
                  "footer": "잘.의.정.바 · 자세한 칼럼은 댓글 참조", "subscribe": "구독·알림·좋아요는 힘이 됩니다"},
        "keyword": "수족냉증 · 레이노 현상",
        "out": DAY / "video" / "2026-12-03_잘의정바_레이노_16x9_롱폼.mp4",
    },
    "en": {
        "beats": EN,
        "voices": VOICE_EN,
        "theme": {"brand": "MedFact Check", "title": "Medical Fact Check",
                  "footer": "MedFact Check · Full column linked in the comments",
                  "subscribe": "Subscribe for evidence-checked medicine"},
        "keyword": "Raynaud's phenomenon",
        "out": DAY / "video" / "2026-12-03_MedFactCheck_Raynaud_16x9.mp4",
    },
    "ja": {
        "beats": JA,
        "voices": VOICE_JA,
        "theme": {"brand": "医療の真実チェック", "title": "医療の真実チェック",
                  "footer": "医療の真実チェック · 詳しいコラムはコメント欄",
                  "subscribe": "チャンネル登録と高評価をお願いします"},
        "keyword": "レイノー現象",
        "out": DAY / "video" / "2026-12-03_医療の真実チェック_レイノー_16x9.mp4",
    },
}



def _localize_illust(lang: str, beats: list[dict]) -> None:
    """영/일 영상은 삽화의 한국어 메모지를 현지어로 바꾼 파일을 쓴다."""
    if lang == "ko":
        return
    for b in beats:
        if b.get("illust"):
            p = Path(b["illust"])
            alt = p.parent / "localized" / f"{p.stem}_{lang}.png"
            if alt.exists():
                b["illust"] = str(alt)


def _voices_for(lang):
    return CONFIG[lang]["voices"]


def prepare(lang: str) -> dict:
    """TTS(캐시) → 타임라인 → 보이스 트랙. plan_{lang}.json 저장."""
    from engine.paperdoll_long_16x9 import synthesize, build_audio
    from engine.paperdoll_video_engine import load_voice_config

    cfg = CONFIG[lang]
    beats = [dict(b) for b in cfg["beats"]]
    _localize_illust(lang, beats)
    attach_graphics(lang, beats)
    voices = load_voice_config()
    if cfg["voices"]:
        for b in beats:
            b["voice_cfg"] = cfg["voices"][b["speaker"]]
    temp = DAY / "video" / f"tts_{lang}"
    temp.mkdir(parents=True, exist_ok=True)

    # 이미 합성된 비트는 건너뛰고 나머지만 부른다
    pending = []
    for i, b in enumerate(beats, 1):
        wav = temp / f"beat_{i:02d}.wav"
        if not wav.exists() or wav.stat().st_size < 2000:
            pending.append((i, b))
    if pending:
        for k, (i, b) in enumerate(pending, 1):
            from engine.paperdoll_video_engine import typecast_tts, probe_duration, audio_envelope
            cfgv = b.get("voice_cfg") or voices[b["speaker"]]["typecast"]
            out = temp / f"beat_{i:02d}.wav"
            typecast_tts(b["text"], out, cfgv)
            print(f"  tts {i:02d}/{len(beats)} ok", flush=True)

    from engine.paperdoll_video_engine import probe_duration, audio_envelope
    timeline, acc = [], 0.0
    for i, b in enumerate(beats, 1):
        wav = temp / f"beat_{i:02d}.wav"
        b["audio"] = str(wav)
        b["dur"] = probe_duration(wav)
        b["env"] = audio_envelope(str(wav))
        dur = max(1.8, b["dur"] + 0.42)
        timeline.append({"start": round(acc, 3), "end": round(acc + dur, 3), "dur": round(dur, 3)})
        acc += dur
    audio = temp / "voice_track.mp3"
    build_audio(beats, timeline, audio)

    plan = {
        "lang": lang, "keyword": cfg["keyword"], "total": round(acc, 3),
        "frames": int(-(-acc // 1)),
        "beats": [{k: v for k, v in b.items() if k not in ("env",)} | {"start": tl["start"],
                                                                          "end": tl["end"], "dur": tl["dur"]}
                  for b, tl in zip(beats, timeline)],
    }
    (DAY / "video" / f"plan_{lang}.json").write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
    print(f"[{lang}] prepare total {acc:.1f}s", flush=True)
    return plan


def _load_plan(lang: str):
    plan = json.loads((DAY / "video" / f"plan_{lang}.json").read_text(encoding="utf-8"))
    beats = plan["beats"]
    timeline = [{"start": b["start"], "end": b["end"], "dur": b["dur"]} for b in beats]
    return plan, beats, timeline


def segment(lang: str, idx: int, n: int) -> None:
    from engine.paperdoll_long_16x9 import encode_segment
    plan, beats, timeline = _load_plan(lang)
    total_frames = int(__import__("math").ceil(timeline[-1]["end"] * 24))
    step = int(__import__("math").ceil(total_frames / n))
    f0 = idx * step
    f1 = min(total_frames, f0 + step)
    parts = DAY / "video" / f"parts_{lang}"
    parts.mkdir(parents=True, exist_ok=True)
    out = parts / f"part_{idx:02d}.mp4"
    encode_segment(beats, timeline, str(out), plan["keyword"], f0, f1)
    print(f"[{lang}] segment {idx} frames {f0}-{f1} done", flush=True)


def finish(lang: str, n: int) -> None:
    from engine.paperdoll_long_16x9 import FFMPEG_PATH, write_srt
    import subprocess
    plan, beats, timeline = _load_plan(lang)
    parts = DAY / "video" / f"parts_{lang}"
    lst = parts / "list.txt"
    lst.write_text("".join("file '%s'\n" % (parts / ("part_%02d.mp4" % i))
                           for i in range(n) if (parts / ("part_%02d.mp4" % i)).exists()), encoding="utf-8")
    silent = parts / "joined.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(silent)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = CONFIG[lang]["out"]
    subprocess.run([FFMPEG_PATH, "-y", "-i", str(silent), "-i", str(DAY / "video" / f"tts_{lang}" / "voice_track.mp3"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", str(out)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    write_srt(beats, timeline, DAY / "video" / f"day26_{lang}.srt")
    (DAY / "video" / f"scene_times_{lang}.json").write_text(
        json.dumps({"total_sec": round(timeline[-1]["end"], 1), "beats": [
            {"beat": i, "chapter": b["chapter"], "caption": b["caption"], "speaker": b["speaker"],
             "start_sec": tl["start"], "duration": round(b["dur"], 2)}
            for i, (b, tl) in enumerate(zip(beats, timeline), 1)]}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"[{lang}] finish {out.name}", flush=True)


def main(argv: list[str]) -> None:
    cmd, lang = argv[0], argv[1]
    cfg = CONFIG[lang]
    set_theme(**cfg["theme"], bg=CLINIC_BG_4X3)
    if cmd == "prepare":
        prepare(lang)
    elif cmd == "segment":
        segment(lang, int(argv[2]), int(argv[3]))
    elif cmd == "finish":
        finish(lang, int(argv[2]))
    else:
        beats = [dict(b) for b in cfg["beats"]]
        _localize_illust(lang, beats)
        attach_graphics(lang, beats)
        if cfg["voices"]:
            for b in beats:
                b["voice_cfg"] = cfg["voices"][b["speaker"]]
        res = render_longform(beats, str(cfg["out"]), cfg["keyword"], str(DAY / "video" / f"tts_{lang}"))
        write_srt(beats, res["beats"], DAY / "video" / f"day26_{lang}.srt")
        print(f"[{lang}] {res['total_sec']}초")


if __name__ == "__main__":
    main(sys.argv[1:])
