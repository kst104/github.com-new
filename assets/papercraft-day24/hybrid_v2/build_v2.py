#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Day 24 페이퍼크래프트 × 잘.의.정.바 캐릭터 교차편집(v2).

- 구급차 주행/도착 구간은 `frames/film`(무자막)에서 브리지로 뽑고, 상단 정거장 표지와
  주행 사이렌을 얹는다(`signed` = signs.py, 2026-12-04 표준).
- 정류장 사이에 (원인)(진단)(치료)(예방·주의) 카드 + 2D 종이인형 캐릭터 설명 컷을 끼운다.
- 캐릭터 설명 음성은 기존 Typecast 나레이션(work/papercraft-day24/audio/beat*.mp3)을 그대로 재사용.

사용(이 폴더에서 그대로):
    python3 build_v2.py info                 # 경로·ffmpeg·폰트·원본 확인
    python3 build_v2.py bridges              # (참조 재현용) Day 24 데모에서 자막 박힌 클립
    python3 build_v2.py signed ko|en|ja      # ★표준: 무자막 원본 + 정거장 표지 + 사이렌
    python3 build_v2.py cards
    python3 build_v2.py sect 1|2|3|4
    python3 build_v2.py endcard
    python3 build_v2.py assemble bridges_signed/ko

경로는 저장소 안에서 자동으로 찾는다(papercraft_cfg.py). 다른 곳에 두려면
FFMPEG · PAPERCRAFT_FONT · PAPERCRAFT_ENGINE · PAPERCRAFT_OUT 환경변수를 쓴다.

2026-12-04 승태 님 지시로 표준 브리지는 `signed`(= signs.py)로 만든다.
  주행: 삐요삐요 사이렌 + 상단 정거장 표지 → 정차: 사이렌 정지·표지 '도착' 강조
  → 약 1초 글씨 전환 카드 → 캐릭터 해설.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import papercraft_cfg as cfg  # noqa: E402

PKG = cfg.PKG
ENGINE_ROOT = cfg.ENGINE_ROOT
sys.path.insert(0, str(ENGINE_ROOT))

FF = cfg.FF
FONT = cfg.FONT

DEMO = cfg.DEMO                      # 참조 재현(`bridges`)에만 쓴다. 없으면 건너뛴다
BRIDGES = cfg.BRIDGES_REF            # 참조용(데모에서 자른 한국어 자막 클립)
AUDIO = cfg.AUDIO
OUT_DIR = cfg.OUT_DIR
OUT = OUT_DIR / "hybrid_final.mp4"   # assemble 결과 기본 경로(브리지 폴더 이름이 언어면 hybrid_{lang}.mp4)

BRIDGE_SPEC = {
    "op":  (0.00, 14.60),
    "b12": (34.60, 39.10),
    "b23": (60.60, 64.95),
    "b34": (96.70, 101.40),
    "end": (115.20, 132.18),
}


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"FAIL {cmd[:4]}...\n{r.stderr[-2500:]}")
    return r


def probe(path) -> float:
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    for line in p.stderr.split("\n"):
        if "Duration:" in line:
            h, m, s = line.split("Duration:")[1].split(",")[0].strip().split(":")
            return float(h) * 3600 + float(m) * 60 + float(s)
    raise RuntimeError(f"duration? {path}")


# ------------------------------------------------------------------ 브리지
def build_bridges():
    """Day 24 데모(영상)에서 한국어 자막이 박힌 브리지를 다시 뽑는다.

    참조 재현용이다. 새 회차·다른 언어는 `signed`(signs.py)로 무자막 원본에서 뽑는다.
    """
    if not Path(DEMO).exists():
        raise SystemExit(f"참조 데모 영상이 없습니다: {DEMO}\n"
                         "이 명령은 참조 재현 전용입니다. 새 회차는 `signed ko|en|ja`를 쓰세요.")
    BRIDGES.mkdir(parents=True, exist_ok=True)
    for name, (a, b) in BRIDGE_SPEC.items():
        dst = BRIDGES / f"bridge_{name}.mp4"
        dur = b - a
        run([FF, "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{dur:.3f}", "-i", str(DEMO),
             "-vf", "scale=1920:1080:flags=lanczos,fps=24,setsar=1",
             "-af", "aresample=48000,aformat=channel_layouts=stereo,"
                    f"afade=t=in:st=0:d=0.12,afade=t=out:st={max(0.0, dur - 0.15):.2f}:d=0.15",
             "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
             "-movflags", "+faststart", str(dst)])
        print(f"  bridge {name}: {dur:.2f}s  {dst.stat().st_size/1e6:.1f}MB")


