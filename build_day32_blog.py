#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/9 Day 32 『잘.의.정.바』 블로그 2편 빌드 (HTML + 붙여넣기용 TXT).

대중용: 부모님 가슴 통증 — 지금 할 일과 미리 등록할 정보
임상·전문가: 급성 관상동맥 증후군의 병원 전 단계 인지와 119안심콜
"""
import re
from pathlib import Path

OUT = Path("/workspace/work/content-automation-engine/content/2026-12-09-01/publish")
RAW = "https://raw.githubusercontent.com/kst104/github.com-new/main/content/2026-12-09-01/images"

H2 = "<h2 style='font-size: 20px; font-weight: bold; color: #1e3a8a; border-left: 4px solid #3b82f6; padding-left: 12px; margin-top: 35px; margin-bottom: 15px;'>{}</h2>"
H3 = "<h3 style='font-size: 17px; font-weight: bold; color: #1f2937; margin-top: 24px; margin-bottom: 10px;'>{}</h3>"
P = "<p style='font-size: 16px; line-height: 1.8; color: #334155; margin-bottom: 12px;'>{}</p>"
EMPTY = "<p style='line-height: 1.8; margin: 0;'>&nbsp;</p>"
UL = "<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>{}</ul>"
LI = "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>{}</li>"
TD = "style='border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; line-height: 1.6; color: #334155;'"
TH = ("style='border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; background: #f1f5f9; "
      "font-weight: bold; color: #1e293b;'")
IMG = ("<p style='text-align:center; margin:22px 0 6px 0;'><img src='{src}' alt='{alt}' "
       "style='width:100%; max-width:760px; border-radius:8px;' /></p>")
CAP = "<p style='text-align:center; font-size:13px; color:#64748b; margin:0 0 18px 0;'>{}</p>"
PROMPT = ("<p style='line-height: 1.8; margin-bottom: 15px;'>&nbsp;</p>"
          "<p style=\"font-size:30px; font-weight:bold; margin:18px 0 14px 0;\">💡 오늘의 프롬프트</p>"
          "<table style='border-collapse:collapse;width:100%;border:2px solid #ff0010;'><tr>"
          "<td style='border:2px solid #ff0010;padding:14px 16px;font-size:16px;line-height:1.7;'>{}</td>"
          "</tr></table>")
PRODUCT = (
    "<h2 style='font-size:20px;font-weight:bold;margin-top:34px;'>▍함께 보면 좋은 제품</h2>"
    "<p style='font-size:16px; line-height:1.8;'>{lead}</p>"
    "<p style='font-size:16px; line-height:1.8;'>• 상품명: 이니스프리 그린티 씨드 히알루론산 보습 속건조 수분크림 80ml</p>"
    "<p style='font-size:16px; line-height:1.8;'>• 쓰는 곳: 세안 뒤 건조해진 얼굴에 수분을 채우는 보습 크림입니다. "
    "응급 상황을 겪고 난 뒤 몸과 마음이 지쳐 있을 때, 매일 반복하는 기초 관리 하나를 단순하게 정리해 두는 용도입니다.</p>"
    "<p style='font-size:16px; line-height:1.8;'>• 이 글과 함께 쓰는 법: 겨울에는 실내 난방으로 피부가 더 건조해집니다. "
    "세안 후 3분 안에 얇게 펴 바르면 당김이 덜합니다.</p>"
    "<p style='font-size:16px; line-height:1.8;'>• 주의: 상처·발진·화상 부위에는 바르지 마십시오. "
    "가려움이나 붉어짐이 생기면 사용을 멈추고 진료를 받으십시오.</p>"
    "<p style='font-size:16px;'><a href='https://naver.me/5nhmDgab' target='_blank' "
    "style='color:#2563eb;text-decoration:underline;'>네이버에서 이니스프리 그린티 씨드 크림 보기</a></p>"
    "<p style='font-size:16px;'><a href='https://cshop.naver.com/geongtae_shop' target='_blank' "
    "style='color:#2563eb;text-decoration:underline;'>크리에이터샵: 겅태 크리에이터샵</a></p>"
    "<p style='font-size:16px; line-height:1.8;'>이 링크를 통해 구매가 발생하면 네이버 쇼핑 커넥트 활동의 일환으로 수수료를 제공받습니다.</p>")


def author_box(extra=""):
    return ("<div style='background: #f8fafc; border-left: 4px solid #64748b; padding: 14px 18px; margin: 20px 0; "
            "border-radius: 4px; color: #334155; font-size: 15px; line-height: 1.7;'>"
            "<p style='margin: 0;'><b>저자</b>: 겅태(의학과 경제학에 관심많은)</p>" + extra + "</div>")


def table(headers, rows):
    # 머리글도 <td> + 굵게/배경으로 둔다 — 티스토리·네이버 편집기 붙여넣기에서 <th>가 표 밖으로 빠지는 문제 회피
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
P_TITLE = "부모님 가슴 통증, 지금 무엇부터 해야 할까요? 119와 119안심콜 준비 8가지"
pub = []
pub.append(author_box())
pub.append(H2.format("💡 현장 리포트: 새벽 세 시, 여섯 시간 늦은 도착"))
pub.append(EMPTY)
pub.append(P.format("응급실에서 자주 보는 장면이 있습니다. 딸이 어머니를 모시고 들어오면서 이렇게 말합니다. "
                    "\"저녁 아홉 시부터 가슴이 조이셨는데, 자면 낫겠지 하셨대요. 자다 깨서도 아프다고 해서 왔어요.\" "
                    "그때는 이미 여섯 시간이 지난 뒤입니다."))
pub.append(P.format("가슴 통증에서 시간은 기록으로 남습니다. 언제 시작했는지, 그때 무엇을 했는지, 언제 도착했는지가 "
                    "치료 방침을 가르는 자료가 됩니다. 반대로 말하면, 집에서 보낸 시간은 아무 기록도 남기지 못합니다."))
pub.append(P.format("이 글은 심근경색이 무엇인지 설명하는 글보다, <b>그날 밤 처음 오 분에 무엇을 하는지</b>에 대한 글입니다. "
                    "지금 아픈 상황에서 할 일과, 아프지 않을 때 미리 해 둘 일을 나눠서 정리했습니다."))
pub.append(img("day32_pub1_chest_signal", "가슴 압박감, 턱·목·왼팔 통증, 식은땀과 창백이 심근경색의 조기 신호입니다",
               "가슴이 조이는 느낌, 턱과 왼팔의 통증, 식은땀은 함께 오는 경우가 많습니다"))

pub.append(H2.format("1. '체한 것 같다'는 말 뒤에 숨은 신호들"))
pub.append(EMPTY)
pub.append(P.format("질병관리청 국가건강정보포털은 심근경색증의 조기증상을 세 가지로 정리합니다. 첫째, 갑자기 가슴에 "
                    "심한 통증이나 압박감, 짓누르는 느낌이 생기는 경우. 둘째, 갑자기 턱·목·어깨·왼쪽 팔 등에 통증이나 "
                    "불편감이 생기고 숨이 많이 차는 경우. 셋째, 갑자기 안색이 창백해지고 식은땀을 흘리며 의식이 혼돈되는 경우입니다."))
pub.append(P.format("문제는 이 세 가지가 늘 교과서처럼 오지 않는다는 점입니다. 어르신들은 가슴이 아프다고 말하는 대신 "
                    "\"명치가 답답하다\", \"소화가 안 된다\", \"어깨가 무겁다\", \"기운이 없다\"고 표현합니다. "
                    "특히 당뇨가 있는 분은 통증을 둔하게 느끼는 경우가 있어, 아픈 느낌보다 숨참이나 식은땀이 먼저 나타나기도 합니다."))
pub.append(table(
    ["가족이 흔히 하는 말", "그 말 뒤에 있을 수 있는 것", "그때 확인할 것"],
    [["\"체한 것 같아요\"", "명치·상복부로 표현되는 심장 통증", "식은땀, 숨참, 창백함이 함께 있는지"],
     ["\"어깨가 아파요\"", "왼쪽 어깨·팔로 퍼지는 통증", "팔을 움직일 때만 아픈지, 가만히 있어도 아픈지"],
     ["\"기운이 없어요\"", "고령·당뇨에서의 비전형 발현", "말이 느려지거나 식은땀이 나는지"],
     ["\"잠깐 아팠다가 괜찮아졌어요\"", "불안정 협심증 가능성", "언제, 얼마나 오래, 무엇을 하다가 아팠는지"]]))
pub.append(P.format("중요한 것은 통증의 위치보다 <b>양상</b>입니다. 조이거나 짓누르는 느낌인지, 가만히 있어도 아픈지, "
                    "식은땀이나 숨참이 같이 오는지. 이 세 가지만 확인해도 판단이 달라집니다."))

pub.append(H2.format("2. 그 순간 할 일: 119, 운전대, 그리고 기다림"))
pub.append(EMPTY)
pub.append(P.format("질병관리청은 대응 요령을 네 가지로 안내합니다. ① 즉시 119에 신고하고 병원 이송을 요청한다. "
                    "② 환자가 직접 운전하는 것은 위험하다, 가족이 올 때까지 기다리지 않는다. "
                    "③ 야간이나 주말이라고 외래 진료를 기다리지 말고 응급실로 간다. "
                    "④ 의식을 잃으면 주변에 도움을 요청하고 심폐소생술을 시작하며 자동심장충격기를 활용한다."))
pub.append(P.format("여기서 가장 자주 어기는 것이 두 번째입니다. \"병원이 가까우니까 내가 모시고 가겠다\"는 판단입니다. "
                    "가까운 거리라도 이동 중에 상황이 나빠질 수 있고, 그때 운전자는 손을 쓸 수 없습니다. "
                    "구급차는 이송하는 동안에도 맥박과 심전도를 확인하고 응급처치를 이어갈 수 있습니다."))
pub.append(table(
    ["그 순간 하지 말 것", "대신 할 것"],
    [["환자를 태우고 직접 운전", "119에 신고하고 구급차를 기다림"],
     ["\"가족이 오면 같이 가자\"며 대기", "기다리지 말고 119 이송 요청"],
     ["\"밤이라 외래가 안 열어서\" 다음 날까지 대기", "야간·주말에도 응급실로 바로"],
     ["\"지나가겠지\" 하며 시간 보내기", "증상 시작 시각을 적고 119에 전달"],
     ["아픈 사람을 세워 걷게 하거나 계단을 오르게 함", "가능한 한 움직이지 않게 하고 안정"]]))

pub.append(H2.format("3. 119에 말할 것: 시작 시각, 지병, 먹는 약"))
pub.append(EMPTY)
pub.append(P.format("신고할 때 \"가슴이 아파요\"만 말하면 출동은 되지만, 병원에 도착한 뒤 다시 같은 이야기를 처음부터 해야 합니다. "
                    "질병관리청은 증상 시작 시간, 기저질환 여부, 복용약 정보를 119에 정확히 전달하라고 안내합니다. "
                    "이 세 가지는 병원에서도 그대로 쓰이는 정보입니다."))
pub.append(P.format("가장 자주 빠지는 것이 <b>시작 시각</b>입니다. \"아까부터\"가 아니라 \"저녁 아홉 시쯤\"처럼 시각으로 말할 수 있어야 합니다. "
                    "가족이 대신 말하게 될 수도 있으니, 평소에 부모님과 이런 대화를 나눠 두면 도움이 됩니다."))
pub.append(table(
    ["전할 정보", "어떻게 준비해 두면 좋은가"],
    [["증상 시작 시각", "휴대전화 시계를 보고 그때 바로 가족에게 문자로 남기기"],
     ["지병(고혈압·당뇨·심장질환 등)", "병원 진단명을 그대로, 최근 입원·수술 이력까지"],
     ["먹는 약", "약 봉투나 약통 사진을 휴대전화에 저장, 이름을 그대로 읽기"],
     ["보호자 연락처", "휴대전화 잠금 화면의 응급 정보나 지갑 메모에 기재"],
     ["지금 있는 주소", "건물 이름과 동·호수까지, 야간에는 큰 길 기준으로 설명"]]))
pub.append(P.format("약 이름은 특히 중요합니다. 혈압약, 당뇨약, 혈전 관련 약을 먹고 있는지에 따라 처치가 달라집니다. "
                    "기억으로 말하기 어려우면 약 봉투 사진이 가장 확실합니다."))

pub.append(H2.format("4. 미리 해 두는 일: 119안심콜, 자녀가 대신 등록할 수 있습니다"))
pub.append(EMPTY)
pub.append(P.format("지금 아플 때 할 일이 119 신고라면, 아프지 않을 때 할 일은 <b>119안심콜</b> 등록입니다. "
                    "소방청은 2008년 9월 10일부터 전국에서 119안심콜 서비스를 운영하고 있습니다. "
                    "질병자, 장애인, 독거노인처럼 스스로 신고가 어려운 사람의 정보를 미리 데이터베이스에 등록해 두고, "
                    "신고가 들어왔을 때 상황실과 출동대가 그 정보를 참고하는 방식입니다."))
pub.append(P.format("등록은 본인만 하는 것이 아닙니다. 소방청은 보호자나 자녀 같은 대리인도 등록할 수 있다고 안내합니다. "
                    "부모님이 스스로 신청하기 어려워하면 자녀가 대리인으로 등록하면 됩니다. 절차는 119안전신고센터에서 "
                    "119안심콜 서비스를 선택하고, 약관 동의와 문자 인증을 거쳐 인적사항과 질병 정보를 입력하는 순서입니다. "
                    "서비스는 무료입니다."))
pub.append(img("day32_pub3_safecall", "119안심콜은 지병과 복용약, 보호자 연락처를 미리 등록해 두는 무료 서비스입니다",
               "119안심콜은 지병·복용약·보호자 연락처를 미리 등록해 두는 서비스입니다"))
pub.append(table(
    ["등록 항목", "준비물과 요령"],
    [["주소·전화번호", "실거주지 기준으로. 요양병원·요양원에 계시면 그 주소로"],
     ["과거 질환·수술 이력", "진단명 그대로. 최근 5년 이내 수술 여부 포함"],
     ["현재 질환", "고혈압·당뇨·심장질환·신장질환 등 관리 중인 질환"],
     ["복용 약물", "약 이름 그대로. 한글 이름과 용량을 함께"],
     ["보호자·도우미 연락처", "자녀, 형제, 요양보호사 등 실제로 연락이 닿는 번호"]]))
pub.append(P.format("등록할 때 꼭 기억해야 할 주의사항이 세 가지 있습니다. 첫째, <b>등록한 그 전화번호로 신고해야</b> "
                    "상황실과 출동대가 등록 정보를 확인할 수 있습니다. 부모님 명의가 아니라 자녀 휴대전화로 등록해 두고 "
                    "자녀가 신고하는 식이 되면 정보가 연결되지 않을 수 있습니다. 둘째, 등록 정보는 어디까지나 참고 자료입니다. "
                    "그 정보만으로 판단하지 않으므로, 신고할 때 병력과 약을 말로 다시 알려야 합니다. 셋째, 병력이나 주소, "
                    "전화번호가 바뀌면 본인이나 대리인이 직접 변경 등록해야 합니다."))
pub.append(red_box("<b>119안심콜은 119 신고를 대신하지 않습니다.</b> 등록이 되어 있어도, 아플 때 직접 신고하지 않으면 "
                   "아무 일도 일어나지 않습니다. 등록은 '미리 적어 둔 메모'이고, 신고는 '그 메모를 쓰는 행동'입니다."))

pub.append(H2.format("5. 의식을 잃었다면: 119와 가슴압박"))
pub.append(EMPTY)
pub.append(P.format("가슴 통증을 호소하던 사람이 갑자기 쓰러지는 경우가 있습니다. 이때 순서는 단순합니다. "
                    "어깨를 두드려 반응을 확인하고, 반응이 없으면 즉시 119에 신고한 뒤 심폐소생술을 시작합니다. "
                    "질병관리청도 의식을 잃은 경우 주변에 도움을 요청하고 심폐소생술을 시작하며 자동심장충격기를 "
                    "활용하라고 안내합니다."))
pub.append(P.format("신고할 때는 휴대전화를 스피커폰으로 바꿔 두십시오. 상황실에서 압박 위치와 속도를 말로 안내합니다. "
                    "가슴 중앙을 손바닥으로 누르고, 분당 100~120회 속도로 리듬을 유지합니다. "
                    "자동심장충격기가 가까이 있으면 가져오게 하고, 기기가 도착하면 음성 안내를 따르면 됩니다."))
pub.append(img("day32_pub4_cpr", "쓰러진 사람의 어깨를 두드려 반응이 없으면 119 신고 후 즉시 가슴압박을 시작합니다",
               "반응이 없으면 119 신고와 가슴압박을 동시에 시작합니다"))

pub.append(H2.format("6. 하지 말아야 할 것: 약과 '지나가겠지'"))
pub.append(EMPTY)
pub.append(P.format("집에서 가장 위험한 판단은 두 가지입니다. 하나는 \"지나가겠지\"이고, 다른 하나는 약부터 찾는 것입니다. "
                    "질병관리청은 증상이 단순히 지나갈 것으로 생각하지 말라고 분명히 안내합니다. "
                    "가슴 통증이 몇 분 만에 사라졌다면 더 조심해야 합니다. 사라진 통증은 끝난 사건이 아니라 "
                    "다음 통증을 예고하는 신호일 수 있습니다."))
pub.append(P.format("아스피린이나 니트로글리세린을 임의로 먹이는 일도 권하지 않습니다. 처방받아 가지고 있는 약이라도 "
                    "복용 여부는 의료진의 판단이 필요합니다. 출혈 위험이 있거나 다른 질환(대동맥 질환 등)이 있으면 "
                    "같은 약이 해가 될 수 있기 때문입니다. 119에 신고한 뒤, 지금 먹는 약이 무엇인지 알려 주는 것으로 충분합니다."))

pub.append(H2.format("7. 오늘 부모님 댁에서 할 수 있는 세 가지"))
pub.append(EMPTY)
pub.append(P.format("아프지 않을 때 해 두는 일은 크게 어렵지 않습니다. 30분이면 끝나는 세 가지를 권합니다."))
pub.append(UL.format(
    LI.format("<b>약 봉투 사진 찍기.</b> 부모님이 드시는 약을 한 장에 모아 찍어 두고, 가족 단체방에 올려 둡니다. "
              "이름과 용량이 보이게 찍으면 응급실에서 그대로 쓸 수 있습니다.")
    + LI.format("<b>119안심콜 등록하기.</b> 자녀가 대리인으로 등록하고, 등록에 쓴 번호를 가족이 함께 기억합니다. "
                "등록 정보가 바뀌면 바로 수정합니다.")
    + LI.format("<b>응급 연락처 붙이기.</b> 냉장고나 현관 안쪽에 자녀 번호, 지병, 복용약을 적은 종이를 붙입니다. "
                "휴대전화가 잠겨 있어도 눈에 보이는 정보가 있습니다.")))

pub.append(H2.format("8. 정리: 준비 8가지"))
pub.append(EMPTY)
pub.append(P.format("오늘 이야기를 여덟 줄로 줄이면 이렇습니다. 이 여덟 가지가 그대로 제목의 '준비 8가지'입니다."))
pub.append(table(
    ["번호", "할 일", "근거"],
    [["1", "가슴 압박감·조임은 즉시 119 신고", "질병관리청 조기증상 ①, 대응 요령 ①"],
     ["2", "턱·목·어깨·왼팔 통증과 숨참도 같은 신호로 보기", "질병관리청 조기증상 ②"],
     ["3", "식은땀·창백·의식 혼돈은 기다리지 않기", "질병관리청 조기증상 ③"],
     ["4", "직접 운전 금지, 가족을 기다리지 않기", "질병관리청 대응 요령 ②"],
     ["5", "밤·주말에도 외래 대신 응급실", "질병관리청 대응 요령 ③"],
     ["6", "증상 시작 시각·지병·복용약을 119에 전달", "질병관리청 대응 요령 ②"],
     ["7", "의식이 없으면 119 신고와 심폐소생술·자동심장충격기", "질병관리청 대응 요령 ④"],
     ["8", "평소에 119안심콜에 지병·복용약·보호자 연락처 등록", "소방청 119안심콜 서비스"]]))
pub.append(P.format("마지막으로 한 가지만 덧붙이겠습니다. 부모님은 자식에게 아픈 이야기를 미루는 경우가 많습니다. "
                    "\"병원비가 걱정된다\", \"바쁜데 부를 수 없다\"는 마음이 먼저 듭니다. "
                    "그래서 \"아프면 무조건 119 부르자\"는 말을 평소에 해 두는 것이 실제로 도움이 됩니다. "
                    "허탕을 쳐도 괜찮다고, 그것이 이 집의 규칙이라고 말해 두십시오."))
pub.append(PROMPT.format(
    "우리 집 '부모님 가슴 통증 대응 카드'를 만들어 줘. ① 지금 아플 때(즉시 119, 직접 운전 금지, 가족 기다리지 않기, "
    "야간·주말도 응급실, 의식 없으면 심폐소생술), ② 119에 전할 것(시작 시각·지병·복용약·주소·보호자 연락처), "
    "③ 미리 해 둘 것(119안심콜 대리 등록 항목, 등록한 번호로 신고, 바뀌면 변경 등록), "
    "④ 하지 말 것(지나가겠지, 약 임의 복용, 직접 운전). A4 한 장 표로 만들고 맨 아래에 "
    "'119안심콜은 신고를 대신하지 않습니다'를 굵게 넣어 줘."))
pub.append(PRODUCT.format(lead="응급 상황을 겪고 나면 며칠은 몸도 마음도 지칩니다. 그런 날일수록 매일 하는 일은 단순해야 합니다."))

# ------------------------------------------------------------------ 임상
C_TITLE = "급성 관상동맥 증후군, 응급실 밖에서 무엇을 먼저 볼까요? 비전형 증상과 119안심콜의 한계"
clin = []
clin.append(author_box(
    "<p style='margin: 0;'><b>발행처</b>: 닥터 K 임상 의학 리뷰 (Doctor K Clinical Review Series)</p>"
    "<p style='margin: 0;'><b>기획 분류</b>: 의학·건강 (급성 흉통·응급 이송 기획)</p>"
    "<p style='margin: 0;'><b>참고 문헌</b>: 질병관리청 국가건강정보포털 「응급 상황 발생 시, 이렇게 대처하세요!」; "
    "소방청 「119안심콜 서비스」; Tintinalli's Emergency Medicine(9th ed.) 흉통·급성 관상동맥 증후군·급성 대동맥 증후군 절; "
    "2023 ESC ACS 지침; 내부 위키 kst104/wikiwi 「ACS 프로토콜」·「야간 흉통의 감별」</p>"))
clin.append(H2.format("서론: 결과를 가르는 시간은 응급실 밖에서 흐른다"))
clin.append(EMPTY)
clin.append(P.format("급성 관상동맥 증후군(ACS)의 예후를 결정하는 변수는 여러 가지지만, 그중에서도 병원 전 단계에서 "
                    "결정되는 것이 두 가지 있습니다. <b>증상 시작에서 재관류까지의 총 시간</b>과 "
                    "<b>어느 병원으로 이송되는가</b>입니다."))
clin.append(P.format("병원 도착 후 문-풍선 시간(door-to-balloon, D2B) 90분 이내라는 목표는 잘 알려져 있습니다. "
                    "그러나 총 허혈 시간(total ischemic time)은 증상 발생 시점부터 계산합니다. "
                    "환자가 집에서 보낸 여섯 시간은 D2B 90분을 아무리 지켜도 되돌릴 수 없는 시간입니다. "
                    "그래서 응급실 밖에서 일하는 사람에게 필요한 것은 감별 진단의 완결이 아니라, "
                    "<b>위험한 환자를 빨리 위험한 환자로 인식하고, 정보를 갖춰, 맞는 병원으로 보내는 일</b>입니다."))
clin.append(P.format("이 글은 질병관리청의 대국민 안내문과 내부 위키의 ACS 프로토콜, Tintinalli의 흉통·ACS 장을 축으로 "
                    "병원 전 단계의 판단을 정리하고, 119안심콜 데이터베이스가 실제로 어디까지 작동하는지와 그 한계를 함께 적었습니다. "
                    "야간 흉통의 감별(역류성 식도염·협심증·대동맥 증후군)은 12월 2일 칼럼에서 다뤘으므로, "
                    "여기서는 ACS 인지와 이송 준비에 초점을 둡니다."))
clin.append(img("day32_clin1_d2b", "증상 발생부터 재관류까지의 시간이 예후를 결정하고, 내원 10분 내 12유도 심전도가 첫 관문입니다",
               "D2B 90분은 병원 도착 후의 목표이고, 총 허혈 시간은 증상 발생부터 계산합니다"))

clin.append(H2.format("1. 인지: 전형 증상과 비전형 증상의 실제 비율"))
clin.append(EMPTY)
clin.append(P.format("교과서적 ACS 증상은 흉골 후방의 압박감, 조임, 짓누름이며 좌측 팔·턱·어깨로 방사됩니다. "
                    "그러나 흉통의 위치 자체는 감별력이 낮습니다. 내부 위키 정리에 따르면 심근허혈의 30~40%가 "
                    "명치나 상복부로 표현됩니다. 위치만으로 위험도를 낮게 평가하면 놓치는 환자가 생깁니다."))
clin.append(P.format("비전형 발현이 흔한 군은 명확합니다. 당뇨, 만성신질환, 고령, 여성입니다. "
                    "이들에서는 흉통 대신 호흡곤란, 소화불량, 피로, 실신으로 발현할 수 있습니다. "
                    "특히 고령에서는 \"평소보다 기운이 없다\"는 보호자의 진술이 유일한 단서인 경우가 있습니다."))
clin.append(P.format("감별력을 높이는 축은 증상의 성질보다 <b>시간 구조</b>입니다. 지속 시간, 최고조에 도달하는 속도, "
                    "유발·완화 요인, 역치의 변화를 묻습니다. 20분 이상 지속되는 안정 시 흉통, 최근 2개월 내 새로 생긴 "
                    "흉통, 기존 협심증의 빈도·강도 증가는 모두 불안정 협심증의 정의에 들어갑니다."))
clin.append(table(
    ["축", "ACS를 시사하는 소견", "감별에서 주의할 소견"],
    [["지속 시간", "20분 이상 지속되는 안정 시 통증", "수십 분~수 시간 기복하면 위식도역류 가능성"],
     ["최고조 도달", "수 분에 걸쳐 점진적으로 심해짐", "1~2초에 찢어지듯 최고조 → 대동맥 증후군"],
     ["유발·완화", "운동·추위·식후 유발, 안정·니트로글리세린에 완화", "누우면 악화, 앉으면 완화 → 역류"],
     ["역치 변화", "같은 활동에 더 쉽게 아픔", "PPI 반응이 좋아도 ACS 배제 근거는 아님"],
     ["동반 증상", "식은땀, 오심, 호흡곤란, 실신", "정상 ECG 31%(대동맥 박리), 흉부 X선 정상 12~37%"]]))
clin.append(P.format("표의 마지막 줄이 임상에서 가장 위험한 지점입니다. 대동맥 박리는 정상 심전도를 보이는 경우가 적지 않고, "
                    "ACS로 오인해 헤파린이나 혈전용해제를 투여하면 사망률과 이환율이 약 두 배로 올라갑니다. "
                    "양팔 혈압 차 20mmHg 이상, 통증 부위의 이동, 신경학적 결손은 박리를 시사하는 단서입니다. "
                    "항혈전 치료 전에 박리를 배제하는 순서를 지키는 것이 원칙입니다."))

clin.append(H2.format("2. 현장에서 확보해야 할 세 가지 정보"))
clin.append(EMPTY)
clin.append(P.format("이송 중에 확보할 정보는 많지 않습니다. 세 가지만 정확하면 병원의 첫 10분이 달라집니다."))
clin.append(UL.format(
    LI.format("<b>증상 시작 시각.</b> \"아까부터\"가 아니라 시각으로. 마지막으로 정상이었던 시각과 최고조에 이른 시각을 함께. "
              "혈전용해 적응 여부와 재관류 전략의 출발점입니다.")
    + LI.format("<b>기저질환과 최근 병력.</b> 고혈압·당뇨·이상지질혈증·심장질환·신질환, 최근 입원과 수술, 출혈 병력.")
    + LI.format("<b>복용약.</b> 항혈소판제·항응고제 복용 여부는 처치 선택을 바꿉니다. "
                "PDE5 억제제 복용은 니트로글리세린 금기와 직결됩니다.")))
clin.append(P.format("여기에 하나를 더 붙이면 <b>이송 병원의 재관류 가능 여부</b>입니다. 증상 시작 시간과 ST 상승 여부가 "
                    "확인되면, 경피적 관상동맥 중재술이 가능한 병원으로 곧장 가는 것이 원칙입니다. "
                    "가까운 병원으로 갔다가 다시 전원하는 동안 시간이 두 번 흐릅니다."))

clin.append(H2.format("3. 119안심콜: 작동하는 방식과 작동하지 않는 지점"))
clin.append(EMPTY)
clin.append(P.format("119안심콜은 소방청이 2008년 9월 10일부터 전국에서 운영하는 사전 등록 서비스입니다. "
                    "질병자, 장애인, 독거노인 등 요구호자의 정보를 미리 데이터베이스에 등록하고, "
                    "신고가 접수되면 119상황실과 출동대가 그 정보를 참고합니다. 무료이고, 본인뿐 아니라 보호자나 자녀 같은 "
                    "대리인도 등록할 수 있습니다."))
clin.append(P.format("작동하는 지점은 분명합니다. 의사소통이 어려운 환자, 반복 입원 환자, 독거 고령자에서 "
                    "병력과 복용약을 현장에서 다시 캐묻는 시간을 줄여 줍니다. "
                    "특히 야간에 보호자가 없거나, 환자가 의식이 저하되어 말을 못 하는 상황에서 가치가 큽니다."))
clin.append(P.format("작동하지 않는 지점도 분명히 해 둘 필요가 있습니다. 첫째, <b>등록된 전화번호로 신고해야만</b> "
                    "정보가 조회됩니다. 자녀 번호로 등록해 두고 이웃이 다른 번호로 신고하면 연결되지 않습니다. "
                    "둘째, 등록 정보는 참고 자료이며 진단을 대체하지 않습니다. 셋째, 병력·주소·전화번호가 바뀌면 "
                    "본인이나 대리인이 변경 등록해야 합니다. 넷째, 등록은 수동적입니다. 환자가 신고하지 못하면 "
                    "주변 사람이 신고해야 작동합니다."))
clin.append(table(
    ["상황", "안심콜이 하는 일", "임상의가 함께 준비할 것"],
    [["의사소통 곤란(치매·실어증)", "등록된 병력·복용약 조회", "보호자 연락처와 평소 기능 상태를 등록 정보와 일치시키기"],
     ["독거 고령자", "주소·지병·보호자 정보 제공", "야간 연락 가능한 보호자 번호 최신화"],
     ["반복 입원 환자", "최근 질환·수술 이력 참고", "퇴원 시 변경 등록을 보호자에게 안내"],
     ["보호자가 대신 신고", "등록 번호 일치 시에만 조회", "등록에 쓴 번호를 가족이 공유"]]))
clin.append(P.format("고위험군 보호자에게 등록을 권하는 기준은 실무적으로 이렇게 잡을 수 있습니다. 고혈압·당뇨·이상지질혈증 중 "
                    "두 가지 이상을 가진 50대 이상, 심장질환 또는 뇌졸중 병력, 최근 1년 내 입원, 독거 또는 주간 단독 생활. "
                    "이 중 하나에 해당하면 등록을 권할 만합니다."))

clin.append(H2.format("4. 응급실 도착 후 첫 10분"))
clin.append(EMPTY)
clin.append(P.format("병원 전 단계의 준비는 응급실의 첫 10분으로 이어집니다. 내부 위키의 ACS 프로토콜과 2023 ESC 지침을 "
                    "기준으로 하면 순서는 다음과 같습니다."))
clin.append(table(
    ["단계", "내용", "주의점"],
    [["도착 즉시", "모니터·정맥로·12유도 ECG·SpO2", "ECG는 도착 10분 이내 판독"],
     ["ECG 해석", "ST 상승 ≥2mm → STEMI", "ST 상승 없어도 임상상 ACS면 연속 troponin"],
     ["troponin", "hs-troponin 0/1h 또는 0/2h 연속", "증상 3시간 이내 단일 정상은 배제 근거가 아님"],
     ["항혈소판", "아스피린 300mg 씹어서 복용 + P2Y12 억제제 로딩", "대동맥 박리 배제 전에는 항혈전 금기"],
     ["산소", "SpO2 <90%에서만 투여", "과산소는 해로울 수 있음"],
     ["재관류", "STEMI면 D2B ≤90분, 중재술 가능 병원 활성화", "전원 시 총 허혈 시간으로 재계산"]]))
clin.append(P.format("NSTEMI·불안정 협심증에서는 GRACE 점수로 침습 전략 시점을 나눕니다. 140 초과면 24시간 이내, "
                    "109~140이면 72시간 이내, 109 미만이면 비침습 검사 후 결정이 일반적입니다. "
                    "반복 흉통, 혈역학 불안정, 심부전 동반, troponin 현저 상승, 새로운 ST 하강은 고위험 징후입니다."))
clin.append(red_box("<b>이송 판단의 핵심:</b> 20분 이상 지속되는 흉통, 식은땀·창백, 호흡곤란, 실신, 턱·목·왼팔 방사통 "
                   "중 하나라도 있으면 119 이송이 우선입니다. 환자 본인의 차량 운전이나 보호자 운전은 이송 중 "
                   "심정지에 대응할 수 없으므로 권하지 않습니다."))

clin.append(H2.format("5. 퇴원과 외래에서 되풀이할 문장"))
clin.append(EMPTY)
clin.append(P.format("입원 치료가 끝난 뒤에도 같은 일이 반복되지 않으려면, 퇴원 교육이 병원 전 단계의 언어와 같아야 합니다. "
                    "환자와 보호자에게 남길 문장은 세 개면 충분합니다."))
clin.append(UL.format(
    LI.format("<b>\"증상 시작 시각을 적어 두세요.\"</b> 다음에 아플 때 가장 먼저 필요한 정보입니다.")
    + LI.format("<b>\"20분 넘게 아프거나 식은땀이 나면 119입니다.\"</b> 참고 기다리는 시간을 줄이는 문장입니다.")
    + LI.format("<b>\"등록한 번호로 신고해야 안심콜이 작동합니다.\"</b> 등록과 신고를 같은 행동으로 묶어 두는 문장입니다.")))
clin.append(P.format("12월 2일 칼럼에서 적었듯이, 흉통에서 ACS를 배제한 뒤에도 40대 후반 이후 처음 생긴 흉통이나 양상 변화가 있으면 "
                    "원인을 하나로 단정하지 않는 것이 안전합니다. 귀가 후 24~48시간 내 ECG와 troponin 재확인을 권하는 이유도 같습니다."))

clin.append(H2.format("참고 문헌"))
clin.append(EMPTY)
clin.append("<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>질병관리청 국가건강정보포털. "
            "「혈압·혈당이 높다면? 지금부터 관리하세요!」 중 응급 상황 발생 시 대처(이달의 건강정보 2025-08). "
            "<a href='https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=124'>health.kdca.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>소방청. 119안심콜 서비스. "
            "<a href='https://www.nfa.go.kr/nfa/safetyinfo/emergencyservice/urelaxcallservice'>nfa.go.kr</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>소방청 공식 블로그. 「119안심콜 서비스의 모든 것」(2025.2.17.). "
            "<a href='https://blog.naver.com/safeppy/223763336291'>blog.naver.com/safeppy</a></li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>Tintinalli JE, et al. Tintinalli's Emergency Medicine: "
            "A Comprehensive Study Guide. 9th ed. McGraw-Hill. Chest Pain, Acute Coronary Syndromes, Acute Aortic Syndromes 절.</li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>2023 ESC Guidelines for the management of acute coronary syndromes. "
            "European Heart Journal.</li>"
            "<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>내부 위키 kst104/wikiwi. 「급성관상동맥증후군(ACS) 프로토콜」, "
            "「야간 흉통의 감별: 역류성 식도염, 협심증, 급성 대동맥 증후군」.</li></ul>")
clin.append(PROMPT.format(
    "응급실·구급대용 'ACS 병원 전 단계 체크리스트'를 만들어 줘. ① 인지(전형·비전형, 당뇨·고령·여성·CKD), "
    "② 시간 구조(지속 시간·최고조 속도·유발 요인·역치 변화), ③ 현장 확보 정보(증상 시작 시각·기저질환·복용약·재관류 병원 여부), "
    "④ 이송 금기(환자 직접 운전·보호자 운전), ⑤ 119안심콜 한계(등록 번호로만 조회·참고 정보·변경 등록), "
    "⑥ 도착 후 10분(ECG·troponin 0/1h·아스피린 300mg·산소 기준). 각 항목에 근거(Tintinalli 9판·2023 ESC·질병관리청·소방청)를 표기해 "
    "A4 한 장으로 정리해 줘."))

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    pub_html = html_doc(P_TITLE, pub)
    clin_html = html_doc(C_TITLE, clin)
    (OUT / "pub.html").write_text(pub_html, encoding="utf-8")
    (OUT / "clin.html").write_text(clin_html, encoding="utf-8")
    (OUT / "body-pub-20261209.txt").write_text(to_text(pub_html), encoding="utf-8")
    (OUT / "body-clin-20261209.txt").write_text(to_text(clin_html), encoding="utf-8")
    (OUT / "tags-20261209.txt").write_text(
        "2026-12-09 『잘.의.정.바』 Day 32 태그 (2027-01-31까지 #2027 필수)\n\n"
        "*① 대중용 — 부모님 가슴 통증, 119와 119안심콜 준비*\n"
        "(네이버 11개) #흉통 #심근경색 #심근경색증상 #119 #119안심콜 #응급실 #식은땀 #부모님건강 #응급대처 #잘의정바 #2027\n"
        "(티스토리 10개) 흉통, 심근경색, 심근경색증상, 119, 119안심콜, 응급실, 식은땀, 부모님건강, 잘의정바, 2027\n\n"
        "*② 임상·전문가 칼럼 — ACS 병원 전 단계 인지와 119안심콜의 한계*\n"
        "(네이버 11개) #급성관상동맥증후군 #심근경색 #비전형증상 #119안심콜 #관상동맥 #재관류 #흉통감별 #응급의학 #D2B #잘의정바 #2027\n"
        "(티스토리 10개) 급성관상동맥증후군, 심근경색, 비전형증상, 119안심콜, 관상동맥, 재관류, 흉통감별, 응급의학, 잘의정바, 2027\n",
        encoding="utf-8")
    for f in ["pub.html", "clin.html", "body-pub-20261209.txt", "body-clin-20261209.txt"]:
        p = OUT / f
        print(f, p.stat().st_size)
