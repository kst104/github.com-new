#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 25 쇼츠 한·영·일 자막 — 렌더된 MP4 오디오의 무음 구간 실측(silencedetect) 기준."""
import json
import re
import subprocess
from pathlib import Path

FFMPEG = "/usr/local/lib/python3.12/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
VIDEO = Path("/workspace/downloads/Day25_심야흉통_쇼츠.mp4")
DAY = Path("/workspace/work/content-automation-engine/content/2026-12-02-01")
OUT_DIRS = [Path("/workspace/work"), DAY / "subtitles"]

CUES = [
    ("밤에 가슴이 답답할 때, 체한 것 같다고\n넘기면 안 되는 이유, 알고 계셨나요?",
     "Chest tightness at night - why you\nshould not just call it indigestion.",
     "夜、胸がつかえたとき「食べすぎ」で\n片づけてはいけない理由、ご存じですか？"),
    ("체한 것 같다는 그 느낌,\n심장이 보내는 신호일 수 있습니다.",
     "That feeling of indigestion\ncan be your heart sending a signal.",
     "「食べすぎ」というその感覚は、\n心臓からのサインかもしれません。"),
    ("병명보다 세 가지를 보세요.\n어떻게·얼마나·무엇이 낫게 했는지.",
     "Before naming the disease, check three things:\nhow, how long, and what relieved it.",
     "病名より3つを見てください。\nどう・どれくらい・何で楽になったか。"),
    ("앉으면 가라앉고 누우면 타는 듯하면\n역류성 식도염입니다.",
     "Better sitting up, burning when lying down:\nreflux esophagitis.",
     "座ると楽になり、横になると焼けるように\n痛むなら逆流性食道炎です。"),
    ("힘쓸 때 5~15분 조이고\n턱·왼팔로 번지면 협심증입니다.",
     "Squeezing for 5-15 minutes on exertion,\nspreading to jaw or left arm: angina.",
     "力を入れると5〜15分締めつけ、\nあごや左腕に広がるなら狭心症です。"),
    ("갑자기 최고조로 찢어지며\n등 가운데로 번지면 대동맥박리입니다.",
     "Sudden tearing pain at maximum,\nmoving to mid-back: aortic dissection.",
     "突然最高の強さで裂けるように痛み、\n背中の中央へ広がるなら大動脈解離です。"),
    ("20분을 넘기거나 식은땀·호흡곤란이\n붙으면 즉시 119입니다.",
     "Over 20 minutes, or with cold sweat\nor breathlessness: call 119 at once.",
     "20分を超える、または冷や汗・呼吸困難が\nあればすぐ119です。"),
    ("소화제를 먹고 한 시간만 더\n기다려 보면 안 될까요?",
     "Can I take an antacid and\njust wait one more hour?",
     "胃薬を飲んで、あと1時間だけ\n待つのではだめですか？"),
    ("안 됩니다. 그 한 시간이\n심장근육이 죽는 시간입니다.",
     "No. That one hour is time\nin which heart muscle dies.",
     "だめです。その1時間は\n心筋が死んでいく時間です。"),
    ("손끝이 하얗게 변했다가 파래지면,\n추위 탓일까요?",
     "Fingertips turning white, then blue -\njust the cold?",
     "指先が白くなってから青くなるのは、\n寒さのせいでしょうか？"),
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
            (d / f"day25_{lang}.srt").write_text(body, encoding="utf-8")
        cues = body.strip().split("\n\n")
        print(f"[{lang}] {len(cues)}큐")
        for c in cues:
            print("   ", c.splitlines()[1], "|", c.splitlines()[2].replace("\n", " / "))
    return srts


if __name__ == "__main__":
    main()
