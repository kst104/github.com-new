"""잘.의.정.바 — 건강바다TV 형식 N가지 체크리스트 쇼츠 생성기 (1080x1920, 30fps)."""
import json, os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
BLACK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

NAVY_BG = (11, 26, 62)
NAVY_CARD = (20, 45, 104)
YELLOW = (255, 226, 0)
RED = (226, 30, 38)
WHITE = (255, 255, 255)
INK = (16, 28, 60)
HL = (255, 236, 80)


def font(path, size):
    return ImageFont.truetype(path, size, index=1)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def fit(draw, parts, path, size, max_w, min_size=28):
    """parts: list of (text, color). Shrink font until it fits."""
    while size > min_size:
        f = font(path, size)
        if sum(text_w(draw, t, f) for t, _ in parts) <= max_w:
            return f
        size -= 2
    return font(path, min_size)


def draw_parts_centered(draw, parts, f, cy, cx=W // 2):
    total = sum(text_w(draw, t, f) for t, _ in parts)
    x = cx - total / 2
    for t, c in parts:
        draw.text((x, cy), t, font=f, fill=c, anchor="lm")
        x += text_w(draw, t, f)


def base_frame(spec):
    img = Image.new("RGB", (W, H), NAVY_BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((28, 28, W - 28, H - 28), radius=44, fill=NAVY_CARD)
    # channel tag
    tag = font(BOLD, 34)
    d.text((W - 70, 86), "잘.의.정.바", font=tag, fill=WHITE, anchor="rm")
    # title box
    d.rounded_rectangle((60, 130, W - 60, 430), radius=36, fill=YELLOW)
    l1 = spec["title1"]  # list of [text, "red"|"ink"]
    l1p = [(t, RED if c == "red" else INK) for t, c in l1]
    f1 = fit(d, l1p, BLACK, 74, W - 180)
    draw_parts_centered(d, l1p, f1, 218)
    l2p = [(t, RED if c == "red" else INK) for t, c in spec["title2"]]
    f2 = fit(d, l2p, BLACK, 86, W - 160)
    draw_parts_centered(d, l2p, f2, 338)
    return img


def layout(spec):
    """Compute y positions for headers and items."""
    y = 470
    rows = []
    for block in spec["blocks"]:
        if block.get("header"):
            rows.append(("header", block["header"], y))
            y += 66
        for it in block["items"]:
            rows.append(("item", it, y))
            y += spec.get("row_h", 112)
    return rows, y


def draw_item(img, idx, it, y, row_h, alpha=1.0, focus=False):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    a = int(255 * alpha)
    x0, x1 = 70, W - 70
    h = row_h - 18
    d.rounded_rectangle((x0, y, x1, y + h), radius=h // 2, fill=(255, 255, 255, a),
                        outline=(RED + (a,)) if focus else None, width=6 if focus else 0)
    # number circle
    cx, cy, r = x0 + 50, y + h // 2, 32
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NAVY_CARD + (a,))
    d.text((cx, cy), str(idx), font=font(BLACK, 38), fill=(255, 255, 255, a), anchor="mm")
    left, right = it
    tx = cx + r + 22
    avail = x1 - 30 - tx
    # fit both parts on one line: left + " → " + right(highlighted)
    size = 40
    while size > 26:
        fl = font(BOLD, size)
        fr = font(BLACK, size)
        wl = d.textlength(left + " → ", font=fl)
        wr = d.textlength(right, font=fr) + 24
        if wl + wr <= avail:
            break
        size -= 2
    d.text((tx, cy), left + " → ", font=fl, fill=INK + (a,), anchor="lm")
    rx = tx + wl
    d.rounded_rectangle((rx, cy - size * 0.72, rx + wr, cy + size * 0.72), radius=10, fill=HL + (a,))
    d.text((rx + 12, cy), right, font=fr, fill=INK + (a,), anchor="lm")
    img.alpha_composite(layer)


def draw_header(img, text, y, alpha=1.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((80, y + 26), text, font=font(BLACK, 42), fill=YELLOW + (int(255 * alpha),), anchor="lm")
    img.alpha_composite(layer)


def draw_warning(img, spec, top, alpha=1.0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    a = int(255 * alpha)
    box = (60, top, W - 60, top + 250)
    d.rounded_rectangle(box, radius=30, fill=(255, 255, 255, a), outline=RED + (a,), width=10)
    f = font(BLACK, 40)
    l1 = spec["warn1"]
    f1 = fit(d, [("※ " + l1, RED)], BOLD, 40, W - 200)
    d.text((W // 2, top + 72), "※ " + l1, font=f1, fill=RED + (a,), anchor="mm")
    l2 = spec["warn2"]
    f2 = fit(d, [(l2, INK)], BOLD, 40, W - 200)
    d.text((W // 2, top + 132), l2, font=f2, fill=INK + (a,), anchor="mm")
    msg = "119 또는 응급실 우선"
    f3 = font(BLACK, 60)
    w3 = d.textlength(msg, font=f3)
    d.rounded_rectangle((W // 2 - w3 / 2 - 18, top + 160, W // 2 + w3 / 2 + 18, top + 232), radius=14, fill=YELLOW + (a,))
    d.text((W // 2, top + 196), msg, font=f3, fill=RED + (a,), anchor="mm")
    img.alpha_composite(layer)


def footer(img):
    d = ImageDraw.Draw(img)
    d.text((W // 2, H - 80), "참고용 건강 정보입니다 · 진단과 치료는 의료진과 상담하세요",
           font=font(BOLD, 28), fill=(190, 205, 235), anchor="mm")


def render(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    frames_dir = os.path.join(outdir, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    for fn in os.listdir(frames_dir):
        os.remove(os.path.join(frames_dir, fn))
    rows, end_y = layout(spec)
    row_h = spec.get("row_h", 112)
    warn_top = max(end_y + 20, 1560)
    base = base_frame(spec).convert("RGBA")
    footer(base)
    items = [(i, r) for i, r in enumerate(rows) if r[0] == "item"]
    n_items = len(items)
    seq = []  # (image path, duration seconds)
    counter = [0]

    def save(img, dur):
        p = os.path.join(frames_dir, f"f{counter[0]:05d}.png")
        img.convert("RGB").save(p)
        seq.append((p, dur))
        counter[0] += 1

    def state(k, focus_k=None, alpha_last=1.0, warn_alpha=0.0):
        img = base.copy()
        num = 0
        shown = 0
        for kind, payload, y in rows:
            if kind == "header":
                # show header when its first item is shown
                nxt = [r for r in rows if r[0] == "item" and r[2] > y]
                first_item_y = nxt[0][2] if nxt else 10**9
                idx_first = [j for j, (_, r) in enumerate(items) if r[2] == first_item_y][0]
                if idx_first < k:
                    a = alpha_last if idx_first == k - 1 else 1.0
                    draw_header(img, payload, y, a)
                continue
            num += 1
            if num <= k:
                a = alpha_last if num == k else 1.0
                draw_item(img, num, payload, y, row_h, a, focus=(num == focus_k))
        if warn_alpha > 0:
            draw_warning(img, spec, warn_top, warn_alpha)
        return img

    trans = 8  # frames of fade-in
    save(state(0), spec["t_title"])
    for k in range(1, n_items + 1):
        for t in range(1, trans + 1):
            save(state(k, focus_k=k, alpha_last=t / trans), 1 / FPS)
        save(state(k, focus_k=k), spec["t_item"] - trans / FPS)
    for t in range(1, trans + 1):
        save(state(n_items, warn_alpha=t / trans), 1 / FPS)
    save(state(n_items, warn_alpha=1.0), spec["t_warn"])
    total = sum(d for _, d in seq)

    lst = os.path.join(outdir, "list.txt")
    with open(lst, "w") as f:
        for p, dur in seq:
            f.write(f"file '{p}'\nduration {dur:.4f}\n")
        f.write(f"file '{seq[-1][0]}'\n")

    music = os.path.join(outdir, "music.wav")
    make_music(music, total + 0.5)
    out = spec["out"]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
           "-i", music, "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "21", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=out:st=%.2f:d=1.5" % (total - 1.6),
           "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-t", f"{total:.2f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    # thumbnail = first frame
    Image.open(seq[0][0]).save(spec["thumb"])
    return total


def make_music(path, dur, sr=44100):
    """잔잔한 패드 음악(직접 합성, 저작권 없음)."""
    t = np.arange(int(dur * sr)) / sr
    chords = [[261.63, 329.63, 392.0, 493.88], [220.0, 261.63, 329.63, 392.0],
              [174.61, 220.0, 261.63, 329.63], [196.0, 246.94, 293.66, 392.0]]
    seg = 4.0
    out = np.zeros_like(t)
    for i in range(int(math.ceil(dur / seg)) + 1):
        ch = chords[i % 4]
        s, e = i * seg, i * seg + seg + 1.0
        m = (t >= s) & (t < e)
        tt = t[m] - s
        env = np.minimum(1, tt / 1.0) * np.minimum(1, np.maximum(0, (e - s - tt)) / 1.0)
        sig = sum(np.sin(2 * np.pi * f * tt) * 0.6 + np.sin(2 * np.pi * 2 * f * tt) * 0.12 for f in ch)
        out[m] += sig * env
    # 부드러운 벨 소리(2초마다)
    bell_notes = [523.25, 659.25, 587.33, 783.99]
    for j, st in enumerate(np.arange(0, dur, 2.0)):
        m = (t >= st) & (t < st + 1.8)
        tt = t[m] - st
        out[m] += 0.5 * np.sin(2 * np.pi * bell_notes[j % 4] * tt) * np.exp(-tt * 3.0)
    out /= np.max(np.abs(out)) + 1e-9
    out *= 0.5
    data = (out * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(data.tobytes())


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    dur = render(spec, spec["work"])
    print(spec["out"], round(dur, 2), "sec")