# ------------------------------------------------------------------ 챕터 카드
# 문구는 `cards.json`(있으면)에서 읽는다. 없으면 Day 24 기본값을 쓴다.
# cards.json 모양:
#   {"header": {"ko": "Day 27 · 겨울 한파와 동상", "en": "...", "ja": "..."},
#    "cards": {"ko": [{key,no,frame,title,sub} ×4], "en": [...], "ja": [...]},
#    "endcard": {"ko": {conclusion:[두 줄], signature, next}, "en": {...}, "ja": {...}}}
LABELS = {
    "ko": {"brand": "잘.의.정.바", "stop": "정류장 {n}", "footer": "자세한 칼럼은 댓글 참조"},
    "en": {"brand": "MedFact Check", "stop": "STOP {n}", "footer": "Full column in the comments"},
    "ja": {"brand": "医療の真実チェック", "stop": "停留所 {n}", "footer": "詳しいコラムはコメント欄"},
}
CARD_LANG = "ko"
HEADER_TEXT = "Day 24 · 소아 고열과 열성경련"

CARDS = [
    {"key": "card1", "no": "1", "frame": "( 원인 )",
     "title": "왜 아이의 열은 오르는가", "sub": "열은 병이 아니라, 몸이 싸우는 방식"},
    {"key": "card2", "no": "2", "frame": "( 진단 )",
     "title": "지금 이 아이, 위험한가", "sub": "39도라는 숫자보다 먼저 볼 것"},
    {"key": "card3", "no": "3", "frame": "( 치료 )",
     "title": "경련이 시작됐을 때", "sub": "옆으로 눕히고, 시간을 잰다"},
    {"key": "card4", "no": "4", "frame": "( 예방 · 주의 )",
     "title": "집에서 놓치면 안 되는 것", "sub": "작은 체중, 짧은 시간이 더 위험하다"},
]

ENDCARD = {
    "conclusion": ["열을 없애는 것이 아니라,", "위험한 신호를 놓치지 않는 것"],
    "signature": "잘.의.정.바였습니다",
    "next": "다음 편 · 밤에 가슴이 답답할 때",
    "big_no": "24",
}

SPEC_FILE = HERE / "cards.json"


def _pick(entry):
    """언어별 dict면 현재 언어, 없으면 ko를 꺼낸다."""
    if isinstance(entry, dict):
        return entry.get(CARD_LANG) or entry.get("ko")
    return entry


def load_spec():
    """cards.json(회차 문구)을 읽어 전역 CARDS·HEADER_TEXT·ENDCARD를 바꾼다."""
    global CARDS, HEADER_TEXT, ENDCARD
    if not SPEC_FILE.exists():
        return
    spec = json.loads(SPEC_FILE.read_text(encoding="utf-8"))
    if spec.get("header"):
        HEADER_TEXT = _pick(spec["header"]) or HEADER_TEXT
    if spec.get("cards"):
        CARDS = _pick(spec["cards"]) or CARDS
    if spec.get("endcard"):
        base = dict(ENDCARD)
        base.update(_pick(spec["endcard"]) or {})
        ENDCARD = base


