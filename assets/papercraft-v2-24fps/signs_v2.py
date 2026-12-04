#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정거장 표지 + 삐요삐요 사이렌 브리지 생성기 — **24fps · 저각도 · 피사체 1.5배 마스터**(2026-12-04 확정 기본값).

`master/bridge_{op,b12,b23,b34,end}.mp4`(무자막·무표지·무사이렌 · 1920×1080 · 진짜 24fps ·
페이퍼 앰비언스만) 위에 언어별 표지 판과 사이렌을 얹어 최종 브리지 5개를 만든다.
3D 재렌더도, 프레임 추출도 필요 없다. 같은 마스터 클립을 ko·en·ja가 그대로 재사용한다.

사용:
    python3 signs_v2.py ko                  # 5개 전부 -> bridges/{ko}/bridge_*.mp4
    python3 signs_v2.py en --only b23       # 한 구간만
    python3 signs_v2.py ko --signs-only     # 표지 PNG만 다시 만들기
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import signs  # noqa: E402  placard(), STOP_OF, SIGNED, station_starts()

FF = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "/workspace/.local/bin/ffmpeg"
MASTER = HERE / "master"
SIREN = HERE / "siren.wav"
FPS = 24

# 이름 → (절대 시작 초, 절대 끝 초) — timeline.js 정거장 시각에서 나온 고정 구간
SPEC = {
    "op":  (0.00, 14.60),
    "b12": (34.60, 39.10),
    "b23": (60.60, 64.95),
    "b34": (96.70, 101.40),
    "end": (115.20, 132.18),
}


def probe(path: Path) -> float:
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    for line in p.stderr.split("\n"):
        if "Duration:" in line:
            h, m, s = line.split("Duration:")[1].split(",")[0].strip().split(":")
            return float(h) * 3600 + float(m) * 60 + float(s)
    raise RuntimeError(f"duration? {path}")


def build_one(name: str, lang: str, out_dir: Path, crf: int) -> Path:
    a, b = SPEC[name]
    clip = MASTER / f"bridge_{name}.mp4"
    if not clip.exists():
        raise SystemExit(f"마스터 클립이 없다: {clip} — 먼저 tools/build_master_clips.py")
    dur = (int(round(b * FPS)) - int(round(a * FPS))) / FPS
    stop = signs.STOP_OF.get(name)
    signed = name in signs.SIGNED and bool(stop)
    arrive = dur
    if signed:
        starts = signs.station_starts()
        arrive = min(max(starts[stop] - a, 0.0), dur)
    appear = 0.05 if name != "op" else max(0.6, arrive - 7.7)

    cmd = [FF, "-y", "-v", "error", "-i", str(clip)]
    chain = ["[0:v]setsar=1,format=yuv420p[v0]"]
    vlabel = "v0"
    if signed:
        fgA = out_dir / "signs" / f"sign_{lang}_{name}_approach.png"
        fgB = out_dir / "signs" / f"sign_{lang}_{name}_arrived.png"
        if not fgA.exists() or not fgB.exists():
            fgA.parent.mkdir(parents=True, exist_ok=True)
            signs.placard(lang, stop, False).save(fgA)
            signs.placard(lang, stop, True).save(fgB)
        cmd += ["-loop", "1", "-i", str(fgA), "-loop", "1", "-i", str(fgB),
                "-stream_loop", "-1", "-i", str(SIREN)]
        ar = max(0.15, arrive - 0.10)
        go = max(ar + 0.1, dur - 0.34)
        chain.append(f"[1:v]format=rgba,fade=t=in:st={appear:.2f}:d=0.55:alpha=1,"
                     f"fade=t=out:st={ar:.2f}:d=0.10:alpha=1[sgA]")
        chain.append(f"[2:v]format=rgba,fade=t=in:st={ar:.2f}:d=0.10:alpha=1,"
                     f"fade=t=out:st={go:.2f}:d=0.32:alpha=1[sgB]")
        chain.append("[v0][sgA]overlay=0:0:format=auto[s1]")
        chain.append("[s1][sgB]overlay=0:0:format=auto,setsar=1[vout]")
        vlabel = "vout"
        out_at = max(0.2, arrive - 0.62)
        chain.append("[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a0]")
        chain.append(f"[3:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                     f"volume=0.9,atrim=end={dur:.3f},afade=t=in:st=0:d=0.45,"
                     f"afade=t=out:st={out_at:.2f}:d=0.62[sir]")
        chain.append("[a0][sir]amix=inputs=2:duration=first:normalize=0,"
                     "alimiter=limit=0.95[aout]")
        alabel = "aout"
    else:
        alabel = "0:a"

    dst = out_dir / f"bridge_{name}.mp4"
    amap = alabel if alabel == "0:a" else f"[{alabel}]"   # 무자막(end)는 원본 오디오를 그대로 매핑
    cmd += ["-filter_complex", ";".join(chain),
            "-map", f"[{vlabel}]", "-map", amap, "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p",
            "-color_range", "tv", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart", "-r", str(FPS), str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"FAIL {name}\n{r.stderr[-3000:]}")
    print(f"  bridge_{name}: {probe(dst):.3f}s · {dst.stat().st_size / 1e6:.1f}MB"
          f" · 정거장 {stop} · 도착 {arrive:.2f}s"
          f" · 사이렌 {('무음 ' + f'{max(0.2, arrive - 0.62):.2f}s') if signed else '없음'}")
    return dst


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("lang", nargs="?", default="ko", choices=["ko", "en", "ja"])
    ap.add_argument("--only", nargs="*", choices=list(SPEC))
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--signs-only", action="store_true")
    args = ap.parse_args()

    out = HERE / "bridges" / args.lang
    out.mkdir(parents=True, exist_ok=True)
    if args.signs_only:
        signs.write_placards(args.lang, out / "signs")
        print(f"표지 PNG 8장 -> {out / 'signs'}")
        return
    for name in SPEC:
        if args.only and name not in args.only:
            continue
        build_one(name, args.lang, out, args.crf)


if __name__ == "__main__":
    main()
