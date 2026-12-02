#!/usr/bin/env python3
"""Day 26(2026-12-03) 네이버 블로그 발행용 HTML 2편 생성.

- 입력: content/2026-12-03-01/post.md, clinical/clinical_column.md
- 출력: content/2026-12-03-01/publish/pub.html, clin.html
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DAY = ROOT / "content" / "2026-12-03-01"
RAW = "https://raw.githubusercontent.com/kst104/github.com-new/main/content/2026-12-03-01/images_v2/"

P_STYLE = "font-size: 16px; line-height: 1.8; color: #334155; margin-bottom: 12px;"
H2_STYLE = ("font-size: 20px; font-weight: bold; color: #1e3a8a; border-left: 4px solid #3b82f6; "
            "padding-left: 12px; margin-top: 35px; margin-bottom: 15px;")
H3_STYLE = "font-size: 17px; font-weight: bold; color: #1f2937; margin-top: 24px; margin-bottom: 10px;"
TD_STYLE = "border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; line-height: 1.6; color: #334155;"
TH_STYLE = "border: 1px solid #cbd5e1; padding: 8px 10px; font-size: 14px; background: #f1f5f9; font-weight: bold; color: #1e293b;"


def inline(txt: str) -> str:
    txt = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", txt)
    txt = re.sub(r"`(.+?)`", r"<code>\1</code>", txt)
    return txt


def convert(md: str) -> str:
    lines = md.split("\n")
    out: list[str] = []
    gap = "<p style='line-height: 1.8; margin: 0;'>&nbsp;</p>"

    def push(block: str, space: bool = True) -> None:
        out.append(block)
        if space:
            out.append(gap)

    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("# "):
            i += 1
            continue
        if ln.startswith("## "):
            push(f"<h2 style='{H2_STYLE}'>{inline(ln[3:].strip())}</h2>")
            i += 1
            continue
        if ln.startswith("### "):
            push(f"<h3 style='{H3_STYLE}'>{inline(ln[4:].strip())}</h3>")
            i += 1
            continue
        m = re.match(r"\[\[IMG:(.+?)\|(.+?)\]\]", ln.strip())
        if m:
            name, cap = m.group(1), m.group(2)
            push(
                "<p style='text-align:center; margin:22px 0 6px 0;'>"
                f"<img src='{RAW}{name}' alt='{cap}' style='width:100%; max-width:760px; border-radius:8px;' /></p>"
            )
            push(f"<p style='text-align:center; font-size:13px; color:#64748b; margin:0 0 18px 0;'>{cap}</p>")
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            body = rows[2:] if len(rows) > 1 and set(rows[1][0]) <= set("-: ") else rows[1:]
            head = rows[0]
            html = ["<table style='border-collapse: collapse; width: 100%; margin: 16px 0 20px 0;'>"]
            html.append("<tr>" + "".join(f"<th style='{TH_STYLE}'>{inline(c)}</th>" for c in head) + "</tr>")
            for r in body:
                html.append("<tr>" + "".join(f"<td style='{TD_STYLE}'>{inline(c)}</td>" for c in r) + "</tr>")
            html.append("</table>")
            push("".join(html))
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip())
                i += 1
            html = ["<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>"]
            html += [f"<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>{inline(t)}</li>" for t in items]
            html.append("</ul>")
            push("".join(html))
            continue
        if re.match(r"^\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append(re.sub(r"^\d+\. ", "", lines[i]).strip())
                i += 1
            html = ["<ul style='margin: 8px 0 16px 0; padding-left: 22px;'>"]
            html += [f"<li style='margin-bottom: 8px; font-size: 16px; color: #374151;'>{inline(t)}</li>" for t in items]
            html.append("</ul>")
            push("".join(html))
            continue
        push(f"<p style='{P_STYLE}'>{inline(ln.strip())}</p>")
        i += 1
    return "\n".join(out)


def page(title: str, body_html: str, prompt: str, product_lead: str, meta: list[str] | None = None) -> str:
    meta_lines = "".join(f"<p style='margin: 0;'>{m}</p>" for m in (meta or []))
    author = (
        "<div style='background: #f8fafc; border-left: 4px solid #64748b; padding: 14px 18px; margin: 20px 0; "
        "border-radius: 4px; color: #334155; font-size: 15px; line-height: 1.7;'>"
        "<p style='margin: 0;'><b>저자</b>: 겅태(의학과 경제학에 관심많은)</p>" + meta_lines + "</div>"
    )
    prompt_box = (
        "<p style='line-height: 1.8; margin-bottom: 15px;'>&nbsp;</p>"
        "<p style=\"font-size:30px; font-weight:bold; margin:18px 0 14px 0;\">💡 오늘의 프롬프트</p>"
        "<table style='border-collapse:collapse;width:100%;border:2px solid #ff0010;'><tr>"
        f"<td style='border:2px solid #ff0010;padding:14px 16px;font-size:16px;line-height:1.7;'>{prompt}</td>"
        "</tr></table>"
        "<h2 style='font-size:20px;font-weight:bold;margin-top:34px;'>▍함께 보면 좋은 제품</h2>"
        f"<p style='font-size:16px; line-height:1.8;'>{product_lead}</p>"
        "<p style='font-size:16px; line-height:1.8;'>• 상품명: 이니스프리 그린티 씨드 히알루론산 보습 속건조 수분크림 80ml</p>"
        "<p style='font-size:16px; line-height:1.8;'>• 가격: 24,700원 (정가 38,000원)</p>"
        "<p style='font-size:16px; line-height:1.8;'>• 특징: 그린티 씨드 오일과 히알루론산을 담은 보습 크림입니다. 세안이나 손 씻기 뒤 피부가 "
        "촉촉할 때 얇게 펴 바릅니다. 새 제품은 팔 안쪽에 먼저 발라 보고 자극이 없을 때 사용하십시오. 갈라져 벌어진 부위나 진물이 "
        "나는 부위에는 바르지 말고 진료를 먼저 받으십시오.</p>"
        "<p style='font-size:16px;'><a href='https://naver.me/5nhmDgab' target='_blank' style='color:#2563eb;text-decoration:underline;'>"
        "네이버에서 이니스프리 그린티 씨드 히알루론산 수분크림 보기</a></p>"
        "<p style='font-size:16px;'><a href='https://cshop.naver.com/geongtae_shop' target='_blank' style='color:#2563eb;text-decoration:underline;'>"
        "크리에이터샵: 겅태 크리에이터샵</a></p>"
        "<p style='font-size:16px; line-height:1.8;'>이 포스팅은 네이버 쇼핑 커넥트 활동의 일환으로, 판매 발생 시 수수료를 제공받습니다.</p>"
    )
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<title>{title}</title></head>"
        "<body style=\"max-width: 760px; margin: 30px auto; padding: 10px; font-family: 'Apple SD Gothic Neo','Malgun Gothic',sans-serif;\">"
        "<div id='naver-post-container'>"
        + author + body_html + prompt_box +
        "</div></body></html>"
    )


def main() -> None:
    pub_title = "손끝이 하얗게 변했다가 파래진다면, 추위 탓만은 아닙니다 — 수족냉증과 레이노 현상 구별법"
    clin_title = ("레이노 현상의 감별과 치료: 일차성과 이차성의 구분, 손톱주름 모세혈관경·자가항체, "
                  "급성 말단 허혈의 초기 처치")
    pub_md = (DAY / "post.md").read_text(encoding="utf-8")
    clin_md = (DAY / "clinical" / "clinical_column.md").read_text(encoding="utf-8")
    keep = []
    for ln in pub_md.split("\n"):
        if ln.startswith("저자:"):
            continue
        keep.append(ln)
    pub_md = "\n".join(keep)
    keep = []
    for ln in clin_md.split("\n"):
        if ln.startswith(("저자:", "발행처:", "기획 분류:")):
            continue
        keep.append(ln)
    clin_md = "\n".join(keep)
    clin_meta = [
        "<b>발행처</b>: 닥터 K 임상 의학 리뷰 (Doctor K Clinical Review Series)",
        "<b>기획 분류</b>: 의학/건강 (연말 한파·응급케어 2주 기획 12일 차)",
        ("<b>참고 문헌</b>: Tintinalli's Emergency Medicine (9th ed., Raynaud Phenomenon·Peripheral Arterial Disease·"
         "Vascular Emergencies); Wigley & Flavahan, NEJM 2016; Herrick & Wigley, Best Pract Res Clin Rheumatol 2020; "
         "Cutolo et al., Nat Rev Rheumatol 2018 (nailfold capillaroscopy); 2024 EULAR 전신경화증 레이노·손끝궤양 권고; "
         "2022 ACR/EULAR 전신경화증 분류기준; Mills et al., J Vasc Surg 2017 (Buerger's disease); "
         "Merck Manual Professional; 질병관리청 국가건강정보포털 수족냉증; 국내 위키 kst104/wikiwi (emergency/raynaud-phenomenon, "
         "emergency/peripheral-arterial-occlusion)"),
    ]

    pub_body = convert(pub_md)
    clin_body = convert(clin_md)

    pub_html = page(
        pub_title, pub_body,
        "겨울철 손발 보온 체크리스트를 만들어 줘. 외출 전 몸통 한 겹 더 입기, 장갑 두 겹과 손난로 챙기기, "
        "냉동식품 꺼낼 때 장갑 끼기, 금연, 감기약 살 때 슈도에페드린 확인하기, 손끝 상처 하루 한 번 보기. "
        "이 여섯 줄을 냉장고에 붙일 수 있게 정리해 줘.",
        "손을 자주 씻고 찬 바람을 맞는 계절에는 손등과 손끝 피부가 쉽게 갈라집니다. 손이 촉촉할 때 얇게 펴 "
        "바르기 좋은 보습 크림입니다.",
    )
    clin_html = page(
        clin_title, clin_body,
        "레이노 현상 외래 평가 체크리스트를 만들어 줘. 발병 연령, 좌우 대칭 여부, 엄지 침범, 손끝 궤양·반흔, "
        "손톱주름 모세혈관경 소견, ANA와 특이 항체, 약물력(베타차단제·슈도에페드린) 일곱 항목으로 정리해 줘.",
        "찬 바람에 손을 노출하는 날이 많아지는 계절, 손등 피부 장벽 관리도 함께 챙길 수 있습니다.",
        meta=clin_meta,
    )

    out = DAY / "publish"
    out.mkdir(exist_ok=True)
    (out / "pub.html").write_text(pub_html, encoding="utf-8")
    (out / "clin.html").write_text(clin_html, encoding="utf-8")
    for name in ("pub.html", "clin.html"):
        text = (out / name).read_text(encoding="utf-8")
        plain = re.sub(r"<[^>]+>", "", text)
        print(name, len(text), "chars |", "## 잔존:", plain.count("##"), "| ** 잔존:", plain.count("**"),
              "| 표:", text.count("<table"), "| 이미지:", text.count("<img"))


if __name__ == "__main__":
    main()
