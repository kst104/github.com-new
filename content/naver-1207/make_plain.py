#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12/4 올주선이 13회차 — 슬랙 #blog 붙여넣기용 본문 텍스트 변환."""
import re
from pathlib import Path

OUT = Path("/workspace/work/content-automation-engine/content/naver-1207")

SRC = {
    "body-market-1207.txt": Path("/workspace/work/stock-analysis/content/2026-12-07/01_market_daily_insight.md"),
    "body-flow-1207.txt": Path("/workspace/work/stock-future/content/2026-12-07/02_foreign_flow_analysis.md"),
}


def body(md: str) -> str:
    i = md.index("**본문**") + len("**본문**")
    j = md.index("**오늘의 프롬프트 (본문 말미 고정)**")
    return md[i:j].strip()


def convert(md: str) -> str:
    out = []
    lines = body(md).split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        m = re.fullmatch(r"\[\[IMG:(\w+)\]\]", ln.strip())
        if m:
            out.append(f"[이미지 삽입: {m.group(1)}]")
            i += 1
            continue
        if ln.startswith("## "):
            out.append("■ " + ln[3:].strip())
            i += 1
            continue
        if ln.startswith("| ") and i + 1 < len(lines) and lines[i + 1].startswith("| ---"):
            header = [c.strip() for c in ln.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                c0 = cells[0] if cells else ""
                rest = [c for c in cells[1:] if c]
                if len(rest) >= 2:
                    rows.append(f"{c0}: {rest[0]} ({' · '.join(rest[1:])})")
                elif rest:
                    rows.append(f"{c0}: {rest[0]}")
                else:
                    rows.append(c0)
                i += 1
            for r in rows:
                out.append("· " + r)
            continue
        if ln.startswith("- "):
            out.append("• " + ln[2:].strip())
            i += 1
            continue
        out.append(ln.strip())
        i += 1
    text = "\n".join(out)
    text = text.replace("**", "")
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


for name, path in SRC.items():
    t = convert(path.read_text(encoding="utf-8"))
    (OUT / name).write_text(t, encoding="utf-8")
    print(name, len(t), "chars")
