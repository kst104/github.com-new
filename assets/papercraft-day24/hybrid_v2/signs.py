#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정거장 표지(원인·진단·치료·예방·주의) + 구급차 사이렌 브리지 생성기.

2026-12-04 승태 님 지시 반영:
  "위에서 내려다볼 때 각 정거장의 원인·진단·치료·예방 표지가 먼저 보이고,
   구급차가 움직이는 동안 삐요삐요 소리가 나고, 정거장에 서면 소리가 멈춘 뒤
   글씨 전환 컷 → 캐릭터 해설로 이어진다."

이 모듈은 `frames/film`(무자막 1280×720 · 12fps)에서 브리지를 뽑아
  ① 상단 정거장 표지 판을 페이드 인/도착 강조로 얹고
  ② 주행 구간에 사이렌(audio/siren.wav)을 깔고 정차 시점에 페이드아웃하며
  ③ 페이퍼 앰비언스(audio/paper.wav)를 함께 믹싱한다.

사용(보통은 build_v2.py 의 `signed` 명령으로 부른다):
    python3 signs.py ko                 # 한국어 브리지 5개 생성
    python3 signs.py ko --only b23      # 한 구간만
    python3 signs.py preview ko 3 217   # 표지 합성 미리보기 PNG

무자막 원본은 `frames/film/f%05d.jpg`(있으면) 또는 `film/film_nosub_1280x720_12fps.mp4`를 쓴다.
경로·ffmpeg·폰트는 papercraft_cfg.py가 찾는다(FFMPEG · PAPERCRAFT_FONT로 덮어쓰기).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import papercraft_cfg as cfg  # noqa: E402

FF = cfg.FF
FONT = cfg.FONT

PAPER_ROOT = cfg.PKG                      # assets/papercraft-day24
SIREN = cfg.SIREN
AMBIENCE = cfg.AMBIENCE

W, H = 1920, 1080
INK = (42, 33, 24)
ORANGE = (214, 96, 40)
PAPER = (250, 245, 233)
BORDER = (126, 108, 84)

# ---------------------------------------------------------------- 언어 표기
WORDS = {
    "ko": ["원인", "진단", "치료", "예방 · 주의"],
    "en": ["Cause", "Diagnosis", "Treatment", "Prevention"],
    "ja": ["原因", "診断", "治療", "予防・注意"],
}
FMT = {
    "ko": ("정거장 {n} · {w}", "도착"),
    "en": ("Stop {n} · {w}", "ARRIVED"),
    "ja": ("停留所{n} · {w}", "到着"),
}

# 브리지 이름 → 도착 정거장 번호 (정거장 5 = 병원 도착 엔딩이라 표지 없음)
STOP_OF = {"op": 1, "b12": 2, "b23": 3, "b34": 4}
SIGNED = ("op", "b12", "b23", "b34")


def timeline() -> dict:
    src = cfg.TIMELINE.read_text(encoding="utf-8")
    return json.loads(src[src.index("{"):src.rindex("}") + 1])


def station_starts() -> dict[int, float]:
    tl = timeline()
    return {s["n"]: float(s["start"]) for s in tl["stations"]}


# ---------------------------------------------------------------- 표지 판
def _fit(d: ImageDraw.ImageDraw, text: str, max_w: int, hi: int, lo: int):
    """패널 폭 안에 들어오는 가장 큰 글자 크기."""
    for size in range(hi, lo - 1, -2):
        f = ImageFont.truetype(cfg.need_font(), size)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=2)
        if bb[2] - bb[0] <= max_w:
            return f, bb
    f = ImageFont.truetype(cfg.need_font(), lo)
    return f, d.textbbox((0, 0), text, font=f, stroke_width=2)


