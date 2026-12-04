#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""페이퍼크래프트 교차편집 자산의 경로·도구 해석.

build_v2.py · signs.py · tools/make_siren.py가 함께 쓴다.
저장소를 어디에 클론했든, 어떤 작업 폴더에서 실행하든 다음 순서로 찾는다.

- 자산 루트(PKG)  = 이 파일의 부모의 부모 = `<repo>/assets/papercraft-day24`
- 무자막 원본     = `PKG/frames/film/f%05d.jpg`(있으면 우선) 또는 `PKG/film/film_nosub_1280x720_12fps.mp4`
                    ※ 2026-12-04 정리 이후 저장소에는 없다. 기본 마스터는 `assets/papercraft-v2-24fps/master/`이고
                      브리지는 그 폴더의 `signs_v2.py`가 만든다. 아래 두 경로는 다시 렌더한 로컬 작업에서만 쓴다.
- ffmpeg          = 환경변수 `FFMPEG` → PATH → 흔한 설치 경로
- 폰트            = 환경변수 `PAPERCRAFT_FONT` → Noto Sans CJK 계열 → 시스템 기본 한글 폰트
- 엔진            = 환경변수 `PAPERCRAFT_ENGINE` → 저장소 루트(engine/ 패키지가 있는 곳)
- 출력 폴더       = 환경변수 `PAPERCRAFT_OUT` → `PKG/out`

필요할 때만 환경변수로 덮어쓰면 된다.
"""
from __future__ import annotations

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent                        # assets/papercraft-day24
REPO = PKG.parents[1]                    # 저장소 루트(engine/, assets/characters, assets/backgrounds …)


def _env(*names):
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
    return None


def _first_existing(cands):
    for c in cands:
        if not c:
            continue
        p = Path(c)
        if p.exists():
            return str(p)
    return None


# ---------------------------------------------------------------- ffmpeg
FFMPEG_CANDIDATES = [
    _env("FFMPEG", "PAPERCRAFT_FFMPEG"),
    shutil.which("ffmpeg"),
    "/workspace/.local/bin/ffmpeg",
    "/usr/local/lib/python3.12/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2",
    "/opt/homebrew/bin/ffmpeg",
    "/usr/bin/ffmpeg",
]
FF = _first_existing(FFMPEG_CANDIDATES) or "ffmpeg"

# ---------------------------------------------------------------- 폰트(한·영·일 공용)
FONT_CANDIDATES = [
    _env("PAPERCRAFT_FONT", "FONT"),
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJKkr-Regular.otf",
    "/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc",
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",
    "C:/Windows/Fonts/malgun.ttf",
]
FONT = _first_existing(FONT_CANDIDATES) or (_env("PAPERCRAFT_FONT", "FONT") or "")


def need_font() -> str:
    if FONT and Path(FONT).exists():
        return FONT
    raise SystemExit(
        "한글·영어·일본어를 한 번에 찍는 폰트가 필요합니다.\n"
        "  Noto Sans CJK를 설치하거나, 폰트 파일 경로를 PAPERCRAFT_FONT로 넘기세요.\n"
        "  예) PAPERCRAFT_FONT=/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc python3 build_v2.py cards"
    )


# ---------------------------------------------------------------- 자산 위치
AUDIO = PKG / "audio"
ART = PKG / "art"
SIREN = AUDIO / "siren.wav"
AMBIENCE = AUDIO / "paper.wav"
TIMELINE = PKG / "timeline.js"

FILM_DIR = PKG / "frames/film"                       # 무자막 JPG 시퀀스(있으면 우선)
FILM_MP4 = PKG / "film/film_nosub_1280x720_12fps.mp4"  # 무자막 원본 마스터(1280×720 · 12fps)
USE_JPG = FILM_DIR.exists()

ENGINE_ROOT = Path(_env("PAPERCRAFT_ENGINE") or REPO)
OUT_DIR = Path(_env("PAPERCRAFT_OUT") or (PKG / "out"))

# 참조용: Day 24 데모에서 잘라낸 한국어 자막 박힌 브리지(새 회차에는 쓰지 않는다)
BRIDGES_REF = PKG / "bridges_ref"
DEMO = Path(_env("PAPERCRAFT_DEMO") or (PKG / "reference/day24-hybrid-demo.mp4"))


def film_input(start_sec: float, dur: float) -> list[str]:
    """브리지를 뽑을 무자막 원본 입력 인자(항상 0번 입력).

    - `frames/film/f%05d.jpg`가 있으면 프레임 번호로 정확히 시작한다(원본 방식).
    - 없으면 `film/film_nosub_1280x720_12fps.mp4`에서 `-ss`로 잘라 낸다(같은 화면).
    """
    if USE_JPG:
        return ["-framerate", "12", "-start_number", str(int(round(start_sec * 12))),
                "-i", str(FILM_DIR / "f%05d.jpg")]
    if not FILM_MP4.exists():
        raise SystemExit(
            f"무자막 12fps 원본이 없습니다: {FILM_DIR} 도 {FILM_MP4} 도 없음\n"
            "  2026-12-04부터 기본 브리지는 24fps 마스터에서 뽑습니다. "
            "`assets/papercraft-v2-24fps`에서 `python3 signs_v2.py ko|en|ja`를 쓰세요."
        )
    # JPG 시퀀스의 start_number(= round(start*12))와 정확히 같은 프레임에서 시작해야 한다.
    # 60.60 → 60.583(프레임 727)처럼 12fps 경계로 내림해 잘라야 1프레임씩 어긋나지 않는다.
    start = round(start_sec * 12) / 12
    return ["-ss", f"{start:.4f}", "-t", f"{dur:.3f}", "-i", str(FILM_MP4)]


def describe() -> str:
    return (f"PKG={PKG}\nffmpeg={FF}\nfont={FONT or '(없음)'}\n"
            f"film={'jpg 시퀀스 ' + str(FILM_DIR) if USE_JPG else 'mp4 ' + str(FILM_MP4)}\n"
            f"engine={ENGINE_ROOT}\nout={OUT_DIR}")
