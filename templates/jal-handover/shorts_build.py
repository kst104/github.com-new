#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-13 잘.의.정.바 쇼츠 2편 — 12/8 확정 네이비 카드 리스트 형식.

12/12 대비 변경: 좌우 안전 여백을 34/44px -> 96px 로 넓혀(약 9%) 썸네일·첫 화면에서
큰 글자가 좌우로 잘려 보이지 않게 했다. 썸네일도 세로 프레임을 좌우 크롭 없이
전체 폭으로 16:9(1080x608) 잘라 1280x720 으로 만든다.
"""
import json, os, subprocess, sys, math, urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
B = Path("/workspace/work/jal-1214-shorts")
VF = "/workspace/work/jal-1210/fonts/NotoSansKR.ttf"

NAVY_BG = (11, 26, 62)
NAVY_CARD = (20, 45, 104)
YELLOW = (255, 226, 0)
RED = (226, 30, 38)
WHITE = (255, 255, 255)
INK = (16, 28, 60)
HL = (255, 236, 80)

# --- 레이아웃(좌우 96px 안전 여백) ---
TITLE_BOX = (96, 56, 984, 356)
ROW_X0, ROW_X1 = 96, 984
ROW_TOP, ROW_H = 364, 94
ILLUS_BOX = (330, 1112, 750, 1310)
WARN_BOX = (96, 1324, 984, 1524)

_FC = {}


def font(weight, size):
    k = (weight, size)
    if k not in _FC:
        f = ImageFont.truetype(VF, size)
        f.set_variation_by_name("Black" if weight == "black" else "Bold")
        _FC[k] = f
    return _FC[k]


def fit(draw, parts, weight, size, max_w, min_size=22):
    while size > min_size:
        f = font(weight, size)
        if sum(draw.textlength(t, font=f) for t, _ in parts) <= max_w:
            return f
        size -= 2
    return font(weight, min_size)


def parts_centered(draw, parts, f, cy, cx=W // 2):
    total = sum(draw.textlength(t, font=f) for t, _ in parts)
    x = cx - total / 2
    for t, c in parts:
        draw.text((x, cy), t, font=f, fill=c, anchor="lm")
        x += draw.textlength(t, font=f)


def base_frame(spec):
    img = Image.new("RGB", (W, H), NAVY_BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((18, 18, W - 18, H - 18), radius=26, fill=NAVY_CARD)
    d.text((W - 54, 36), "잘.의.정.바", font=font("bold", 28), fill=WHITE, anchor="rm")
    d.rounded_rectangle(TITLE_BOX, radius=28, fill=YELLOW)
    maxw = TITLE_BOX[2] - TITLE_BOX[0] - 64
    l1 = [(t, RED if c == "red" else INK) for t, c in spec["title1"]]
    f1 = fit(d, l1, "black", 70, maxw, 40)
    parts_centered(d, l1, f1, 138)
    l2 = [(t, RED if c == "red" else INK) for t, c in spec["title2"]]
    f2 = fit(d, l2, "black", 78, maxw, 40)
    parts_centered(d, l2, f2, 254)
    d.text((W // 2, H - 84), "참고용 건강 정보입니다 · 진단과 치료는 의료진과 상담하세요",
           font=font("bold", 26), fill=(190, 205, 235), anchor="mm")
    return img


def item_geom(it):
    """줄 안 하이라이트(노란 박스)의 위치·크기를 draw_item 과 같은 식으로 계산."""
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    cx = ROW_X0 + 42
    r = 24
    left, right = it
    tx = cx + r + 16
    avail = ROW_X1 - 30 - tx
    size = 36
    while size > 22:
        fl, fr = font("bold", size), font("black", size)
        wl = d.textlength(left + " → ", font=fl)
        wr = d.textlength(right, font=fr) + 20
        if wl + wr <= avail:
            break
        size -= 2
    return tx + wl, wr, size


def pulse_patch(rx, wr, size, cy, pulse, right):
    """읽는 줄 하이라이트와 그 위 글자를 통째로 다시 그린 숨쉬는 패치(정지화면 방지)."""
    pad = 6
    wpx = int(round(wr)) + pad * 2
    hpx = int(round(size * 1.36)) + pad * 2
    patch = Image.new("RGBA", (wpx, hpx), (0, 0, 0, 0))
    d = ImageDraw.Draw(patch)
    k = 9 * pulse
    col = (min(255, int(HL[0] - k)), min(255, int(HL[1] - k * 0.4)), max(0, int(HL[2] - k * 2.4)), 255)
    d.rounded_rectangle((pad, pad, pad + wr, hpx - pad), radius=8, fill=col)
    d.text((pad + 10, hpx / 2), right, font=font("black", size), fill=INK, anchor="lm")
    return patch, (int(round(rx)) - pad, int(round(cy - hpx / 2)))


def draw_item(img, idx, it, y, alpha=1.0, focus=False):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = int(255 * alpha)
    h = ROW_H - 18
    y0 = y
    d.rounded_rectangle((ROW_X0, y0, ROW_X1, y0 + h), radius=h // 2, fill=(255, 255, 255, a))
    if focus:
        d.rounded_rectangle((ROW_X0, y0, ROW_X1, y0 + h), radius=h // 2, outline=RED + (255,), width=7)
    cx, cy, r = ROW_X0 + 42, y0 + h // 2, 24
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NAVY_CARD + (a,))
    d.text((cx, cy + 1), str(idx), font=font("black", 30), fill=(255, 255, 255, a), anchor="mm")
    left, right = it
    tx = cx + r + 16
    avail = ROW_X1 - 30 - tx
    size = 36
    while size > 22:
        fl, fr = font("bold", size), font("black", size)
        wl = d.textlength(left + " → ", font=fl)
        wr = d.textlength(right, font=fr) + 20
        if wl + wr <= avail:
            break
        size -= 2
    d.text((tx, cy), left + " → ", font=fl, fill=INK + (a,), anchor="lm")
    rx = tx + wl
    d.rounded_rectangle((rx, cy - size * 0.68, rx + wr, cy + size * 0.68), radius=8, fill=HL + (a,))
    d.text((rx + 10, cy), right, font=fr, fill=INK + (a,), anchor="lm")
    img.alpha_composite(lay)


def draw_warning(img, spec, alpha=1.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = int(255 * alpha)
    x0, y0, x1, y1 = WARN_BOX
    d.rounded_rectangle((x0, y0, x1, y1), radius=26, fill=(255, 255, 255, a), outline=RED + (a,), width=9)
    maxw = x1 - x0 - 54
    l1 = [("※ " + spec["warn1"], RED)]
    f1 = fit(d, l1, "bold", 34, maxw, 20)
    l2 = [(spec["warn2"], INK)]
    f2 = fit(d, l2, "bold", 34, maxw, 20)
    sz = min(f1.size, f2.size)
    f1 = f2 = font("bold", sz)
    d.text((W // 2, y0 + 44), "※ " + spec["warn1"], font=f1, fill=RED + (a,), anchor="mm")
    d.text((W // 2, y0 + 96), spec["warn2"], font=f2, fill=INK + (a,), anchor="mm")
    msg = spec["warn3"]
    f3 = fit(d, [(msg, RED)], "black", 50, maxw, 30)
    w3 = d.textlength(msg, font=f3)
    d.rounded_rectangle((W // 2 - w3 / 2 - 14, y0 + 130, W // 2 + w3 / 2 + 14, y0 + 208),
                        radius=12, fill=YELLOW + (a,))
    d.text((W // 2, y0 + 170), msg, font=f3, fill=RED + (a,), anchor="mm")
    img.alpha_composite(lay)


def illus_layer(path, anchor=0.45):
    x0, y0, x1, y1 = ILLUS_BOX
    w, h = x1 - x0, y1 - y0
    im = Image.open(path).convert("RGB")
    iw, ih = im.size
    tgt = w / h
    if iw / ih > tgt:
        nw = int(ih * tgt)
        im = im.crop(((iw - nw) // 2, 0, (iw + nw) // 2, ih))
    else:
        nh = int(iw / tgt)
        top = int((ih - nh) * anchor)
        im = im.crop((0, top, iw, top + nh))
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=22, fill=255)
    return im, mask


# ---------------- TTS ----------------
ENV = Path("/workspace/work/content-automation-engine/.env.typecast")
VOICE = "tc_61130cd072f7b1a0c044b7f5"   # 겅태 기본 음성(영규)
URL = "https://api.typecast.ai/v1/text-to-speech"


def tts(text, out, tempo=1.0):
    env = {}
    for line in ENV.read_text(encoding="utf-8").splitlines():
        if "=" in line and line.strip() and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    key = env.get("TYPECAST_API_KEY") or env.get("TYPECAST_KEY")
    body = {"voice_id": VOICE, "text": text, "model": "ssfm-v31", "language": "kor",
            "emotion_preset": "normal", "emotion_intensity": 1.0, "audio_tempo": tempo,
            "audio_pitch": 0, "audio_format": "wav"}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"X-API-KEY": key, "Content-Type": "application/json"}, method="POST")
    raw = urllib.request.urlopen(req, timeout=180).read()
    out = Path(out); out.parent.mkdir(parents=True, exist_ok=True)
    r = out.with_suffix(".raw"); r.write_bytes(raw)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(r), "-ar", "44100", "-ac", "1",
                    "-sample_fmt", "s16", str(out)], check=True)
    r.unlink()
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                       capture_output=True, text=True).stdout.strip()
    return float(d)


def build_audio(spec, tag):
    ad = B / "audio" / tag
    ad.mkdir(parents=True, exist_ok=True)
    segs = []
    for i, t in enumerate(spec["script"]):
        p = ad / f"seg{i:02d}.wav"
        if not p.exists():
            print(f"  tts {tag} seg{i}", flush=True)
            tts(t, p, tempo=1.12 if tag == "s2" else 1.0)
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                 capture_output=True, text=True).stdout.strip())
        segs.append((p, d))
    gap_intro, gap, tail = 0.45, 0.34, 1.2
    starts, parts, t = [], [("gap", 0.6)], 0.6
    for i, (p, d) in enumerate(segs):
        starts.append(t)
        parts.append((str(p), d))
        t += d
        g = gap_intro if i == 0 else gap
        parts.append(("gap", g))
        t += g
    total = t - (gap if len(segs) > 1 else 0) + tail
    for g in (0.6, gap_intro, gap):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
                        "-t", f"{g:.3f}", "-c:a", "pcm_s16le", str(ad / f"sil_{g:.2f}.wav")], check=True)
    listf = ad / "list.txt"
    with open(listf, "w") as f:
        for p, d in parts:
            f.write(f"file '{(ad / f'sil_{d:.2f}.wav') if p == 'gap' else p}'\n")
    out = ad / "narration.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listf),
                    "-c", "copy", str(out)], check=True)
    return out, starts, total


def add_bgm(narr, out, tag, root=196.0):
    import wave as _w
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(narr)],
                               capture_output=True, text=True).stdout.strip())
    import numpy as np
    SR = 44100
    n = int(dur * SR)
    t = np.arange(n) / SR
    prog = [0, -3, -7, -5]
    sig = np.zeros(n)
    seg = SR * 2
    for c in range(0, n, seg):
        i = (c // seg) % 4
        sl = slice(c, min(n, c + seg))
        tt = t[sl]
        r = root * 2 ** (prog[i] / 12)
        env = np.minimum(1, (tt - tt[0]) / 0.6) * np.minimum(1, np.maximum(0, (tt[-1] - tt) / 0.8 + 0.2))
        sig[sl] = (0.6 * np.sin(2 * np.pi * r * tt) + 0.3 * np.sin(2 * np.pi * r * 2 * tt)
                   + 0.2 * np.sin(2 * np.pi * r * 2.5 * tt)) * env
    fade = np.clip(np.minimum(t / 1.5, (dur - t) / 2.0), 0, 1)
    sig = sig * fade
    sig = sig / (np.abs(sig).max() + 1e-9) * 0.09
    tmp = B / "audio" / f"bgm_{tag}.wav"
    w = _w.open(str(tmp), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(sig, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(narr), "-i", str(tmp),
                    "-filter_complex", "[1:a]volume=1.0[b];[0:a][b]amix=inputs=2:duration=first:weights=1 1,"
                                       "loudnorm=I=-16:TP=-1.5:LRA=11[a]",
                    "-map", "[a]", "-ar", "44100", "-ac", "1", str(out)], check=True)
    return out


def render(spec, audio, bounds, total, out):
    n = len(spec["items"])
    base = base_frame(spec).convert("RGBA")
    illus = illus_layer(spec["illus"], spec.get("illus_anchor", 0.45))
    rows = [(k + 1, it, ROW_TOP + k * ROW_H) for k, it in enumerate(spec["items"])]

    N = int(round(total * FPS))
    bs = [int(round(b * FPS)) for b in bounds]
    wstart = bs[n] if len(bs) > n else N
    trans = 7

    def state(focus=None, warn_a=0.0):
        img = base.copy()
        for num, payload, y in rows:
            draw_item(img, num, payload, y, 1.0, focus=(num == focus))
        if warn_a > 0:
            draw_warning(img, spec, warn_a)
        return img.convert("RGB")

    cache = {"none": state(None, 0.0), "warn": state(None, 1.0)}
    for k in range(1, n + 1):
        cache[f"f{k}"] = state(k)
    geoms = {k + 1: item_geom(it) for k, it in enumerate(spec["items"])}

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio),
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "superfast", "-crf", "21", "-threads", "4",
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1",
           "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.3f}", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(N):
        k = 0
        for j, b in enumerate(bs[:n]):
            if i >= b:
                k = j + 1
        if i >= wstart:
            key = "warn" if i >= wstart + trans else f"f{n}"
            img = cache[key].copy()
            if i < wstart + trans:
                img = Image.blend(img, cache["warn"], (i - wstart + 1) / trans)
        else:
            key = f"f{k}" if k > 0 else "none"
            img = cache[key].copy()
            if k > 0 and i - bs[k - 1] < trans:
                p = (i - bs[k - 1] + 1) / trans
                img = Image.blend(cache[f"f{k-1}"] if k > 1 else cache["none"], img, p)
        # 읽는 줄 하이라이트 숨쉬기 — 매 프레임 변화를 만들어 정지화면 0건 유지
        if k > 0 and i < wstart:
            rx, wr, sz = geoms[k]
            cy = ROW_TOP + (k - 1) * ROW_H + (ROW_H - 18) // 2
            patch, pos = pulse_patch(rx, wr, sz, cy, 1 - abs(math.sin(2 * math.pi * i / 36)),
                                     spec["items"][k - 1][1])
            img.paste(patch, pos, patch)
        dy = int(round(8 * math.sin(2 * math.pi * i / 52)))
        img.paste(illus[0], (ILLUS_BOX[0], ILLUS_BOX[1] + dy), illus[1])
        s = 1.0 + 0.018 * (i / max(1, N - 1))
        w, h = int(round(W / s)), int(round(H / s))
        left, top = (W - w) // 2, (H - h) // 2
        frame = img.crop((left, top, left + w, top + h)).resize((W, H), Image.BILINEAR)
        proc.stdin.write(frame.tobytes())
        if i % 400 == 0:
            print(f"  {i}/{N}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("rendered", out)


def ts(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def make_srt(spec, starts, total, out):
    lines = []
    for i, t in enumerate(spec["script"]):
        st = starts[i]
        en = starts[i + 1] - (0.45 if i == 0 else 0.34) if i + 1 < len(starts) else total
        lines.append(f"{i+1}\n{ts(st)} --> {ts(en)}\n{t}\n")
    Path(out).write_text("\n".join(lines), encoding="utf-8")


def make_thumb(mp4, out, tsec=0.3):
    """세로 프레임을 좌우 크롭 없이 전체 폭으로 16:9 잘라 1280x720."""
    tmp = B / "_th_raw.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tsec}", "-i", str(mp4), "-vframes", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB")
    ch = int(W * 9 / 16)          # 607
    top = 28
    im = im.crop((0, top, W, top + ch)).resize((1280, 720), Image.LANCZOS)
    im.save(out, quality=94)
    tmp.unlink()
    print("thumb", out)


def make_cover(mp4, out, tsec=1.5):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tsec}", "-i", str(mp4), "-vframes", "1", str(out)], check=True)
    print("cover", out)


def preview(mp4, outjpg, times):
    frames = []
    for k, tsec in enumerate(times):
        p = B / f"_pv_{Path(mp4).stem}_{k}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{tsec}", "-i", str(mp4), "-vframes", "1", str(p)], check=False)
        frames.append(Image.open(p).convert("RGB").resize((430, 764), Image.LANCZOS))
    sheet = Image.new("RGB", (430 * len(frames) + 10 * (len(frames) - 1), 764), (255, 255, 255))
    x = 0
    for f in frames:
        sheet.paste(f, (x, 0)); x += 430 + 10
    sheet.save(outjpg, quality=92)
    print("preview", outjpg)


if __name__ == "__main__":
    which = sys.argv[1]
    spec = json.load(open(B / f"spec_{which}.json"))
    total_audio, starts, total = build_audio(spec, which)
    audio = add_bgm(total_audio, B / "audio" / f"{which}_mix.wav", which)
    bounds = [max(0.0, s - 0.12) for s in starts[1:]]
    total = max(total, starts[-1] + 4.5)
    mp4 = B / f"shorts_{which}.mp4"
    render(spec, audio, bounds, total, mp4)
    make_srt(spec, starts, total, B / f"{which}.srt")
    make_thumb(mp4, B / f"{which}_thumb.jpg")
    make_cover(mp4, B / f"{which}_cover.jpg")
    preview(mp4, B / f"{which}_preview.jpg", [0.3] + [min(total - 0.5, b + 0.5) for b in bounds[:-1][:7]])
    print("audio", total_audio, "total", total, "bounds", bounds)
