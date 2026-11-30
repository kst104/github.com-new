#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 23 쇼츠 한·영·일 자막 — 렌더된 MP4 오디오의 무음 구간 실측(silencedetect) 기준."""
import json
import re
import subprocess
from pathlib import Path

FFMPEG = "/usr/local/lib/python3.12/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
VIDEO = Path("/workspace/downloads/Day23_코피지혈_축농증_쇼츠.mp4")
DAY = Path("/workspace/work/content-automation-engine/content/2026-11-30-01")
OUT_DIRS = [Path("/workspace/work"), DAY / "subtitles"]

CUES = [
    ("코피가 났는데,\n고개를 뒤로 젖히면 되나요?",
     "I got a nosebleed.\nShould I tilt my head back?",
     "鼻血が出ました。\n頭を後ろにそらせばいいですか？"),
    ("아니요. 피가 목으로 넘어가\n토하거나, 기도로 갈 수 있습니다.",
     "No. Blood runs down your throat -\nyou can vomit or choke.",
     "いいえ。血が喉に流れて\n吐いたり、気道に入ることがあります。"),
    ("앉아서 고개를 살짝 앞으로 숙이고,\n콧방울을 10분 꽉 누르세요.",
     "Sit up, lean slightly forward,\nand pinch the soft part for 10 minutes.",
     "座って少し前に傾き、\n小鼻を10分しっかりつまんでください。"),
    ("피는 삼키지 말고 뱉으세요.\n코뼈 위를 누르면 효과가 없습니다.",
     "Spit the blood out, don't swallow it.\nPressing the bridge does nothing.",
     "血は飲み込まず吐き出してください。\n鼻の骨の上を押しても効果はありません。"),
    ("겨울 코막힘은 병이 아니라\n습도 문제인 경우가 많습니다.",
     "Winter congestion is often\nnot a disease but dry air.",
     "冬の鼻づまりは病気ではなく、\n乾燥が原因のことが多いです。"),
    ("코가 10일 넘게 안 낫거나,\n39도 열에 얼굴 통증이 3~4일.",
     "Stuffy nose over 10 days, or fever\nwith facial pain for 3 to 4 days.",
     "10日以上続く鼻づまり、\n39度の熱と顔の痛みが3〜4日。"),
    ("눈이 붓고 시야가 흐려지거나,\n이마가 붓고 눌러서 아프면 응급실입니다.",
     "Swollen eye or blurry vision,\nor a swollen, tender forehead: ER.",
     "目が腫れて視界がかすむ、\n額が腫れて押すと痛いなら救急へ。"),
    ("그럼 코피가 20분 넘게\n안 멈추면 병원에 가야죠?",
     "So if a nosebleed won't stop\nfor 20 minutes?",
     "では鼻血が20分以上\n止まらないときは？"),
    ("네, 바로 응급실입니다.\n항응고제를 먹고 있다면 더 서두르세요.",
     "Yes, go straight to the ER.\nFaster if you take blood thinners.",
     "はい、すぐ救急です。\n抗凝固薬を飲んでいるならなおさらです。"),
    ("다음 편은 아이 고열과\n열성경련 대처법입니다.",
     "Next: fever and febrile seizures\nin children.",
     "次回は子どもの高熱と\n熱性けいれんの対処法です。"),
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
            (d / f"day23_{lang}.srt").write_text(body, encoding="utf-8")
        cues = body.strip().split("\n\n")
        print(f"[{lang}] {len(cues)}큐")
        for c in cues:
            print("   ", c.splitlines()[1], "|", c.splitlines()[2].replace("\n", " / "))
    return srts


if __name__ == "__main__":
    main()