def _mk_card(spec, out_png: Path):
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    def f(size):
        return ImageFont.truetype(cfg.need_font(), size)

    labels = LABELS.get(CARD_LANG, LABELS["ko"])

    def bold(d, xy, text, font, fill, anchor=None, w=2):
        x, y = xy
        for dx in range(-w, w + 1):
            for dy in range(-w, w + 1):
                d.text((x + dx, y + dy), text, font=font, fill=fill, anchor=anchor)

    W, H = 2100, 1182
    ink, orange, grey = (42, 33, 24), (214, 96, 40), (104, 90, 74)

    img = Image.new("RGB", (W, H), (246, 239, 226))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 7):
        d.line([(0, y), (W, y)], fill=(241, 233, 219))
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse([-W * 0.35, -H * 0.55, W * 1.35, H * 1.6], fill=95)
    vig = vig.filter(ImageFilter.GaussianBlur(110))
    img = Image.composite(img, Image.new("RGB", (W, H), (230, 220, 202)), vig)
    d = ImageDraw.Draw(img)

    d.rectangle([96, 96, 106, 152], fill=orange)
    bold(d, (126, 100), labels["brand"], f(40), ink, w=1)
    d.text((W - 96, 118), HEADER_TEXT, font=f(30), fill=grey, anchor="ra")
    d.line([(96, 192), (W - 96, 192)], fill=(216, 202, 180), width=3)

    d.text((100, 302), labels["stop"].format(n=spec['no']), font=f(44), fill=orange)
    # 오른쪽 여백을 채우는 큰 유품 숫자
    d.text((W - 120, 300), f"0{spec['no']}", font=f(560), fill=(231, 219, 198), anchor="ra")
    bold(d, (92, 372), spec["frame"], f(150), ink, w=3)
    d.rounded_rectangle([106, 588, 406, 602], radius=7, fill=orange)
    bold(d, (98, 656), spec["title"], f(78), ink, w=2)
    d.text((104, 792), spec["sub"], font=f(44), fill=grey)
    d.text((W - 96, H - 100), labels["footer"], font=f(26), fill=(158, 142, 122), anchor="ra")
    img.save(out_png)


