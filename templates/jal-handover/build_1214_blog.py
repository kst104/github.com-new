#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/14 Day 37 『잘.의.정.바』 블로그 2편 빌드 (HTML + 붙여넣기용 TXT).

대중용: 빙판길에 머리를 부딪혔을 때 — 48시간 관찰, 119 기준, 혈전약 주의
임상·전문가: 경증 외상성 뇌손상(mTBI) — Canadian CT Head Rule·NICE NG232, 항응고제 관찰
"""
import re
from pathlib import Path

OUT = Path("/workspace/tmp/gh-new/content/jal-1214")
TXT = Path("/workspace/work/jal-1214-blog")
RAW = "https://raw.githubusercontent.com/kst104/github.com-new/main/content/jal-1214"

H2 = "<h2 style='font-size: 20px; font-weight: bold; color: #1e3a8a; border-left: 4px solid #3b82f6; padding-left: 12px; margin-top: 35px; margin-bottom: 15px;'>{}</h2>"
H3 = "<h3 style='font-size: 17px; font-weight: bold; color: #1f2937; margin-top: 24px; margin-bottom: 10px;'>{}</h3>"
P = "<p style='font-size: 16px; line-height: 1.8; color: #334155; margin-bottom: 12px;'>{}</p>"
EMPTY = "<p style='line-height: 1.8; margin: 0;'>&nbsp;</p>"
UL = "<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>{}</ul>"
LI = "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>{}</li>"
TD = "style='border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; line-height: 1.6; color: #334155;'"
IMG = ("<p style='text-align:center; margin:22px 0 6px 0;'><img src='{src}' alt='{alt}' "
       "style='width:100%; max-width:760px; border-radius:8px;' /></p>")
CAP = "<p style='text-align:center; font-size:13px; color:#64748b; margin:0 0 18px 0;'>{}</p>"
PROMPT = ("<p style='line-height: 1.8; margin-bottom: 15px;'>&nbsp;</p>"
          "<p style=\"font-size:30px; font-weight:bold; margin:18px 0 14px 0;\">💡 오늘의 프롬프트</p>"
          "<table style='border-collapse:collapse;width:100%;border:2px solid #ff0010;'><tr>"
          "<td style='border:2px solid #ff0010;padding:14px 16px;font-size:16px;line-height:1.7;'>{}</td>"
          "</tr></table>")

PRODUCT_HEAD = "<h2 style='font-size:20px;font-weight:bold;margin-top:34px;'>▍함께 보면 좋은 제품</h2>"


def product(lead, use, caution):
    return (PRODUCT_HEAD
            + f"<p style='font-size:16px; line-height:1.8;'>{lead}</p>"
            + "<p style='font-size:16px; line-height:1.8;'>• 상품명: 이니스프리 그린티 씨드 히알루론산 보습 속건조 수분크림 80ml (24,700원 · 무료배송)</p>"
            + "<p style='font-size:16px; line-height:1.8;'>• 쓰는 곳: 세안 뒤 건조해진 얼굴에 수분을 채우는 보습 크림입니다. "
            "겨울에는 난방과 찬 바람이 겹쳐 볼과 손등이 가장 먼저 당깁니다. 그때 매일 반복하는 기초 관리 하나를 단순하게 정리해 두는 용도입니다.</p>"
            + f"<p style='font-size:16px; line-height:1.8;'>• 이 글과 함께 쓰는 법: {use}</p>"
            + f"<p style='font-size:16px; line-height:1.8;'>• 주의: {caution}</p>"
            + "<p style='font-size:16px;'><a href='https://naver.me/5nhmDgab' target='_blank' "
            "style='color:#2563eb;text-decoration:underline;'>네이버에서 이니스프리 그린티 씨드 크림 보기</a></p>"
            + "<p style='font-size:16px;'><a href='https://cshop.naver.com/geongtae_shop' target='_blank' "
            "style='color:#2563eb;text-decoration:underline;'>크리에이터샵: 겅태 크리에이터샵</a></p>"
            + "<p style='font-size:16px; line-height:1.8;'>이 링크를 통해 구매가 발생하면 네이버 쇼핑 커넥트 활동의 일환으로 수수료를 제공받습니다.</p>")


def author_box(extra=""):
    return ("<div style='background: #f8fafc; border-left: 4px solid #64748b; padding: 14px 18px; margin: 20px 0; "
            "border-radius: 4px; color: #334155; font-size: 15px; line-height: 1.7;'>"
            "<p style='margin: 0;'><b>저자</b>: 겅태(의학과 경제학에 관심많은)</p>" + extra + "</div>")


def table(headers, rows):
    TH_TD = ("style='border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; background: #f1f5f9; "
             "font-weight: bold; color: #1e293b;'")
    head = "".join(f"<td {TH_TD}>{h}</td>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td {TD}>{c}</td>" for c in r) + "</tr>" for r in rows)
    return ("<table style='border-collapse: collapse; width: 100%; margin: 16px 0 20px 0;'>"
            f"<tr>{head}</tr>{body}</table>")


def red_box(text):
    return ("<div style='border:2px solid #ff0010; padding:14px 16px; margin:18px 0; font-size:16px; "
            f"line-height:1.75;'>{text}</div>")


def img(name, alt, cap):
    return EMPTY + IMG.format(src=f"{RAW}/{name}.png", alt=alt) + EMPTY + CAP.format(cap)


def html_doc(title, blocks):
    head = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + title + "</title></head>"
            "<body style=\"max-width: 760px; margin: 30px auto; padding: 10px; "
            "font-family: 'Apple SD Gothic Neo','Malgun Gothic',sans-serif;\">"
            "<div id='naver-post-container'>")
    return head + "".join(blocks) + "</div></body></html>"


def to_text(html):
    if "<body" in html:
        s = html.split("<body", 1)[1]
        s = s[s.index(">") + 1:]
    else:
        s = html

    def conv_table(m):
        rows = re.findall(r"<tr>(.*?)</tr>", m.group(0), re.S)
        parsed = []
        for r in rows:
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
            parsed.append(cells)
        if not parsed:
            return ""
        if len(parsed) == 1 and len(parsed[0]) == 1:
            return "\n" + parsed[0][0] + "\n"
        out = ["| " + " | ".join(parsed[0]) + " |", "| " + " | ".join(["---"] * len(parsed[0])) + " |"]
        for cells in parsed[1:]:
            out.append("| " + " | ".join(cells) + " |")
        return "\n" + "\n".join(out) + "\n\n"

    s = re.sub(r"<table[^>]*>.*?</table>", conv_table, s, flags=re.S)
    s = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda m: "\n\n■ " + m.group(1).strip() + "\n\n", s)
    s = re.sub(r"<h3[^>]*>(.*?)</h3>", lambda m: "\n\n▶ " + m.group(1).strip() + "\n\n", s)
    s = re.sub(r"<li[^>]*>(.*?)</li>", lambda m: "- " + re.sub("<[^>]+>", "", m.group(1)) + "\n", s)
    s = re.sub(r"</ul>", "\n", s)
    s = re.sub(r"<img[^>]*src='([^']+)'[^>]*>", lambda m: "\n[이미지 삽입: " + m.group(1).split("/")[-1] + "]\n", s)
    s = s.replace("&nbsp;", " ")
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</p>", "\n\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip() + "\n"


# ------------------------------------------------------------------ 대중용
P_TITLE = "빙판길에 머리를 부딪혔을 때, 당장 멀쩡해 보여도 왜 48시간을 봐야 할까요? 119 기준과 혈전약 주의"
pub = []
pub.append(author_box())
pub.append(H2.format("💡 현장 리포트: “괜찮습니다”라고 말한 뒤 세 시간"))
pub.append(EMPTY)
pub.append(P.format("12월 새벽 여섯 시, 아파트 단지 경사로에서 넘어진 일흔네 살 여성이 응급실로 걸어 들어왔습니다. "
                    "뒤통수를 부딪혔지만 혼자 일어났고, 집까지 걸어 올라갔고, 딸에게는 전화로 “괜찮다”고만 했습니다. "
                    "세 시간 뒤 딸이 방문을 열었을 때 어머니는 대답이 느렸고, 오른팔에 힘이 빠져 있었습니다."))
pub.append(P.format("두부 CT에서 왼쪽에 경막하출혈이 보였고, 뇌를 반대쪽으로 밀고 있었습니다. 신경외과로 넘겼습니다. "
                    "이 사람을 위험하게 만든 시간은 넘어진 순간이 아니라, 괜찮다고 집에 돌아간 뒤의 세 시간이었습니다."))
pub.append(P.format("빙판길에서는 넘어지는 순간보다 그 뒤가 문제입니다. 머리를 부딪힌 사람이 “지금은 멀쩡하다”고 "
                    "말하는 것은 안전의 근거가 되지 못합니다. 이 글은 ① 겨울 낙상이 왜 머리에서 끝나는지, "
                    "② 부딪힌 직후에 볼 것, ③ 왜 48시간인지, ④ 119와 응급실을 가르는 신호, "
                    "⑤ 혈전약을 먹는 사람의 예외, ⑥ 집에서 첫 밤을 보내는 법을 차례로 정리했습니다."))
pub.append(img("img1", "머리를 부딪힌 뒤에는 의식, 기억, 구토 세 가지를 먼저 확인합니다",
               "넘어졌다는 말보다 중요한 것은 그때 의식이 있었는지, 기억이 이어지는지입니다"))

pub.append(H2.format("1. 겨울 낙상은 절반이 머리에서 끝납니다"))
pub.append(EMPTY)
pub.append(P.format("질병관리청이 2025년 8월 28일 공개한 「2024 손상유형 및 원인 통계」를 보면, 23개 참여병원 응급실에 "
                    "내원한 손상환자 86,633명 가운데 추락·낙상이 40.0%로 가장 많습니다. 그중 낙상 환자는 26,130명입니다. "
                    "넘어져서 응급실에 오는 사람이 다른 어떤 사고보다 많다는 뜻입니다."))
pub.append(P.format("낙상 환자의 손상 부위를 세어 보면 머리가 압도적입니다. 외상성 뇌손상이 52.4%, 골절이 39.4%입니다. "
                    "넘어져서 다치는 사고의 절반이 뇌 손상입니다. 손목이나 발목을 다쳐도 머리를 함께 본 이유가 여기에 있습니다."))
pub.append(P.format("나이가 많을수록 결과가 무겁습니다. 낙상 환자 가운데 70세 이상은 35.3%로, 2014년 17.1%에서 두 배 넘게 "
                    "늘었습니다. 국가건강정보포털은 70세 이상 낙상 환자의 38.4%가 입원하고 2.8%가 사망한다고 정리합니다. "
                    "같은 높이에서 넘어져도 70대와 20대의 결과가 다른 이유는 뇌의 여유 공간, 혈관, 그리고 먹는 약입니다."))
pub.append(table(
    ["지표", "값", "출처"],
    [["2024년 응급실 낙상 환자", "26,130명(전체 손상환자의 추락·낙상 40.0%)", "질병관리청 「2024 손상유형 및 원인 통계」"],
     ["낙상 주 손상 부위", "외상성 뇌손상 52.4%, 골절 39.4%", "같은 자료"],
     ["70세 이상 비중", "35.3%(2014년 17.1%)", "같은 자료"],
     ["70세 이상 입원·사망", "입원 38.4%, 사망 2.8%", "국가건강정보포털 「낙상」"],
     ["낙상 장소", "집 43.6%(거실 17.3·화장실 16.5·계단 15.3%)", "「2024 손상유형 및 원인 통계」"]]))
pub.append(P.format("낙상은 밖에서만 일어나지 않습니다. 같은 통계에서 낙상 장소는 집이 43.6%로 가장 많고, "
                    "거실 17.3%, 화장실 16.5%, 계단 15.3% 순입니다. 겨울에는 바깥이 얼어서 위험해지고, "
                    "실내는 문을 닫아 조명과 손잡이를 덜 쓰게 되면서 위험이 함께 올라갑니다."))
pub.append(P.format("이번 주 후반에는 아침 최저기온이 영하로 내려가는 날이 있습니다. 옥천 기준 금요일과 토요일 아침 "
                    "최저기온은 영하 1~2도로 예보되어 있습니다. 낮에 녹은 눈과 비가 밤사이 다시 얼면 그늘진 보도, "
                    "아파트 경사로, 건물 입구 계단부터 빙판이 됩니다. 넘어지는 사람이 몰리는 곳은 대개 이런 자리입니다."))

pub.append(H2.format("2. 부딪힌 직후 3분, 다섯 가지만 확인합니다"))
pub.append(EMPTY)
pub.append(P.format("구급차를 부를지, 집에서 볼지, 병원에 갈지는 이 다섯 가지로 대개 갈립니다. 순서대로 물어보십시오."))
pub.append(H3.format("① 의식을 잃었습니까"))
pub.append(P.format("잠깐이라도 정신을 잃었는지가 가장 중요합니다. 옆에 사람이 없어서 모르겠다면 "
                    "“넘어졌을 때부터 지금까지 기억이 이어지느냐”로 대신 물어보십시오. 이 두 가지, 즉 의식 소실과 "
                    "기억상실, 그리고 그 순간이 어렴풋한 상태가 경증 두부손상의 시작점입니다."))
pub.append(H3.format("② 그 순간이 기억납니까"))
pub.append(P.format("넘어지기 직전의 일이 끊겨 있으면 기억상실입니다. 30분을 넘는 기억상실은 CT를 결정하는 기준에 "
                    "들어갑니다. 영국의 NICE 지침과 캐나다 CT 규칙 모두 이 항목을 따로 셉니다."))
pub.append(H3.format("③ 토했습니까, 몇 번입니까"))
pub.append(P.format("한 번과 두 번은 다릅니다. 두 번 이상이면 NICE 기준에서는 1시간 안에 CT를 찍는 항목이고, "
                    "캐나다 규칙에서는 고위험 항목입니다. 한 번 토했더라도 계속 어지럽고 머리가 심하게 아프면 "
                    "진찰이 먼저입니다."))
pub.append(H3.format("④ 팔다리가 다 움직입니까, 말이 이상하지 않습니까"))
pub.append(P.format("한쪽 팔이나 다리에 힘이 빠지는지, 발음이 어눌한지, 얼굴 한쪽이 처지는지 봅니다. "
                    "두 팔을 나란히 들어 보라고 하고, 평소 하던 말을 따라 하게 하면 집에서도 확인할 수 있습니다. "
                    "이 가운데 하나라도 있으면 집에서 볼 단계가 아닙니다."))
pub.append(H3.format("⑤ 어디를 부딪혔습니까"))
pub.append(P.format("뒤통수와 관자놀이는 충격을 견디는 구조가 다릅니다. 머리에 큰 혹이 만져지거나, 코나 귀에서 맑은 물이 "
                    "흐르거나, 눈 주위에 멍이 번지거나, 귀 뒤에 멍이 생기면 두개골 골절을 의심합니다. "
                    "목이 아프거나 고개를 들 수 없으면 손대지 말고 그대로 두고 119를 부르십시오."))

pub.append(H2.format("3. 왜 48시간입니까"))
pub.append(EMPTY)
pub.append(P.format("머리를 부딪혀 생기는 출혈은 두 갈래로 나뉩니다. 하나는 충격 직후 빠르게 커지는 동맥성 출혈입니다. "
                    "몇 분에서 몇 시간 안에 의식이 떨어지므로 대개 첫 CT에서 잡힙니다. 다른 하나는 정맥에서 천천히 "
                    "고이는 출혈입니다. 경막하혈종이 여기에 가깝고, 처음에는 증상이 없다가 며칠에 걸쳐 커집니다."))
pub.append(P.format("질병관리청 국가건강정보포털은 급성 경막하출혈의 사망률이 60%를 넘는다고 적습니다. 반면 만성 "
                    "경막하출혈은 두부 외상 뒤 약 3주가 지나서야 진단되는 경우가 많고, 환자의 약 50%는 언제 다쳤는지 "
                    "기억하지 못합니다. 한쪽 편마비나 말이 어눌해져 뇌졸중으로 오인되는 일도 흔합니다. "
                    "노년층, 알코올, 항응고제나 항혈소판제 복용, 치매가 위험 요인으로 꼽힙니다."))
pub.append(P.format("그래서 “CT가 정상”은 끝이 아닙니다. 같은 포털은 초기 CT에서 출혈이 없거나 적었다가 시간이 지나 "
                    "늘어나는 경우가 많아 추적 CT가 필요하고, 골절이나 출혈이 확인되면 적어도 24~72시간은 경과를 "
                    "봐야 한다고 안내합니다. 서울아산병원은 가벼운 두부 손상이라도 귀가 후 24~48시간은 보호자가 "
                    "곁을 지켜야 한다고 설명합니다. 영국 NICE도 퇴원 지시에 ‘첫 24시간은 책임 있는 성인이 함께 있을 것’을 "
                    "넣으라고 요구합니다."))
pub.append(P.format("숫자가 조금씩 다른 이유는 대상과 목적이 다르기 때문입니다. 현장에서 기억할 것은 하나입니다. "
                    "첫날은 지켜보는 사람이 있어야 하고, 이틀까지는 증상 변화를 봐야 합니다."))
pub.append(table(
    ["시점", "무엇을 보는가", "집에서 할 일"],
    [["0~3시간", "의식, 기억, 구토, 팔다리 힘", "혼자 두지 않기. 한 번이라도 기준에 걸리면 진료"],
     ["3~24시간", "졸림이 깊어지는지, 말이 어눌해지는지, 두통이 심해지는지", "잠든 뒤에도 이름을 불러 대답 확인"],
     ["24~48시간", "구토, 심한 두통, 한쪽 힘 빠짐, 걷기 불안정", "재내원 기준을 종이에 붙여 두기"],
     ["3주 전후", "설명되지 않는 두통, 한쪽 힘 빠짐, 말 어눌", "CT가 정상이었어도 증상이 생기면 신경외과 진료"]]))
pub.append(P.format("표의 마지막 줄이 만성 경막하혈종입니다. 넘어진 지 한 달쯤 지나서 증상이 생기면 "
                    "넘어졌던 일을 잊은 채 뇌졸중 검사부터 하게 됩니다. 가족이 “그때 머리를 부딪힌 적이 있다”고 "
                    "말해 주는 것만으로 진단이 빨라집니다."))

pub.append(H2.format("4. 바로 119인 경우와, 스스로 응급실로 가는 경우"))
pub.append(EMPTY)
pub.append(P.format("질병관리청은 넘어진 뒤 골절이나 머리·목 손상이 의심되면 무리하게 일어나지 말고 119에 연락하라고 "
                    "안내합니다. 머리를 부딪친 뒤 의식이 흐려지거나 토하면 즉시 응급 진료를 받으라고 덧붙입니다. "
                    "이 기준을 실제 장면으로 옮기면 다음 표가 됩니다."))
pub.append(table(
    ["보이는 것", "갈 곳"],
    [["깨워도 반응이 느리고 대답이 어눌함, 계속 졸림", "119"],
     ["두 번 이상 토함, 토하면서 의식이 흐려짐", "119"],
     ["한쪽 팔다리에 힘이 없음, 얼굴 한쪽이 처짐, 말이 안 나옴", "119"],
     ["경련, 또는 몸이 뻣뻣해지고 눈이 돌아감", "119"],
     ["동공 크기가 좌우로 다름", "119"],
     ["코나 귀에서 맑은 물이 흐름, 귀 뒤나 눈 주위 멍", "119"],
     ["목이 아파 고개를 못 들고, 손발이 저리거나 힘이 빠짐", "119"],
     ["머리를 부딪힌 뒤 계속 심해지는 두통", "응급실"],
     ["한 번 토했지만 어지럽고 걸음이 불안정함", "응급실"],
     ["65세 이상, 혈전약 복용, 술을 마신 상태에서 부딪힘", "응급실(당일)"]]))
pub.append(P.format("구급차를 부르는 쪽이 낫다면 대개 걷기나 계단 이동 자체가 위험한 상태입니다. 뇌를 다친 사람을 "
                    "세워 걷게 하면 출혈이 늘고, 넘어져 두 번째 손상이 생길 수 있습니다. 119에 전화할 때는 "
                    "① 넘어진 시각 ② 부딪힌 부위 ③ 의식이 있었는지 ④ 토한 횟수 ⑤ 먹는 약(특히 혈전약)을 "
                    "그대로 말하면 됩니다."))
pub.append(img("img2", "깨우기 어렵거나 한쪽 힘이 빠지고 말이 어눌하면 119입니다",
               "이 가운데 하나라도 있으면 집에서 밤을 새우지 않습니다"))

pub.append(H2.format("5. 혈전약을 먹는 사람은 기준이 다릅니다"))
pub.append(EMPTY)
pub.append(P.format("와파린, 아픽사반, 리바록사반, 다비가트란, 에독사반 같은 항응고제와 클로피도그렐 같은 항혈소판제를 "
                    "먹는 사람은 같은 충격에도 출혈이 커지기 쉽습니다. 이 사람들에게는 “머리를 세게 부딪히지 않았으니 "
                    "괜찮다”가 통하지 않습니다. 서울아산병원도 노인, 혈액응고억제제 복용자, 출혈 질환자, "
                    "과다 음주 병력이 있는 사람은 증상이 가벼워도 즉시 응급실로 가라고 안내합니다."))
pub.append(P.format("영국 NICE는 2023년 지침에서 이렇게 정리했습니다. 다른 CT 적응이 없는 항응고제·항혈소판제 복용자라도 "
                    "CT를 8시간 안에 고려하고, 8시간이 지나서 병원에 왔다면 1시간 안에 찍도록 권합니다. "
                    "아스피린 한 가지만 먹는 경우는 이 항목에서 빠집니다. 65세 이상, 출혈이나 응고 질환, "
                    "1m나 계단 다섯 개를 넘는 높이에서의 추락은 따로 항목으로 들어 있습니다."))
pub.append(P.format("지연성 출혈이 실제로 얼마나 되는지도 숫자로 나와 있습니다. 2022년 메타분석(18편, 4,613명)에서 "
                    "초기 CT가 정상인 경증 두부손상 환자의 지연성 두개내출혈은 2%였고, 수술을 받은 사람은 0.24%, "
                    "사망은 0.13%였습니다. 2025년 다기관 연구(1,596명)에서는 항응고제 종류별로 1.8~2.6%였고 "
                    "신경외과 수술이 필요했던 경우는 없었습니다."))
pub.append(P.format("2%는 낮아 보이지만 100명 중 2명입니다. 그 2명을 골라내는 방법이 위험인자와 관찰입니다. "
                    "같은 연구에서 두부 외상 뒤 구토가 있었던 경우 지연 출혈 위험이 4.8배, 관찰 중 새 증상이 생긴 "
                    "경우 4.7배 높았습니다. 증상이 없으면 대개 문제가 없다는 뜻이고, 그래서 “8시간, 24시간”이라는 "
                    "시간이 처방이 됩니다."))
pub.append(P.format("두 가지를 당부합니다. 혈전약을 스스로 끊지 마십시오. 그리고 응급실에서 반드시 약 이름을 말하십시오. "
                    "역전제를 쓸지, 관찰을 늘릴지가 그 한마디에서 갈립니다."))

pub.append(H2.format("6. 집에서 첫 밤을 보내는 법"))
pub.append(EMPTY)
pub.append(P.format("CT가 정상이고 의식이 돌아왔더라도, 아래 다섯 가지를 지키면 밤이 훨씬 안전해집니다."))
pub.append(UL.format(
    LI.format("<b>혼자 재우지 않습니다.</b> 첫 24시간은 깨울 수 있는 사람이 같은 집에 있어야 합니다. "
              "NICE도 퇴원 지시에 이 문장을 넣으라고 합니다.")
    + LI.format("<b>잠들기 전후로 이름을 불러 대답을 듣습니다.</b> 대답이 느리거나, 말이 어눌하거나, "
                "양팔을 들어 보라는 말에 반응이 다르면 그때가 병원에 갈 때입니다.")
    + LI.format("<b>술과 수면제를 피합니다.</b> 증상을 가리고, 넘어질 위험을 다시 높입니다.")
    + LI.format("<b>두통에는 아세트아미노펜을 씁니다.</b> 아스피린이나 소염진통제는 이 상황에서 피하는 편이 "
                "안전합니다. 진통제를 반복해도 두통이 심해지면 약보다 진료가 먼저입니다.")
    + LI.format("<b>운전하지 않습니다.</b> 계단과 화장실은 미끄럼을 먼저 확인하고, 목욕은 보호자와 함께 짧게 합니다.")))
pub.append(P.format("응급실에서 돌아올 때는 재내원 기준이 적힌 안내문을 받아 두십시오. 말로만 들으면 밤에 기억나지 "
                    "않습니다. 안내문이 없으면 이 글의 표를 접어 두십시오. 보호자 연락처와 응급실 번호도 "
                    "휴대폰 즐겨찾기에 넣어 두면 좋습니다."))

pub.append(H2.format("7. 넘어지지 않게: 신발, 보폭, 그리고 손"))
pub.append(EMPTY)
pub.append(P.format("질병관리청이 2026년 11월에 낸 겨울철 낙상 예방 안내는 빙판길보다 앞 단계를 봅니다. "
                    "길 상태를 확인하고, 발에 맞고 밑창이 미끄럽지 않은 신발을 신고, 보폭을 줄여 천천히 걷습니다. "
                    "손은 주머니에 넣지 말고 장갑을 낍니다. 넘어질 때 손을 쓸 수 있어야 얼굴과 머리를 지킬 수 있습니다."))
pub.append(P.format("건물 입구와 계단처럼 물기와 눈이 남는 자리에서는 바닥을 보고, 계단에서는 손잡이를 잡습니다. "
                    "집에서는 거실 전선과 들뜬 매트, 욕실 물기, 계단 조명을 봅니다. 밤에 화장실까지 가는 길이 "
                    "보이도록 조명을 두는 것도 같은 이유입니다."))
pub.append(P.format("약도 한몫합니다. 혈압약을 먹고 일어설 때 어지럽거나, 수면제와 진정제를 먹은 뒤 비틀거린다면 "
                    "그 자체가 낙상 위험입니다. 1년에 두 번 넘어졌다면 운으로 넘기지 말고 원인을 확인하십시오. "
                    "약과 시력, 발 상태를 한 번에 점검하는 진료가 그 다음입니다."))

pub.append(H2.format("8. 정리: 오늘 밤 준비할 네 가지"))
pub.append(EMPTY)
pub.append(UL.format(
    LI.format("<b>냉장고에 카드를 붙입니다.</b> 의식 · 기억 · 구토 횟수 · 팔다리 힘, 네 줄이면 충분합니다.")
    + LI.format("<b>보호자 연락처와 가까운 응급실 번호를 즐겨찾기에 넣습니다.</b> 새벽에 검색하는 시간이 가장 아깝습니다.")
    + LI.format("<b>먹는 약 목록을 적어 둡니다.</b> 혈전약이 있으면 맨 앞에 표시합니다.")
    + LI.format("<b>현관에 신발과 장갑을 둡니다.</b> 밑창이 닳은 신발은 이번 겨울에 바꾸는 편이 낫습니다.")))
pub.append(red_box("<b>오늘 밤 결정할 것은 두 가지입니다.</b> ① 머리를 부딪힌 사람은 첫 24시간 혼자 두지 않고, "
                   "이름을 불러 대답을 확인한다. ② 두 번 넘게 토하거나, 깨우기 어렵거나, 한쪽 힘이 빠지고 말이 "
                   "어눌하면 119. 혈전약을 먹는 사람은 “괜찮아 보여도” 당일 진료가 원칙입니다."))
pub.append(PROMPT.format(
    "우리 집 ‘머리 부딪힘 48시간 관찰 카드’를 만들어 줘. ① 부딪힌 직후 3분 체크 5가지(의식 소실·기억 끊김·"
    "구토 횟수·팔다리 힘과 말·부딪힌 부위와 목 통증), ② ‘바로 119’와 ‘스스로 응급실’ 두 칸으로 나눈 신호 표, "
    "③ 첫 24시간 관찰 방법(혼자 두지 않기, 이름 불러 대답 듣기, 술·수면제·운전 금지, 두통엔 아세트아미노펜), "
    "④ 24~72시간 동안 새로 생기면 다시 볼 증상(두통 심해짐, 두 번 이상 구토, 한쪽 힘 빠짐, 말 어눌, 동공 크기 차이), "
    "⑤ 혈전약 복용자용 별도 칸(약 이름 적는 줄, 8시간 안에 CT 고려, 스스로 끊지 않기), "
    "⑥ 병원에 갈 때 가져갈 메모(넘어진 시각, 부딪힌 부위, 토한 횟수, 먹는 약, 마지막 식사), "
    "⑦ 겨울 외출 체크(신발 밑창·장갑·보폭·계단 손잡이·건물 입구). "
    "A4 한 장에 큰 글씨로, 맨 위에 ‘두 번 넘게 토하거나 깨우기 어려우면 119’를 빨갛게 넣어 줘."))
pub.append(product(
    lead="머리를 부딪힌 밤을 지나면 보호자의 손이 먼저 상합니다. 찬물에 수건을 적셔 이마를 닦고, "
         "응급실을 다녀오고, 밤새 깨워 확인하는 동안 얼굴과 손등은 젖었다 마르기를 반복합니다.",
    use="환자를 재우고 손을 씻은 뒤, 세안하고 3분 안에 얇게 펴 바릅니다. 손등과 볼처럼 물에 자주 닿는 곳부터 바르면 됩니다.",
    caution="머리를 다친 사람의 피부 관리보다 경과 관찰이 먼저입니다. 상처나 화상 부위에는 바르지 마십시오."))

# ------------------------------------------------------------------ 임상
C_TITLE = ("경증 외상성 뇌손상(mTBI), 언제 두부 CT를 찍고 항응고제 복용자는 어떻게 관찰할까요? "
           "Canadian CT Head Rule과 NICE NG232 기준")
clin = []
clin.append(author_box(
    "<p style='margin: 0;'><b>발행처</b>: 닥터 K 임상 의학 리뷰 (Doctor K Clinical Review Series)</p>"
    "<p style='margin: 0;'><b>기획 분류</b>: 의학·건강 (두부 외상·항응고제 관찰 기획)</p>"
    "<p style='margin: 0;'><b>참고 문헌</b>: 질병관리청 「2024 손상유형 및 원인 통계」(2025-08-28)·국가건강정보포털 「낙상」·「외상성 뇌손상」; "
    "Stiell IG, et al. Canadian CT Head Rule(Lancet 2001); NICE NG232 Head injury: assessment and early management(2023-05-18); "
    "El Hadwe S, et al. 지연성 두개내출혈 메타분석(2022); Puzio TJ, et al. DOAC 지연 출혈 메타분석(2021); "
    "Capsoni N, et al. 항응고 환자 지연 출혈 다기관 연구(2025); Tintinalli’s Emergency Medicine, 9th ed.</p>"))
clin.append(H2.format("서론: 검사가 아니라 세 가지 결정"))
clin.append(EMPTY)
clin.append(P.format("경증 외상성 뇌손상(mild traumatic brain injury, mTBI)에서 응급실이 결정해야 하는 것은 세 가지입니다. "
                    "CT를 찍을 것인가, 관찰할 것인가, 누구를 어떤 조건으로 보낼 것인가. 검사는 이 세 결정을 "
                    "대신하지 않습니다. CT는 촬영 시점의 사진이고, 출혈은 그 뒤에도 자랍니다."))
clin.append(P.format("이 글은 ① 국내 규모, ② 정의와 분류, ③ Canadian CT Head Rule, ④ NICE NG232의 시간 기준, "
                    "⑤ 항응고제·항혈소판제 복용자의 관찰, ⑥ 입원·관찰의 실제, ⑦ 퇴원 지시와 재내원, "
                    "⑧ 만성 경막하혈종, ⑨ 놓치기 쉬운 함정 순으로 정리했습니다."))

clin.append(H2.format("1. 규모: 낙상의 절반이 뇌손상, 70세 이상이 3분의 1"))
clin.append(EMPTY)
clin.append(P.format("질병관리청이 2025년 8월 28일 낸 「2024 손상유형 및 원인 통계」에 따르면, 23개 참여병원 응급실에 "
                    "내원한 손상환자는 86,633명이고 손상 기전은 추락·낙상 40.0%, 둔상 15.2%, 운수사고 15.1% 순입니다. "
                    "낙상 환자 26,130명 가운데 70세 이상이 35.3%로, 2014년 17.1%에서 2.1배 늘었습니다. "
                    "낙상의 주 손상 부위는 외상성 뇌손상 52.4%, 손상 양상은 골절 39.4%였습니다."))
clin.append(P.format("국가건강정보포털은 70세 이상 낙상 환자의 38.4%가 입원하고 2.8%가 사망한다고 정리합니다. "
                    "낙상 장소는 집이 43.6%로 가장 많고 거실 17.3%, 화장실 16.5%, 계단 15.3%, 방·침실 15.3% 순으로, "
                    "겨울철 두부 외상은 빙판길뿐 아니라 실내에서도 같은 비중으로 발생합니다."))
clin.append(table(
    ["지표", "값", "출처"],
    [["응급실 손상환자 중 추락·낙상", "40.0%(34,614/86,633)", "질병관리청 2024 손상유형 통계"],
     ["낙상 환자 수", "26,130명", "같은 자료"],
     ["낙상 환자 중 70세 이상", "35.3%(2014년 17.1%)", "같은 자료"],
     ["낙상 주 손상 부위", "외상성 뇌손상 52.4%, 골절 39.4%", "같은 자료"],
     ["70세 이상 낙상 결과", "입원 38.4%, 사망 2.8%", "국가건강정보포털 「낙상」"],
     ["급성 경막하출혈 사망률", "60% 초과", "국가건강정보포털 「외상성 뇌손상」"]]))
clin.append(P.format("임상적으로 중요한 것은 유행이나 계절이 아니라 분포입니다. 겨울철 mTBI의 상당수는 65세 이상, "
                    "항응고제 복용자, 음주 상태에서 발생하고, 이 세 집단이 바로 CT 결정 규칙의 적용 경계에 "
                    "걸리는 집단입니다."))

clin.append(H2.format("2. 정의와 분류: 무엇을 ‘지연성’이라 부르는가"))
clin.append(EMPTY)
clin.append(P.format("NICE NG232는 mTBI를 GCS 13~15로, 중등도 9~12, 중증 8 이하로 정의합니다. "
                    "Canadian CT Head Rule이 다루는 모집단도 GCS 13~15에 의식 소실, 기억상실, 혼동 가운데 "
                    "하나가 동반된 16세 이상입니다. 여기서 ‘머리를 부딪혔지만 아무 증상도 없고 GCS 15’인 경우는 "
                    "규칙의 대상이 아니며, 대개 규칙 없이 진찰 소견으로 판단합니다."))
clin.append(table(
    ["분류", "정의", "임상적 요점"],
    [["급성 경막하출혈", "경막과 지주막 사이에 급성 혈종", "외상 뇌출혈 중 가장 위중. 사망률 60% 초과, 1cm 초과·중심선 이동 시 감압 수술"],
     ["경막외출혈", "두개골과 경막 사이 혈종", "대개 수술 필요. 초기 CT가 정상이었다가 추적 CT에서 확인되는 경우가 있음"],
     ["만성 경막하출혈", "3주 전후에 진단되는 만성 혈종", "노년층·항응고제·알코올·치매. 약 50%가 손상 시점을 기억하지 못함"],
     ["지연성 두개내출혈(dICH)", "초기 CT에서 없거나 미미했던 출혈이 추적 CT에서 새로 생기거나 커짐", "항응고제 환자 관찰·재촬영 논의의 중심"]]))
clin.append(P.format("dICH는 정의부터 연구마다 다릅니다. 초기 CT가 정상인 환자만 대상으로 하는 연구, "
                    "작은 출혈이 있던 환자까지 포함하는 연구, 재촬영을 증상이 있을 때만 하는 연구가 섞여 있어 "
                    "발생률을 그대로 비교하면 안 됩니다. 아래 5장의 숫자를 읽을 때도 이 점을 먼저 확인해야 합니다."))
clin.append(H3.format("mTBI에서 실제로 문제가 되는 경로"))
clin.append(P.format("첫째는 첫 CT에서 놓치는 작은 경막하·지주막하 출혈이고, 둘째는 항응고 상태에서 서서히 커지는 출혈, "
                    "셋째는 3주 뒤에 나타나는 만성 경막하혈종입니다. 첫째와 둘째는 응급실 체류 시간에, "
                    "셋째는 퇴원 지시와 외래 추적에 걸립니다. 세 경로를 한 번에 덮는 단일 검사는 없습니다."))

clin.append(H2.format("3. Canadian CT Head Rule: 고위험 5, 중위험 2"))
clin.append(EMPTY)
clin.append(P.format("Stiell 등이 2001년 Lancet에 발표한 규칙은 10개 캐나다 응급실에서 3,121명을 전향적으로 평가해 "
                    "만들었고, 2,707명에서 검증되었습니다. 검증 연구에서 신경외과적 처치가 필요한 병변에 대한 "
                    "민감도는 100%(95% CI 91~100)로 보고되었습니다."))
clin.append(P.format("고위험(신경외과적 처치) 5항목은 ① 부상 2시간 뒤 GCS 15 미만 ② 개방성 또는 함몰 두개골 골절 의심 "
                    "③ 두개저 골절 징후(고막 혈종, 너구리 눈, 뇌척수액 비·이출, Battle 징후) ④ 구토 2회 이상 "
                    "⑤ 65세 이상입니다. 중위험(CT상 뇌손상) 2항목은 ⑥ 충격 전 기억상실 30분 초과 ⑦ 위험 기전"
                    "(보행자가 차에 치임, 차량 밖으로 튕겨 나감, 1m 또는 계단 5개를 넘는 높이에서의 추락)입니다."))
clin.append(P.format("적용 제외를 반드시 확인해야 합니다. 16세 미만, GCS 13 미만, 관통 손상이나 명백한 개방성 골절, "
                    "국소 신경학적 결손, 내원 전 경련, 불안정 활력징후, 그리고 와파린 복용이나 출혈 질환이 "
                    "포함됩니다. 즉 이 규칙은 항응고제 복용자에게 적용할 수 없고, 그 집단은 별도의 기준이 필요합니다."))
clin.append(P.format("원문 표기에서 한 가지 실무적 차이가 있습니다. 구토 항목은 자료에 따라 ‘2회 이상(≥2)’과 "
                    "‘2회 초과(>2)’로 다르게 인용됩니다. 국내 다수 요약본과 검증 연구는 2회 이상으로 적고 있으며, "
                    "임상에서는 2회부터 위험으로 세는 편이 안전합니다."))
clin.append(img("img3", "Canadian CT Head Rule은 고위험 5항목과 중위험 2항목으로 CT 적응을 판단합니다",
               "규칙의 힘은 제외 기준에 있습니다. 항응고제 복용자는 이 규칙의 대상이 아닙니다"))

clin.append(H2.format("4. NICE NG232: 1시간과 8시간, 그리고 ‘고려’"))
clin.append(EMPTY)
clin.append(P.format("2023년 5월 개정된 NICE NG232는 규칙을 나열하는 방식이 아니라 위험인자가 확인된 시점에서 "
                    "CT까지의 시간을 규정합니다. 16세 이상에서 1시간 안에 찍어야 하는 항목은 ① 응급실 초진 GCS 12 이하 "
                    "② 부상 2시간 뒤 GCS 15 미만 ③ 개방성 또는 함몰 두개골 골절 의심 ④ 두개저 골절 징후 "
                    "⑤ 외상 후 경련 ⑥ 국소 신경학적 결손 ⑦ 구토 1회 초과(2회 이상)입니다."))
clin.append(P.format("8시간 안에 찍는 항목은 ‘의식 소실이나 기억상실이 있었던 사람’에서 ① 65세 이상 ② 현재 출혈 또는 "
                    "응고 질환 ③ 위험 기전(1m 또는 계단 5개를 넘는 추락, 보행자·자전거 운전자가 차량에 치임, "
                    "차량 밖으로 튕겨 나감) ④ 충격 직전 사건에 대한 역행성 기억상실 30분 초과입니다. "
                    "8시간이 지나서 내원했다면 이 항목들은 1시간 안에 찍습니다."))
clin.append(P.format("항응고제·항혈소판제는 별도 조항입니다. 다른 CT 적응이 없더라도 항응고제(비타민K 길항제, DOAC, "
                    "헤파린, 저분자량 헤파린) 또는 항혈소판제(아스피린 단독 제외)를 복용 중이면 CT를 8시간 안에 "
                    "고려하고, 8시간 이후 내원이면 1시간 안에 찍도록 합니다. 자동이 아니라 ‘고려(consider)’라는 점이 "
                    "중요합니다. 지침의 근거 검토는 이 집단에서 두개내출혈 위험이 더 높다는 증거가 일관되지 않았다고 "
                    "적고, 저위험 환자에서는 위험 평가와 공유 의사결정을 거쳐 CT 없이 퇴원할 수 있다고 설명합니다."))
clin.append(P.format("16세 미만은 별도 기준입니다. 1시간 안에 찍는 항목(비우발성 손상 의심, 외상 후 경련, 초진 GCS 14 미만 "
                    "또는 1세 미만에서 15 미만, 2시간째 GCS 15 미만, 개방성·함몰 골절 또는 팽팽한 대천문, 두개저 골절 징후, "
                    "국소 결손, 1세 미만 두피 손상 5cm 초과)과, 두 개 이상일 때 1시간 안에 찍는 항목(5분 초과 의식 소실, "
                    "비정상적 졸림, 구토 3회 이상, 위험 기전, 5분 초과 기억상실, 출혈·응고 질환)이 따로 있습니다. "
                    "항목이 하나뿐이면 최소 4시간 관찰하고, 관찰 중 GCS 저하·추가 구토·졸림이 생기면 1시간 안에 찍습니다. "
                    "소아에서는 미국 PECARN 규칙을 함께 쓰는 기관도 많습니다."))
clin.append(table(
    ["항목", "Canadian CT Head Rule(2001)", "NICE NG232(2023)"],
    [["대상", "16세 이상, GCS 13~15, 24시간 내, 의식소실·기억상실·혼동 동반", "두부손상 전체를 위험인자별로 층화"],
     ["1시간 이내", "별도 시간 규정 없음", "GCS ≤12, 2시간째 GCS<15, 개방·함몰 골절, 두개저 골절 징후, 외상 후 경련, 국소 결손, 구토 2회 이상"],
     ["8시간 이내", "고위험 5항목 가운데 하나(2시간째 GCS<15, 개방·함몰 골절, 두개저 골절 징후, 구토 ≥2, 65세 이상)", "의식소실·기억상실이 있으면서 65세 이상, 출혈·응고 질환, 위험 기전, 역행성 기억상실 30분 초과"],
     ["중위험", "역행성 기억상실 30분 초과, 위험 기전", "같은 항목을 8시간 창에 배치"],
     ["항응고제", "규칙 적용 제외(와파린·출혈 질환)", "다른 적응이 없어도 8시간 내 CT 고려, 8시간 후 내원 시 1시간 내"],
     ["16세 미만", "적용 불가", "별도 기준(1시간·4시간 관찰)"]]))
clin.append(P.format("두 규칙을 함께 쓰는 실무는 단순합니다. CCHR로 고위험·중위험을 빠르게 훑어 CT 적응을 만들고, "
                    "NICE로 시간 창(1시간인지 8시간인지)을 정합니다. CCHR에서 제외되는 항응고제 복용자는 "
                    "NICE 1.5.13으로 넘깁니다. 어느 쪽도 ‘CT를 찍지 않아도 된다’는 면허를 주지는 않습니다."))

clin.append(H2.format("5. 항응고제·항혈소판제: 빈도와 예측 인자"))
clin.append(EMPTY)
clin.append(P.format("기전은 약물군마다 다릅니다. 비타민K 길항제는 응고인자 합성을 억제해 INR로 감시할 수 있고, "
                    "DOAC는 특정 응고인자를 직접 억제해 검사로 정량하기 어렵습니다. 항혈소판제는 일차 지혈이 아니라 "
                    "혈소판 응집을 줄입니다. 그래서 같은 ‘혈전약’이라도 출혈의 크기와 역전 방법이 다릅니다."))
clin.append(P.format("지연성 두개내출혈의 빈도는 메타분석 수준에서 대략 2%로 수렴합니다. 2022년 체계적 문헌고찰"
                    "(18편, 4,613명)에서 초기 CT가 정상인 항혈전제 복용 mTBI 환자의 dICH는 2%(95% CI 1~2%)였고, "
                    "수술은 0.24%, 사망은 0.13%였습니다. 2021년 DOAC 메타분석(5,289명)에서는 DOAC 2.43%, "
                    "와파린 2.31%로 차이가 없었고, dICH가 생긴 69명 가운데 86%는 임상적 결과가 없었습니다."))
clin.append(table(
    ["연구", "대상", "지연 출혈", "수술·사망"],
    [["El Hadwe 2022 메타분석", "18편 4,613명", "2%(95% CI 1~2%)", "수술 0.24%, 사망 0.13%"],
     ["Puzio 2021 메타분석", "5,289명(DOAC 1,263명)", "DOAC 2.43%, 와파린 2.31%", "dICH 사망 0.36%, 86%는 임상적 영향 없음"],
     ["Capsoni 2025 다기관", "1,596명(중앙 84세)", "DOAC 1.8%, VKA 2.6%", "신경외과 수술 0"]]))
clin.append(P.format("빈도는 낮지만 0이 아니고, 임상적으로 의미 있는 출혈을 골라내는 인자는 따로 있습니다. "
                    "2025년 다기관 연구에서 두부 외상 후 구토(OR 4.8, 95% CI 1.4~16.5)와 관찰 중 새 증상 발생"
                    "(OR 4.7, 95% CI 1.2~23.7)이 지연 출혈과 연관되었습니다. 증상이 없는 환자에서 재촬영의 이득이 "
                    "작다는 근거이면서, 동시에 ‘증상이 생기면 즉시 영상’이라는 원칙의 근거입니다."))
clin.append(P.format("역전은 영상과 함께 결정합니다. 비타민K 길항제 복용자의 외상성 두개내출혈에서는 프로트롬빈 복합체 "
                    "농축제와 비타민K가 지침에 명시되어 있고, DOAC는 약물별 역전제의 보유 여부와 기관 프로토콜에 따라 "
                    "달라집니다. 응급실에서 필요한 것은 정확한 약 이름과 마지막 복용 시각입니다. "
                    "재개 시점은 출혈 유무와 적응증(심방세동, 기계판막, 정맥혈전색전증)에 따라 달라지므로 "
                    "신경외과·순환기와 함께 정합니다."))
clin.append(img("img4", "항응고제 복용자는 다른 CT 적응이 없어도 8시간 안에 CT를 고려합니다",
               "지연 출혈은 약 2%입니다. 낮은 빈도이므로 관찰과 재평가가 함께 있어야 의미가 생깁니다"))

clin.append(H2.format("6. 입원과 관찰: 누구를, 얼마나 자주"))
clin.append(EMPTY)
clin.append(P.format("NICE의 입원 기준은 다섯 가지입니다. ① 영상에서 새롭고 임상적으로 중요한 이상(항응고제·항혈소판제 "
                    "복용자가 아니면 단순 선상 비전위 두개골 골절은 여기에 해당하지 않음) ② 영상 후에도 GCS가 15 또는 "
                    "기존 수준으로 돌아오지 않음 ③ CT 적응이 있으나 적절한 시간 안에 촬영할 수 없음 ④ 지속되는 "
                    "걱정스러운 증상(반복 구토, 심한 두통, 경련) ⑤ 그 밖의 임상적 우려(중독, 다른 손상, 쇼크, "
                    "뇌척수액 유출, 지속되는 외상 후 기억상실 등)입니다."))
clin.append(P.format("관찰 빈도는 30분 간격으로 시작해 2시간까지, 이후 1시간 간격으로 4시간, 그다음 2시간 간격입니다. "
                    "악화 신호가 있으면 즉시 재평가합니다. 초조나 비정상 행동, GCS 1점 이상의 30분 지속 저하"
                    "(운동 반응 저하에 더 무게), 눈뜨기·언어에서 3점 이상 또는 운동에서 2점 이상 저하, "
                    "심해지는 두통이나 지속 구토, 새로 생긴 동공 차이나 편측 마비입니다. 정상 CT였는데 24시간 뒤에도 "
                    "GCS가 15가 아니면 추가 CT 또는 MRI를 고려합니다."))
clin.append(table(
    ["상황", "조치", "근거"],
    [["입원 기준 5가지 중 하나", "입원 후 신경학적 관찰", "NICE 1.9.1"],
     ["관찰 빈도", "30분×2시간 → 1시간×4시간 → 2시간 간격", "NICE 1.9.11"],
     ["악화 신호", "즉시 재평가, 필요 시 즉시 CT", "NICE 1.9.13·1.9.15"],
     ["정상 CT, 24시간째 GCS<15", "추가 CT 또는 MRI 고려", "NICE 1.9.16"],
     ["GCS ≤12, 출혈 없음", "트라넥삼산 2g 정맥 볼루스(2시간 내) 고려", "NICE 1.3.17"],
     ["영상 이상·신경학적 악화", "신경외과 협진", "NICE 1.4.15·1.4.16"]]))
clin.append(P.format("신경외과 협진은 영상과 무관하게 필요한 경우가 따로 있습니다. 초기 소생 후에도 지속되는 혼수"
                    "(GCS 8 이하), 4시간을 넘게 지속되는 설명되지 않는 혼동, 입원 후 GCS 저하(특히 운동 반응), "
                    "진행하는 국소 신경학적 징후, 완전히 회복되지 않는 경련, 관통 손상 의심, 뇌척수액 유출입니다."))
clin.append(P.format("트라넥삼산은 2023년 개정에서 GCS 12 이하이면서 두개외 활동성 출혈이 없다고 판단되는 환자에서 "
                    "손상 2시간 이내 2g 정맥 볼루스(16세 이상)를 고려하도록 추가되었습니다. 영상 전에 투여하는 것이 "
                    "원칙이고, 국내에서는 약제 보유와 프로토콜에 따라 적용이 달라집니다."))

clin.append(H2.format("7. 퇴원 지시: 문장으로 남기는 것이 처치입니다"))
clin.append(EMPTY)
clin.append(P.format("CT가 적응이 아니고 임상적으로 중요한 뇌손상 의심도 없다면, 입원이 필요할 다른 요인이 없고 "
                    "퇴원 후 감독이 가능할 때 퇴원합니다. 영상이 정상이고 위험이 낮다면 GCS가 15(또는 기존 수준)로 "
                    "돌아오고, 보호자가 있을 때 보냅니다. GCS가 15가 되기 전에는 퇴원시키지 않습니다."))
clin.append(P.format("NICE는 구두 지시와 인쇄 지시를 모두 주고, 그 대상을 보호자·간병인·교도관까지 넓히라고 합니다. "
                    "인쇄 지시에 반드시 들어가야 하는 항목은 손상의 성질과 중증도, 재내원 위험인자, "
                    "‘첫 24시간은 책임 있는 성인이 함께 있을 것’, 회복 과정과 지연 합병증 가능성, 연락처, "
                    "학교·직장·운동·운전 복귀에 관한 안내, 지지 단체 정보입니다. 지연 증상의 가능성도 따로 설명합니다."))
clin.append(P.format("실무 문장은 다음처럼 읽어도 되는 형태로 남깁니다. “머리를 부딪힌 뒤 24시간은 혼자 계시면 안 됩니다. "
                    "두 번 넘게 토하시거나, 깨우기 어려울 만큼 졸리시거나, 팔다리에 힘이 빠지거나 말이 어눌해지면 "
                    "바로 응급실로 오십시오. 혈전약을 드시고 계시므로 오늘 안에 한 번 더 확인이 필요합니다.”"))
clin.append(P.format("항응고제 복용자에서 정상 CT 후 퇴원을 결정했다면, 누가 밤을 지킬지, 8시간·24시간에 누가 어떤 증상을 "
                    "확인할지, 증상이 생겼을 때 어디로 연락할지를 문서로 남깁니다. 독거 환자라면 퇴원보다 "
                    "관찰 입원이 안전한 경우가 많습니다. NICE도 보호자가 없는 환자는 감독 체계를 마련한 뒤에만 "
                    "귀가시키라고 합니다."))

clin.append(H2.format("8. 만성 경막하혈종: 3주 뒤에 오는 두 번째 기회"))
clin.append(EMPTY)
clin.append(P.format("만성 경막하혈종은 응급실 판단의 실패가 아니라 추적의 실패로 나타나는 경우가 많습니다. "
                    "국가건강정보포털은 주로 노년층에서 발생하고 알코올 중독, 간질, 항응고제·항혈소판제 복약, "
                    "치매 환자에서 흔하다고 정리합니다. 경미한 외상으로 생겨 환자의 약 50%는 다친 시점을 기억하지 못하고, "
                    "두부 외상 후 약 3주가 지나 진단되는 것이 일반적입니다. 한쪽 편마비, 언어 장애, 인지 저하로 "
                    "뇌졸중으로 오인되어 치료 시기를 놓치는 경우도 있습니다."))
clin.append(P.format("혈종 두께가 1cm를 넘거나 정중선 이동이 있으면 수술을 계획하고, 천공 배액술만으로도 대부분 회복됩니다. "
                    "다만 양측성, 70세 이상, 항응고제·항혈소판제 복약, 알코올 중독에서는 재발률이 25%까지 보고됩니다. "
                    "그래서 퇴원 지시에 ‘3주 안에 두통이 심해지거나 한쪽 힘이 빠지면 신경외과’를 넣고, "
                    "항응고제 복용자는 추적 영상과 재개 시점을 외래에서 정합니다."))
clin.append(P.format("응급실을 다시 찾은 환자가 같은 두부손상을 이유로 왔다면, NICE는 지속되는 호소에 대해 상급 의사와 "
                    "상의하고 CT 필요성을 검토하라고 합니다. 첫 CT가 정상이었다는 사실이 두 번째 CT를 막는 이유가 "
                    "되지 않습니다."))

clin.append(H2.format("9. 놓치기 쉬운 함정"))
clin.append(EMPTY)
clin.append(UL.format(
    LI.format("<b>음주.</b> NICE는 중대한 뇌손상이 배제된 뒤에만 의식 저하를 음주 탓으로 돌리라고 합니다. "
              "술 냄새와 GCS를 함께 보면 판단이 느슨해집니다.")
    + LI.format("<b>치매·인지장애.</b> 기존 GCS가 15 미만일 수 있습니다. 기준선을 확인하고 그 수준으로 돌아왔는지로 봅니다.")
    + LI.format("<b>경추 손상.</b> 65세 이상, 1m·계단 5개 초과 추락, 국소 신경학적 결손, 상하지 저림이 있으면 "
                "경추 CT 적응이 따로 있습니다.")
    + LI.format("<b>독거·보호자 없음.</b> 정상 CT여도 관찰 체계가 없으면 퇴원이 위험해집니다.")
    + LI.format("<b>구토의 감별.</b> 두부 손상 뒤 구토는 뇌손상 신호이고, 위장관염의 구토와 섞이지 않습니다. "
                "머리를 부딪힌 사실을 먼저 확인해야 합니다.")
    + LI.format("<b>단순 선상 골절.</b> 항응고제·항혈소판제 복용자에서는 임상적으로 중요한 이상으로 취급되어 입원 기준이 됩니다.")))
clin.append(red_box("<b>처치의 핵심 네 줄:</b> ① CCHR로 고위험 5·중위험 2를 훑고, 항응고제 복용자는 규칙에서 빼 "
                   "NICE 1.5.13으로 넘깁니다. ② 시간 창은 NICE로 정합니다 — 즉시 1시간(구토 2회 이상, GCS 저하, "
                   "골절 징후, 경련, 국소 결손), 8시간(65세 이상·위험 기전·기억상실 30분 초과·출혈 경향). "
                   "③ 입원·관찰은 30분→1시간→2시간 간격과 악화 신호로 관리하고, 정상 CT라도 24시간째 GCS가 15가 "
                   "아니면 재영상합니다. ④ 퇴원은 GCS 15와 보호자 감독이 전제이고, 24시간 동반·재내원 기준·"
                   "3주 뒤 만성 경막하혈종 가능성을 문서로 남깁니다."))

clin.append(H2.format("참고 문헌"))
clin.append(EMPTY)
clin.append("<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>질병관리청. 「2024 손상유형 및 원인 통계」 보도참고자료(2025-08-28). "
            "<a href='https://www.kdca.go.kr/bbs/kdca/42/240544/download.do'>kdca.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>질병관리청 국가건강정보포털. 「낙상」(2026-10-23 갱신). "
            "<a href='https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=1743'>health.kdca.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>질병관리청 국가건강정보포털. 「외상성 뇌손상」(2026-07-22 갱신). "
            "<a href='https://health.kdca.go.kr/healthinfo/biz/health/gnrlzHealthInfo/gnrlzHealthInfo/gnrlzHealthInfoView.do?cntnts_sn=5864'>health.kdca.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>질병관리청 국가건강정보포털. 「빙판길뿐 아니라 집 안에서도 조심! 겨울철 낙상 예방법」(2026-11). "
            "<a href='https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=214'>health.kdca.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>Stiell IG, Wells GA, Vandemheen K, et al. 「The Canadian CT Head Rule for patients with minor head injury」. Lancet 2001;357:1391-96. "
            "적용 연구: Stiell IG, et al. CMAJ 2010;182(14):1527-32. "
            "<a href='https://www.cmaj.ca/content/cmaj/182/14/1527.full.pdf'>cmaj.ca</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>NICE. 「Head injury: assessment and early management」 NG232(2023-05-18). "
            "<a href='https://www.nice.org.uk/guidance/ng232/chapter/recommendations'>nice.org.uk</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>El Hadwe S, et al. 「Delayed intracranial hemorrhage of patients with mild traumatic brain injury under antithrombotics on routine repeat CT scan: a systematic review and meta-analysis」. Brain Inj 2022. "
            "<a href='https://doi.org/10.1080/02699052.2022.2065034'>doi.org</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>Puzio TJ, Murphy PB, Kregel HR, et al. 「Delayed intracranial hemorrhage following blunt head trauma while on direct oral anticoagulants: systematic review and meta-analysis」. 2021. "
            "<a href='https://pmc.ncbi.nlm.nih.gov/articles/PMC8722268/'>pmc.ncbi.nlm.nih.gov</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>Capsoni N, Carpani G, Tarantino F, et al. 「Incidence and risk factors for delayed intracranial hemorrhage after mild brain injury in anticoagulated patients: a multicenter retrospective study」. Scand J Trauma Resusc Emerg Med 2025. "
            "<a href='https://doi.org/10.1186/s13049-025-01337-y'>doi.org</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>Tintinalli’s Emergency Medicine: A Comprehensive Study Guide, 9th ed. — Head Trauma, Trauma in the Elderly.</li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>서울아산병원 질환백과. 「외상에 의한 뇌 손상」. "
            "<a href='https://cancer.amc.seoul.kr/asan/healthinfo/disease/diseaseDetail.do?contentId=30520'>amc.seoul.kr</a></li></ul>")
clin.append(PROMPT.format(
    "응급실 공용 ‘경증 두부손상 CT·관찰 프로토콜 카드’를 만들어 줘. "
    "① Canadian CT Head Rule 고위험 5(2시간째 GCS<15, 개방·함몰 골절 의심, 두개저 골절 징후, 구토 2회 이상, 65세 이상)와 "
    "중위험 2(역행성 기억상실 30분 초과, 위험 기전) 및 적용 제외(16세 미만, GCS<13, 와파린·출혈 질환 등), "
    "② NICE NG232 1시간 이내 7항목과 8시간 이내 4항목, 항응고제·항혈소판제 조항(아스피린 단독 제외, 8시간 내 고려, 8시간 후 내원 시 1시간 내), "
    "③ 16세 미만 기준(1시간·4시간 관찰) 요약, "
    "④ 지연성 두개내출혈 빈도(메타분석 2%, DOAC 2.43%·와파린 2.31%, 2025년 1.8~2.6%)와 예측 인자(구토 OR 4.8, 관찰 중 새 증상 OR 4.7), "
    "⑤ 입원 기준 5가지와 관찰 빈도(30분×2시간→1시간×4시간→2시간), 악화 신호, 24시간째 GCS<15일 때 재영상, "
    "⑥ 트라넥삼산 적응(GCS≤12, 2시간 내 2g), 신경외과 협진 기준, "
    "⑦ 퇴원 조건과 지시 문구(24시간 동반, 재내원 기준, 항응고제 환자 확인 시각), 3주 뒤 만성 경막하혈종 안내. "
    "각 항목에 근거(NICE NG232·CCHR·메타분석)를 표기하고 A4 양면으로 정리해 줘."))
clin.append(product(
    lead="두부 외상을 보는 날은 손 씻기가 유난히 잦습니다. CT를 보내고, 관찰 기록을 쓰고, 보호자에게 "
         "재내원 기준을 다시 설명하는 사이 손등이 먼저 갈라집니다.",
    use="진료를 마치고 손을 씻은 뒤, 세안하고 3분 안에 얇게 펴 바릅니다. 보호자에게 퇴원 지시를 설명하는 자리에서 "
        "같이 권하기도 좋습니다.",
    caution="두개내출혈로 관찰 중인 환자에게는 피부 관리보다 신경학적 관찰이 먼저입니다. 상처나 화상 부위에는 바르지 마십시오."))

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    TXT.mkdir(parents=True, exist_ok=True)
    pub_html = html_doc(P_TITLE, pub)
    clin_html = html_doc(C_TITLE, clin)
    (OUT / "pub_1214.html").write_text(pub_html, encoding="utf-8")
    (OUT / "clin_1214.html").write_text(clin_html, encoding="utf-8")
    (TXT / "body-pub-20261214.txt").write_text(to_text(pub_html), encoding="utf-8")
    (TXT / "body-clin-20261214.txt").write_text(to_text(clin_html), encoding="utf-8")
    (TXT / "tags-20261214.txt").write_text(
        "2026-12-14 『잘.의.정.바』 Day 37 태그 (각 10개, #2027 필수)\n\n"
        "*① 대중용 — 빙판길에 머리를 부딪혔을 때, 왜 48시간을 봐야 할까요*\n"
        "#빙판길낙상 #머리부딪힘 #경막하출혈 #뇌진탕 #항응고제 #119응급실 #겨울낙상 #노인낙상 #잘의정바 #2027\n\n"
        "*② 임상·전문가 칼럼 — 경증 외상성 뇌손상(mTBI) CT·관찰 기준*\n"
        "#경증외상성뇌손상 #mTBI #CanadianCTHeadRule #NICE #두부CT #항응고제 #지연성출혈 #만성경막하혈종 #잘의정바 #2027\n",
        encoding="utf-8")
    for f in ["pub_1214.html", "clin_1214.html"]:
        p = OUT / f
        print(f, p.stat().st_size)
    for f in ["body-pub-20261214.txt", "body-clin-20261214.txt", "tags-20261214.txt"]:
        p = TXT / f
        print(f, p.stat().st_size)
