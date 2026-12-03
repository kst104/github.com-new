#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 26 (2026-12-03) 모션그래픽 재렌더.

이미 만들어 둔 Typecast 오디오·타임라인 캐시(`video/plan_{lang}.json`, `video/tts_{lang}/`)를
그대로 쓰고, 그림만 모션그래픽 엔진으로 다시 렌더한다.

사용:
    python3 build_motion26.py render ko|en|ja
    python3 build_motion26.py frames ko 12.5 40 95     # 미리보기 프레임 추출(초)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from engine.paperdoll_long_16x9 import (  # noqa: E402
    CLINIC_BG_4X3, render_video, set_theme, write_srt,
)
from engine.paperdoll_video_engine import audio_envelope  # noqa: E402

from build_long26 import CONFIG, _localize_illust, attach_graphics  # noqa: E402

DAY = ROOT / "content" / "2026-12-03-01"
VID = DAY / "video"


def load_beats(lang: str):
    cfg = CONFIG[lang]
    beats = [dict(b) for b in cfg["beats"]]
    _localize_illust(lang, beats)
    attach_graphics(lang, beats)
    plan = json.loads((VID / f"plan_{lang}.json").read_text(encoding="utf-8"))
    if len(plan["beats"]) != len(beats):
        raise SystemExit(f"plan 비트 수 불일치 {len(plan['beats'])} != {len(beats)}")
    timeline = []
    for b, p in zip(beats, plan["beats"]):
        b["audio"] = p["audio"]
        b["dur"] = p["dur"]
        b["env"] = audio_envelope(p["audio"])
        timeline.append({"start": p["start"], "end": p["end"], "dur": p["dur"]})
    return cfg, beats, timeline


def render(lang: str) -> None:
    cfg, beats, timeline = load_beats(lang)
    set_theme(**cfg["theme"], bg=CLINIC_BG_4X3)
    out = VID / f"motion_{lang}.mp4"
    audio = VID / f"tts_{lang}" / "voice_track.mp3"
    print(f"[{lang}] render start: {len(beats)} beats, {timeline[-1]['end']:.1f}s", flush=True)
    res = render_video(beats, timeline, str(out), cfg["keyword"], str(audio))
    write_srt(beats, timeline, VID / f"day26_{lang}.srt")
    print(f"[{lang}] done {res['total_sec']}s -> {out}", flush=True)


def render_parts(lang: str, n: int, only: int | None = None) -> None:
    """한 번에 5분 제한을 넘지 않도록 프레임 구간을 나눠 인코딩한다(무음)."""
    import math
    from engine.paperdoll_long_16x9 import encode_segment

    cfg, beats, timeline = load_beats(lang)
    set_theme(**cfg["theme"], bg=CLINIC_BG_4X3)
    total_frames = int(math.ceil(timeline[-1]["end"] * 24))
    step = int(math.ceil(total_frames / n))
    parts = VID / f"motion_parts_{lang}"
    parts.mkdir(parents=True, exist_ok=True)
    for idx in range(n):
        if only is not None and idx != only:
            continue
        f0, f1 = idx * step, min(total_frames, (idx + 1) * step)
        if f0 >= f1:
            continue
        out = parts / f"part_{idx:02d}.mp4"
        encode_segment(beats, timeline, str(out), cfg["keyword"], f0, f1, audio=None)
        print(f"[{lang}] part {idx} frames {f0}-{f1} done", flush=True)


def finish(lang: str, n: int) -> None:
    import subprocess
    from engine.paperdoll_long_16x9 import FFMPEG_PATH

    cfg, beats, timeline = load_beats(lang)
    parts = VID / f"motion_parts_{lang}"
    lst = parts / "list.txt"
    lst.write_text("".join("file '%s'\n" % (parts / (f"part_{i:02d}.mp4"))
                           for i in range(n) if (parts / (f"part_{i:02d}.mp4")).exists()),
                   encoding="utf-8")
    silent = parts / "joined.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(silent)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = VID / f"motion_{lang}.mp4"
    subprocess.run([FFMPEG_PATH, "-y", "-i", str(silent),
                    "-i", str(VID / f"tts_{lang}" / "voice_track.mp3"),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", str(out)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    write_srt(beats, timeline, VID / f"day26_{lang}.srt")
    print(f"[{lang}] finish -> {out}", flush=True)


def frames(lang: str, times: list[float]) -> None:
    from engine.paperdoll_long_16x9 import render_beat, THEME

    cfg, beats, timeline = load_beats(lang)
    set_theme(**cfg["theme"], bg=CLINIC_BG_4X3)
    THEME["_kw"] = cfg["keyword"]
    outdir = VID / "preview_motion"
    outdir.mkdir(exist_ok=True)
    bounds = [tl["end"] for tl in timeline]
    for t in times:
        idx = 0
        while idx < len(beats) - 1 and t >= bounds[idx]:
            idx += 1
        local = t - timeline[idx]["start"]
        prev = beats[idx - 1] if idx else None
        img = render_beat(idx, beats[idx], prev, local, t, timeline[-1]["end"])
        path = outdir / f"{lang}_{t:06.1f}s_b{idx + 1:02d}.png"
        img.save(path)
        print(path, flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "render":
        render(sys.argv[2])
    elif cmd == "part":
        render_parts(sys.argv[2], int(sys.argv[3]),
                     int(sys.argv[4]) if len(sys.argv) > 4 else None)
    elif cmd == "finish":
        finish(sys.argv[2], int(sys.argv[3]))
    elif cmd == "frames":
        frames(sys.argv[2], [float(x) for x in sys.argv[3:]])
    else:
        raise SystemExit(__doc__)