def placard(lang: str, stop_no: int, arrived: bool = False) -> Image.Image:
    """전체 프레임(1920×1080) 크기의 투명 PNG. 우상단에 정거장 표지 판."""
    words = WORDS[lang]
    text = FMT[lang][0].format(n=stop_no, w=words[stop_no - 1])
    tag = FMT[lang][1]

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    probe = ImageDraw.Draw(img)

    pad_x, pad_y = 42, 26
    max_text = 1100
    f, bb = _fit(probe, text, max_text, 76, 42)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]

    bar = 14
    panel_w = bar + pad_x + tw + pad_x
    panel_h = th + pad_y * 2
    margin_r, margin_t = 84, 46
    x0 = W - margin_r - panel_w
    y0 = margin_t
    x1, y1 = x0 + panel_w, y0 + panel_h

    # 그림자
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 6, y0 + 14, x1 + 6, y1 + 14],
                                         radius=18, fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(sh)
    img.alpha_composite(shadow)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=PAPER + (250,),
                        outline=ORANGE + (255,) if arrived else BORDER + (235,),
                        width=5 if arrived else 3)
    # 종이 결
    for y in range(int(y0) + 8, int(y1) - 6, 7):
        d.line([(x0 + bar + 6, y), (x1 - 12, y)], fill=(226, 214, 194, 70))
    # 왼쪽 오렌지 바(브랜드 표식)
    d.rounded_rectangle([x0 + 9, y0 + 9, x0 + 9 + bar, y1 - 9], radius=6,
                        fill=ORANGE + (255,))
    # 글자
    d.text((x0 + bar + pad_x, y0 + pad_y - bb[1]), text, font=f,
           fill=INK + (255,), stroke_width=2, stroke_fill=INK + (255,))
    # 도착 강조: 아래 오렌지 밑줄
    if arrived:
        d.rounded_rectangle([x0 + bar + pad_x + 2, y1 - 12,
                             x0 + bar + pad_x + 2 + tw, y1 - 6],
                            radius=3, fill=ORANGE + (255,))
        # '도착' 꼬리표
        tf = ImageFont.truetype(cfg.need_font(), 32)
        tbb = d.textbbox((0, 0), tag, font=tf, stroke_width=1)
        tagw = (tbb[2] - tbb[0]) + 34
        tagh = (tbb[3] - tbb[1]) + 22
        tx1, ty0 = x1 - 10, y1 + 12
        d.rounded_rectangle([tx1 - tagw, ty0, tx1, ty0 + tagh], radius=10,
                            fill=ORANGE + (250,))
        d.text((tx1 - tagw + 17, ty0 + 11 - tbb[1]), tag, font=tf,
               fill=(255, 255, 255, 255))
    return img


