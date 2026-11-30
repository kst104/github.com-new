#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 24 쇼츠 한·영·일 자막 — 렌더된 MP4 오디오의 무음 구간 실측(silencedetect) 기준."""
import json
import re
import subprocess
from pathlib import Path

FFMPEG = "/usr/local/lib/python3.12/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
VIDEO = Path("/workspace/downloads/Day24_소아고열_열성경련_쇼츠.mp4")
DAY = Path("/workspace/work/content-automation-engine/content/2026-12-01-01")
OUT_DIRS = [Path("/workspace/work"), DAY / "subtitles"]

CUES = [
    ("아이가 처음 경련했는데,\n5분을 기다리면 되나요?",
     "My child had a first seizure.\nShould I wait 5 minutes?",
     "子どもが初めてけいれんしました。\n5分待てばいいですか？"),
    ("아니요. 처음 경련이면\n나이와 상관없이 바로 119입니다.",
     "No. With a first seizure,\ncall 119 right away at any age.",
     "いいえ。初めてのけいれんなら\n年齢に関係なくすぐ119です。"),
    ("39도라는 숫자보다\n아이의 반응을 먼저 보세요.",
     "Before the number 39 degrees,\nlook at how your child responds.",
     "39度という数字より\n子どもの反応を先に見てください。"),
    ("해열제는 나이가 아니라\n몸무게로 용량을 정합니다.",
     "Fever medicine is dosed\nby weight, not by age.",
     "解熱剤は年齢ではなく\n体重で量を決めます。"),
    ("아세트아미노펜은 4~6시간,\n이부프로펜은 6~8시간 간격.",
     "Acetaminophen every 4-6 hours,\nibuprofen every 6-8 hours.",
     "アセトアミノフェンは4〜6時間、\nイブプロフェンは6〜8時間おき。"),
    ("집에서 두 약을 번갈아\n먹이는 건 권하지 않습니다.",
     "Alternating the two at home\nis not recommended.",
     "家庭で2種類を交互に\n飲ませるのは勧めません。"),
    ("옆으로 눕히고 시간을 재세요.\n입에 아무것도 넣지 마세요.",
     "Turn your child on their side and\ntime it. Put nothing in the mouth.",
     "横向きにして時間を測り、\n口に何も入れないでください。"),
    ("5분이 넘거나 24시간 안에 반복되면\n즉시 119입니다.",
     "Over 5 minutes, or repeated within\n24 hours: call 119 at once.",
     "5分を超える、または24時間以内に\n繰り返すならすぐ119です。"),
    ("경련할 때 입에 수건을\n물려야 하나요?",
     "Should I put a towel\nin the mouth during a seizure?",
     "けいれんのとき口にタオルを\nかませるべきですか？"),
    ("절대 넣지 마세요.\n다음 편은 밤에 가슴이 답답할 때입니다.",
     "Never. Next: chest tightness\nlate at night.",
     "絶対に入れないでください。\n次回は夜の胸のつかえです。"),
]


def speech_spans():
    p = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(VIDEO),
                        "-af", "silencedetect=noise=-35dB:d=0.20", "-f", "null", "-"],
                       capture_output=True, text=True)
    spans, cur_start = [], 0.0
    for line in p.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", line)
        if m:
            start = float(m.group(1))
            if start - cur_start >= 0.12:
                spans.append((cur_start, start))
            cur_start = None
            continue
        m = re.search(r"silence_end: ([\d.]+)", line)
        if m:
            cur_start = float(m.group(1))
    return spans


def fmt(t: float) -> str:
    h, rem = divmod(max(0.0, t), 3600)
    m, s = divmod(rem, 60)
    ms = int(round((s - int(s)) * 1000))
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{ms:03d}"


def build():
    times = json.loads((DAY / "video" / "scene_times.json").read_text(encoding="utf-8"))["beats"]
    spans = speech_spans()
    out = {"ko": [], "en": [], "ja": []}
    for beat, cue in zip(times, CUES):
        lo, hi = beat["start_sec"], beat["start_sec"] + beat["duration"]
        inside = [(max(s, lo), min(e, hi)) for s, e in spans if e > lo + 0.05 and s < hi - 0.05]
        if inside:
            start, end = inside[0][0], inside[-1][1]
        else:
            start, end = lo, min(hi, lo + 3.0)
        end = min(end, hi - 0.02)
        for lang, txt in zip(("ko", "en", "ja"), cue):
            out[lang].append(f"{len(out[lang]) + 1}\n{fmt(start)} --> {fmt(end)}\n{txt}\n")
    return ({k: "\n".join(v) for k, v in out.items()}, len(spans))


def main():
    srts, n_spans = build()
    print(f"silencedetect 스팬 {n_spans}개")
    for lang, body in srts.items():
        for d in OUT_DIRS:
            d.mkdir(parents=True, exist_ok=True)
            (d / f"day24_{lang}.srt").write_text(body, encoding="utf-8")
        cues = body.strip().split("\n\n")
        print(f"[{lang}] {len(cues)}큐")
        for c in cues:
            print("   ", c.splitlines()[1], "|", c.splitlines()[2].replace("\n", " / "))
    return srts


if __name__ == "__main__":
    main()