def build_cards():
    cdir = HERE / "cards"
    cdir.mkdir(exist_ok=True)
    paper = cfg.AMBIENCE
    offsets = {"card1": 12.0, "card2": 36.0, "card3": 62.0, "card4": 98.0}
    for spec in CARDS:
        png = cdir / f"{spec['key']}.png"
        _mk_card(spec, png)
        dst = cdir / f"{spec['key']}.mp4"
        dur = CARD_DUR
        n = int(dur * 24)
        # 카드 배경에는 페이퍼크래프트 앰비언스를 아주 옅게 깔아 준다
        run([FF, "-y", "-v", "error", "-loop", "1", "-i", str(png),
             "-ss", f"{offsets[spec['key']]:.2f}", "-t", f"{dur:.2f}", "-i", str(paper),
             "-t", f"{dur:.2f}",
             "-vf", (f"zoompan=z='1.03+0.03*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                     f":d={n}:s=1920x1080:fps=24,setsar=1,format=yuv420p"),
             "-af", (f"aresample=48000,aformat=channel_layouts=stereo,volume=1.9,"
                     f"afade=t=in:st=0:d=0.25,afade=t=out:st={dur - 0.5:.2f}:d=0.5"),
             "-map", "0:v", "-map", "1:a",
             "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-shortest", str(dst)])
        print(f"  card {spec['key']} -> {dst.name} ({probe(str(dst)):.2f}s)")


# ------------------------------------------------------------------ 캐릭터 섹션 정의
DOCTOR = [{"name": "doctor", "height": 600, "cx": 1230}]
DOCTOR_MEMO = [{"name": "doctor", "height": 600, "cx": 1420}]
WOMAN_DOCTOR = [{"name": "adult_woman", "height": 560, "cx": 470},
                {"name": "doctor", "height": 625, "cx": 1300}]

SECTIONS = {
    1: {"chapter": "1. 원인", "beats": [
        dict(i=1, caption="열은 병이 아니라 몸이 싸우는 방식", cast=DOCTOR),
        dict(i=2, caption="체온 기준점을 올리는 사이토카인", cast=DOCTOR_MEMO,
             badge="시상하부 · 사이토카인",
             memo=["열은 병이 아니라 반응", "시상하부가 기준점을 정함",
                   "사이토카인이 기준점을 올림", "열 높이 = 위험도 아님"]),
        dict(i=3, caption="목표는 열을 없애는 게 아닙니다", cast=DOCTOR),
        dict(i=4, caption="열성경련은 열 높이보다 아이의 소인", cast=DOCTOR),
    ]},
    2: {"chapter": "2. 진단", "beats": [
        dict(i=5, caption="39도보다 아이의 상태가 먼저", cast=DOCTOR),
        dict(i=6, caption="눈 맞춤 · 목 가누기 · 소변", cast=WOMAN_DOCTOR,
             badge="먼저 볼 세 가지"),
        dict(i=7, caption="단순형: 5분 안에 멈추고 한 번", cast=WOMAN_DOCTOR),
        dict(i=8, caption="복합형: 15분 이상 · 하루 2회 · 한쪽만", cast=WOMAN_DOCTOR,
             badge="복합형이면 병원으로"),
    ]},
    3: {"chapter": "3. 치료", "beats": [
        dict(i=9, caption="시간부터 재고, 옆으로 눕히기", cast=DOCTOR_MEMO,
             memo=["경련이 시작되면", "1. 옆으로 눕히기", "2. 시간 재기",
                   "3. 5분 넘으면 119", "4. 입에 아무것도 넣지 않기"]),
        dict(i=10, caption="입에 아무것도 넣지 않습니다", cast=DOCTOR_MEMO),
        dict(i=11, caption="5분 초과 · 하루 내 반복 → 119", cast=DOCTOR_MEMO,
             badge="5분 넘으면 119"),
        dict(i=12, caption="해열제 용량은 몸무게로", cast=DOCTOR),
        dict(i=13, caption="아세트아미노펜 4~6시간 · 이부프로펜 6~8시간", cast=DOCTOR),
        dict(i=14, caption="집에서 교차복용은 권하지 않습니다", cast=DOCTOR),
        dict(i=15, caption="먹인 시간과 약 이름을 기록", cast=DOCTOR),
    ]},
    4: {"chapter": "4. 예방 · 주의", "beats": [
        dict(i=16, caption="3개월 미만 발열은 즉시 병원", cast=DOCTOR,
             badge="3개월 미만 = 즉시"),
        dict(i=17, caption="입 벌리기 · 찬물 닦기 금지", cast=DOCTOR_MEMO,
             memo=["하면 안 되는 것", "억지로 입 벌리기", "찬물로 닦기"]),
        dict(i=18, caption="한 시간에 한 번 확인, 부모가 먼저 자기", cast=DOCTOR_MEMO),
    ]},
}

GAP = 0.32
TAIL = 0.85
LEAD = 0.38
CARD_DUR = 1.95


def _timeline_data():
    src = cfg.TIMELINE.read_text(encoding="utf-8")
    return json.loads(src[src.index("{"):src.rindex("}") + 1])


def build_sect(no: int):
    from engine.paperdoll_long_16x9 import render_video, set_theme
    from engine.paperdoll_video_engine import audio_envelope, probe_duration
    import engine.paperdoll_long_16x9 as PL
    from PIL import Image, ImageDraw

    # 장 상단 배너를 크고 또렷하게(전환 카드와 같은 (원인)(진단) 표기 흐름)
    def _big_banner(chapter):
        if not chapter:
            return None
        f, bb = PL.fit_font(chapter, 1100, 46, 28)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        pad_x, pad_y = 34, 16
        panel = PL.rounded_panel((tw + pad_x * 2 + 16, th + pad_y * 2), 14, (18, 18, 18, 196))
        d = ImageDraw.Draw(panel)
        d.rounded_rectangle([0, 0, 9, panel.height - 1], radius=4, fill=PL.ORANGE + (255,))
        PL.bold_text(d, (pad_x + 16, pad_y - 2), chapter, f, (255, 255, 255, 250), weight=1)
        return panel
    PL._banner_img = _big_banner

    def _big_badge(text):
        f, bb = PL.fit_font(text, 1200, 38, 24)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        panel = PL.rounded_panel((tw + 60, th + 30), 14, PL.ORANGE + (245,))
        d = ImageDraw.Draw(panel)
        d.text((panel.width // 2, panel.height // 2), text, font=f, fill=(255, 255, 255), anchor="mm")
        return panel

    PL._badge_img = _big_badge

    tl = _timeline_data()
    src = {b["i"]: b for b in tl["beats"]}
    spec = SECTIONS[no]
    beats = []
    for sb in spec["beats"]:
        i = sb["i"]
        b = {"speaker": "doctor", "chapter": spec["chapter"], "caption": sb["caption"],
             "text": src[i]["text"], "cast": sb["cast"], "audio": str(AUDIO / src[i]["file"])}
        for k in ("badge", "memo"):
            if sb.get(k):
                b[k] = sb[k]
        b["dur"] = probe_duration(Path(b["audio"]))
        b["env"] = audio_envelope(b["audio"])
        beats.append(b)

    # 오디오 트랙: 비트 + 간격 + 꼬리
    inputs = []
    for b in beats:
        inputs += ["-i", b["audio"]]
    n = len(beats)
    parts = [f"[{k}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
             f"apad=pad_dur={GAP}[a{k}]" for k in range(n)]
    parts.append("".join(f"[a{k}]" for k in range(n)) + f"concat=n={n}:v=0:a=1[cat]")
    parts.append(f"[cat]adelay={int(LEAD*1000)}:all=1,apad=pad_dur={TAIL}[out]")
    wav = HERE / f"audio_sect{no}.wav"
    run([FF, "-y", "-v", "error", *inputs, "-filter_complex", ";".join(parts),
         "-map", "[out]", "-c:a", "pcm_s16le", "-ar", "48000", str(wav)])

    timeline, acc = [], LEAD
    for k, b in enumerate(beats):
        dur = b["dur"] + (GAP if k < len(beats) - 1 else TAIL)
        timeline.append({"start": round(acc, 3), "end": round(acc + dur, 3), "dur": round(dur, 3)})
        acc += dur

    set_theme(title="잘못된 의료 정보 바로잡기")
    # 캐릭터 컷도 렌더 맨 아래에서 폰트를 쓴다(환경변수 PAPERCRAFT_FONT 반영)
    import engine.paperdoll_video_engine as PVE
    if FONT and Path(FONT).exists():
        PVE.FONT_REG = FONT
    dst = HERE / f"sect{no}.mp4"
    render_video(beats, timeline, str(dst), "소아 고열과 열성경련", str(wav))
    print(f"  sect{no}: {timeline[-1]['end']:.2f}s -> {dst} ({dst.stat().st_size/1e6:.1f}MB)")


# ------------------------------------------------------------------ 엔딩 카드(기존 클로징 자막 위에 깔끔하게 덮는다)
def build_endcard(bridge_dir=None):
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    def f(size):
        return ImageFont.truetype(cfg.need_font(), size)

    def bold(d, xy, text, font, fill, anchor=None, w=2):
        x, y = xy
        for dx in range(-w, w + 1):
            for dy in range(-w, w + 1):
                d.text((x + dx, y + dy), text, font=font, fill=fill, anchor=anchor)

    labels = LABELS.get(CARD_LANG, LABELS["ko"])
    lines = ENDCARD.get("conclusion") or ["", ""]
    lines = (lines + ["", ""])[:2]

    W, H = 2100, 1182
    ink, orange, grey = (42, 33, 24), (214, 96, 40), (106, 92, 76)

    img = Image.new("RGB", (W, H), (246, 239, 226))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 7):
        d.line([(0, y), (W, y)], fill=(241, 233, 219))
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse([-W * 0.35, -H * 0.55, W * 1.35, H * 1.6], fill=95)
    vig = vig.filter(ImageFilter.GaussianBlur(110))
    img = Image.composite(img, Image.new("RGB", (W, H), (230, 220, 202)), vig)
    d = ImageDraw.Draw(img)

    d.rectangle([96, 96, 106, 152], fill=orange)
    bold(d, (126, 100), labels["brand"], f(40), ink, w=1)
    d.text((W - 96, 118), HEADER_TEXT, font=f(30), fill=grey, anchor="ra")
    d.line([(96, 192), (W - 96, 192)], fill=(216, 202, 180), width=3)

    d.text((W - 120, 300), str(ENDCARD.get("big_no", "")), font=f(520), fill=(231, 219, 198), anchor="ra")

    d.text((100, 372), "오늘의 결론" if CARD_LANG == "ko" else
           ("TODAY'S POINT" if CARD_LANG == "en" else "今日の結論"), font=f(40), fill=orange)
    bold(d, (96, 442), lines[0], f(88), ink, w=2)
    bold(d, (96, 566), lines[1], f(88), ink, w=2)
    d.rounded_rectangle([104, 700, 404, 714], radius=7, fill=orange)

    d.text((100, 780), ENDCARD.get("signature", labels["brand"]), font=f(56), fill=grey)
    if ENDCARD.get("next"):
        d.text((100, 900), ENDCARD["next"], font=f(40), fill=(140, 124, 106))
    d.text((W - 96, H - 100), labels["footer"], font=f(26), fill=(158, 142, 122), anchor="ra")

    png = HERE / "cards" / "endcard.png"
    img.save(png)

    # 11초 카드 영상(아주 느린 줌) → 알파 페이드 인
    dur = 12.4
    n = int(dur * 24)
    card = HERE / "cards" / "endcard.mp4"
    run([FF, "-y", "-v", "error", "-loop", "1", "-i", str(png), "-t", f"{dur:.2f}",
         "-vf", (f"zoompan=z='1.0+0.03*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                 f":d={n}:s=1920x1080:fps=24,setsar=1,format=yuv420p"),
         "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
         "-r", "24", str(card)])

    # 브리지 엔딩에서 0.9초 크로스디졸브로 엔딩 카드로 넘어간다(원본 오디오는 그대로)
    bridge_dir = _resolve_bridge_dir(bridge_dir)
    end_bridge = bridge_dir / "bridge_end.mp4"
    if not end_bridge.exists():
        raise SystemExit(f"엔딩 브리지가 없습니다: {end_bridge}\n"
                         f"`python3 build_v2.py signed {CARD_LANG}`를 먼저 실행하세요.")
    dst = HERE / "end_mixed.mp4"
    run([FF, "-y", "-v", "error", "-i", str(end_bridge), "-i", str(card),
         "-filter_complex", "[0:v][1:v]xfade=transition=fade:duration=0.9:offset=5.15[v]",
         "-map", "[v]", "-map", "0:a", "-t", f"{probe(str(end_bridge)):.2f}",
         "-c:v", "libx264", "-preset", "fast", "-crf", "17",
         "-pix_fmt", "yuv420p", "-c:a", "copy", "-r", "24", str(dst)])
    print(f"  endcard -> {dst} ({probe(str(dst)):.2f}s)")


# ------------------------------------------------------------------ 최종 합성
XF = 0.45
SR = 48000


def _read_wav(path: Path):
    import numpy as np
    import wave
    with wave.open(str(path), "rb") as w:
        n, ch, sw = w.getnframes(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(n)
    assert sw == 2
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    a = a.reshape(-1, ch)
    if ch == 1:
        a = np.repeat(a, 2, axis=1)
    return a


def _seg_audio(src: Path, out: Path, num_ch=2):
    run([FF, "-y", "-v", "error", "-i", str(src), "-vn",
         "-af", "aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo",
         "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(out)])


def info():
    print(cfg.describe())
    print(f"siren={'있음' if cfg.SIREN.exists() else '없음'}  ambience={'있음' if cfg.AMBIENCE.exists() else '없음'}")
    if Path(FONT).exists():
        print("font OK")


def build_signed(lang: str = "ko"):
    """정거장 표지 + 사이렌이 들어간 표준 브리지 5개를 만든다(signs.py)."""
    import signs
    out = HERE / "bridges_signed" / lang
    signs.build_all(lang, BRIDGE_SPEC, out)
    print(f"  -> {out}")
    return out


def _resolve_bridge_dir(arg=None):
    """`bridges/ko`처럼 상대 경로를 cwd·hybrid_v2·자산 루트에서 차례로 찾는다.

    인자를 안 주면 예전 `bridges_signed/{lang}` → 새 기본 마스터 `papercraft-v2-24fps/bridges/{lang}`
    순으로 찾는다(2026-12-04 기본 마스터 교체).
    """
    if arg is None:
        legacy = Path("bridges_signed") / CARD_LANG
        v2 = PKG.parent / "papercraft-v2-24fps" / "bridges" / CARD_LANG
        arg = legacy if (legacy / "bridge_op.mp4").exists() else v2
    p = Path(arg)
    cands = [p] if p.is_absolute() else [p, HERE / p, PKG / p]
    for c in cands:
        if (c / "bridge_op.mp4").exists() or (c / "bridge_end.mp4").exists():
            return c
    return cands[0]


def assemble(bridge_dir=None):
    import numpy as np
    import wave

    bridge_dir = _resolve_bridge_dir(bridge_dir)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    lang = bridge_dir.name if bridge_dir.name in ("ko", "en", "ja") else "final"
    out_path = OUT_DIR / f"hybrid_{lang}.mp4"
    seq = ["bridge_op", "card1", "sect1", "bridge_b12", "card2", "sect2",
           "bridge_b23", "card3", "sect3", "bridge_b34", "card4", "sect4", "end_mixed"]
    paths = []
    for name in seq:
        if name.startswith("bridge_"):
            p = bridge_dir / f"{name}.mp4"
        elif name == "end_mixed":
            p = HERE / "end_mixed.mp4"
        elif name.startswith("card"):
            p = HERE / "cards" / f"{name}.mp4"
        else:
            p = HERE / f"{name}.mp4"
        if not p.exists():
            raise SystemExit(f"missing {p}")
        paths.append(p)
    durs = [probe(str(p)) for p in paths]
    print("  segments:", [f"{n}:{d:.2f}" for n, d in zip(seq, durs)])

    # 1) 비디오: xfade 체인 (오디오 없이)
    cmd = [FF, "-y", "-v", "error"]
    for p in paths:
        cmd += ["-i", str(p)]
    parts = []
    prev = "0:v"
    acc = durs[0]
    for k in range(1, len(paths)):
        off = acc - XF
        parts.append(f"[{prev}][{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{k}]")
        prev = f"v{k}"
        acc = acc + durs[k] - XF
    total = acc
    cmd += ["-filter_complex", ";".join(parts), "-map", f"[{prev}]", "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
            "-r", "24", str(HERE / "video_merged.mp4")]
    run(cmd)
    print(f"  video merged: {total:.2f}s")

    # 2) 오디오: 등출력 크로스페이드로 직접 합성
    awavs = []
    for k, p in enumerate(paths):
        out = HERE / f"a_{k:02d}.wav"
        _seg_audio(p, out)
        seg = _read_wav(out)
        want = int(round(durs[k] * SR))
        if len(seg) < want:
            seg = np.concatenate([seg, np.zeros((want - len(seg), 2), dtype=np.float32)], axis=0)
        else:
            seg = seg[:want]
        awavs.append(seg)
    xf = int(round(XF * SR))
    ramp = np.linspace(0.0, 1.0, xf, dtype=np.float32)[:, None]
    a_out, a_in = np.cos(ramp * np.pi / 2), np.sin(ramp * np.pi / 2)   # 등출력
    mix = awavs[0]
    for nxt in awavs[1:]:
        mix = mix.copy()
        tail = mix[-xf:] * a_out
        head = nxt[:xf] * a_in
        mix = np.concatenate([mix[:-xf], tail + head, nxt[xf:]], axis=0)
    mix = np.clip(mix, -1.0, 1.0)
    wav_out = HERE / "audio_final.wav"
    with wave.open(str(wav_out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767.0).astype(np.int16).tobytes())
    a_dur = len(mix) / SR
    print(f"  audio final: {a_dur:.2f}s (video {total:.2f}s)")

    # 3) 최종 인코딩(라우드니스 균일화 포함)
    # 라우드니스 2패스(측정 → 선형 적용)
    import json as _json
    meas = run([FF, "-hide_banner", "-i", str(wav_out), "-af",
                "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "/dev/null"])
    blob = meas.stderr[meas.stderr.rindex("{"):meas.stderr.rindex("}") + 1]
    m = _json.loads(blob)
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:"
          f"linear=true,aresample=48000")
    print("  loudnorm:", ln)
    run([FF, "-y", "-v", "error", "-i", str(HERE / "video_merged.mp4"), "-i", str(wav_out),
         "-filter_complex", f"[1:a]{ln}[aout]",
         "-map", "0:v", "-map", "[aout]", "-shortest",
         "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "29",
         "-maxrate", "1050k", "-bufsize", "2300k", "-pix_fmt", "yuv420p", "-g", "48",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-c:a", "aac", "-b:a", "96k", "-ar", "48000",
         "-movflags", "+faststart", "-r", "24", str(out_path)])
    print(f"  -> {out_path} ({out_path.stat().st_size/1e6:.1f}MB, {probe(str(out_path)):.2f}s)")
    return seq, durs, total


if __name__ == "__main__":
    args = list(sys.argv[1:])
    if "--lang" in args:                      # cards·endcard 문구 언어(ko|en|ja)
        i = args.index("--lang")
        CARD_LANG = args[i + 1]
        del args[i:i + 2]
    if "--spec" in args:                      # 회차 문구 JSON 경로(기본 cards.json)
        i = args.index("--spec")
        SPEC_FILE = Path(args[i + 1])
        del args[i:i + 2]
    what = args[0] if args else "help"
    load_spec()

    if what in ("info", "paths"):
        info()
    elif what == "bridges":
        build_bridges()
    elif what == "cards":
        build_cards()
    elif what == "sect":
        build_sect(int(args[1]))
    elif what == "endcard":
        build_endcard(args[1] if len(args) > 1 else None)
    elif what == "signed":
        lang = args[1] if len(args) > 1 else "ko"
        if "--lang" not in sys.argv[1:]:
            CARD_LANG = lang
            load_spec()
        build_signed(lang)
    elif what == "assemble":
        assemble(args[1] if len(args) > 1 else None)
    else:
        print(__doc__)