def write_placards(lang: str, out_dir: Path) -> dict[str, tuple[Path, Path]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    made = {}
    for name, n in STOP_OF.items():
        a = out_dir / f"sign_{lang}_{name}_approach.png"
        b = out_dir / f"sign_{lang}_{name}_arrived.png"
        placard(lang, n, False).save(a)
        placard(lang, n, True).save(b)
        made[name] = (a, b)
    return made


# ---------------------------------------------------------------- 브리지
def _probe(path: Path) -> float:
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    for line in p.stderr.split("\n"):
        if "Duration:" in line:
            hh, mm, ss = line.split("Duration:")[1].split(",")[0].strip().split(":")
            return float(hh) * 3600 + float(mm) * 60 + float(ss)
    raise RuntimeError(f"duration? {path}")


def plan_of(name: str, a: float, b: float, starts: dict[int, float]) -> dict:
    """브리지 안에서 표지 등장·도착·사이렌 정지 시각(초)."""
    dur = b - a
    stop = STOP_OF.get(name)
    arrive = (starts[stop] - a) if stop else dur
    arrive = min(max(arrive, 0.0), dur)
    appear = 0.05 if name != "op" else max(0.6, arrive - 7.7)
    return {"stop": stop, "dur": dur, "appear": appear, "arrive": arrive}


def build_one(name: str, a: float, b: float, lang: str, out_dir: Path,
              starts: dict[int, float], log=print) -> Path:
    p = plan_of(name, a, b, starts)
    dur, arrive = p["dur"], p["arrive"]
    dst = out_dir / f"bridge_{name}.mp4"
    signed = name in SIGNED and p["stop"]

    cmd = [FF, "-y", "-v", "error",
           *cfg.film_input(a, dur),
           "-ss", f"{a:.2f}", "-t", f"{dur:.2f}", "-i", str(AMBIENCE)]
    # 표지는 언어당 한 번만 만들고 재사용
    fgA = out_dir / "signs" / f"sign_{lang}_{name}_approach.png"
    fgB = out_dir / "signs" / f"sign_{lang}_{name}_arrived.png"
    if signed:
        if not fgA.exists() or not fgB.exists():
            placard(lang, p["stop"], False).save(fgA)
            placard(lang, p["stop"], True).save(fgB)
        cmd += ["-loop", "1", "-i", str(fgA), "-loop", "1", "-i", str(fgB)]
    if signed:
        # 입력 순서: 0:영상 1:앰비언스 2:표지A 3:표지B 4:사이렌
        cmd += ["-stream_loop", "-1", "-i", str(SIREN)]

    # 프레임 수 고정: JPG 시퀀스(12fps)로 뽑을 때와 같은 프레임 수(12fps → 24fps 두 배)로 맞춘다.
    # mp4 원본에서 -ss로 잘라도 길이가 1프레임씩 어긋나지 않는다.
    n_frames = int(dur * 12) * 2
    chain = ["[0:v]fps=24,scale=1920:1080:flags=lanczos,"
             "unsharp=5:5:0.35:5:5:0,"
             f"trim=end_frame={n_frames},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v0]"]
    vlabel = "v0"
    if signed:
        ar = max(0.15, arrive - 0.10)   # '도착' 강조로 바꿔 끼우는 순간
        go = max(ar + 0.1, dur - 0.34)
        # 두 표지를 짧게만(0.10초) 겹쳐야 바뀔 때 반투명으로 흐려지지 않는다
        chain.append(f"[2:v]format=rgba,fade=t=in:st={p['appear']:.2f}:d=0.55:alpha=1,"
                     f"fade=t=out:st={ar:.2f}:d=0.10:alpha=1[sgA]")
        chain.append(f"[3:v]format=rgba,fade=t=in:st={ar:.2f}:d=0.10:alpha=1,"
                     f"fade=t=out:st={go:.2f}:d=0.32:alpha=1[sgB]")
        chain.append(f"[v0][sgA]overlay=0:0:format=auto[s1]")
        chain.append(f"[s1][sgB]overlay=0:0:format=auto,setsar=1[vout]")
        vlabel = "vout"

    chain.append(f"[1:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                 f"volume=1.6,afade=t=in:st=0:d=0.25,"
                 f"afade=t=out:st={dur - 0.3:.2f}:d=0.3[amb]")
    if signed:
        out_at = max(0.2, arrive - 0.62)
        chain.append(f"[4:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                     f"volume=0.9,atrim=end={dur:.2f},"
                     f"afade=t=in:st=0:d=0.45,"
                     f"afade=t=out:st={out_at:.2f}:d=0.62[sir]")
        chain.append("[amb][sir]amix=inputs=2:duration=first:normalize=0,"
                     "alimiter=limit=0.95[aout]")
        alabel = "aout"
    else:
        alabel = "amb"

    cmd += ["-filter_complex", ";".join(chain),
            "-map", f"[{vlabel}]", "-map", f"[{alabel}]",
            "-t", f"{dur:.2f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
            "-color_range", "tv", "-colorspace", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart", "-r", "24", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"FAIL {name}\n{r.stderr[-3000:]}")
    log(f"  bridge_{name}: {_probe(dst):.2f}s · 정거장 {p['stop']} · 도착 {arrive:.2f}s"
        f" · 표지 {p['appear']:.2f}s~{'없음' if not signed else '도착 강조'}"
        f" · {'사이렌 ' + f'{out_at:.2f}s부터 페이드아웃({arrive:.2f}s 무음)' if signed else '사이렌 없음'}")
    return dst


def build_all(lang: str, spec: dict[str, tuple[float, float]],
              out_dir: Path, only: list[str] | None = None) -> list[Path]:
    starts = station_starts()
    write_placards(lang, out_dir / "signs")
    out = []
    for name, (a, b) in spec.items():
        if only and name not in only:
            continue
        out.append(build_one(name, a, b, lang, out_dir, starts))
    return out


def preview(lang: str, stop_no: int, frame_no: int, out: Path):
    """무자막 원본 프레임 위에 표지 판을 얹어 미리보기 PNG로 저장."""
    if cfg.USE_JPG:
        frm = Image.open(cfg.FILM_DIR / f"f{frame_no:05d}.jpg").convert("RGBA")
    else:
        tmp = out.with_name(out.stem + "_frame.png")
        subprocess.run([FF, "-y", "-v", "error", "-ss", f"{frame_no / 12:.3f}",
                        "-i", str(cfg.FILM_MP4), "-frames:v", "1", str(tmp)], check=True)
        frm = Image.open(tmp).convert("RGBA")
        tmp.unlink(missing_ok=True)
    frm = frm.resize((W, H), Image.LANCZOS)
    for arrived, suffix in ((False, "approach"), (True, "arrived")):
        bg = frm.copy()
        bg.alpha_composite(placard(lang, stop_no, arrived))
        bg.convert("RGB").save(out.with_name(out.stem + f"_{suffix}.jpg"), quality=92)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        raise SystemExit(0)
    if args[0] == "preview":
        lang, stop_no, frame_no = args[1], int(args[2]), int(args[3])
        out = Path(args[4]) if len(args) > 4 else HERE / "preview.jpg"
        preview(lang, stop_no, frame_no, out)
        print(f"-> {out}")
    else:
        sys.path.insert(0, str(HERE))
        import build_v2
        lang = args[0]
        only = None
        if "--only" in args:
            only = [args[args.index("--only") + 1]]
        build_all(lang, build_v2.BRIDGE_SPEC, HERE / "bridges_signed" / lang, only)
