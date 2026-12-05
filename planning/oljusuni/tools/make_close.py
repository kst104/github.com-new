"""올.주.선.이 「장 마감 1분」 세로 쇼츠 생성기 (1080x1920, 30fps). 사용: python3 make_close.py spec.json"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'jal-ui-jeong-ba', 'tools'))  # make_shorts.py(make_music)
from make_shorts import make_music

W, H, FPS = 1080, 1920, 30
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
EB, B = os.path.join(FD, "NanumSquareRoundEB.ttf"), os.path.join(FD, "NanumSquareRoundB.ttf")
BG, CARD, LINE = (14, 17, 24), (28, 33, 45), (60, 68, 86)
WHITE, GREY, UP, DOWN, ACC = (255, 255, 255), (165, 172, 188), (240, 72, 72), (70, 135, 255), (255, 210, 70)
def F(p, s): return ImageFont.truetype(p, s)
def col(c): return {"up": UP, "down": DOWN, "white": WHITE, "grey": GREY, "acc": ACC}[c]

def fit(d, text, path, size, maxw):
    while size > 20 and d.textlength(text, font=F(path, size)) > maxw: size -= 2
    return F(path, size)

def draw_state(spec, upto):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.text((70, 110), spec["brand"], font=F(B, 38), fill=GREY)
    d.text((W - 70, 110), spec["date"], font=F(EB, 42), fill=WHITE, anchor="ra")
    d.line((70, 180, W - 70, 180), fill=LINE, width=3)
    for i, blk in enumerate(spec["blocks"]):
        if i > upto: break
        k = blk["kind"]
        if k == "index":
            d.text((70, blk["y"]), blk["label"], font=F(B, 48), fill=GREY)
            d.text((70, blk["y"] + 60), blk["value"], font=fit(d, blk["value"], EB, 170, W - 140), fill=WHITE)
            d.text((70, blk["y"] + 250), blk["change"], font=F(EB, 84), fill=col(blk["color"]))
        elif k == "line":
            f = F(EB, 54); d.text((70, blk["y"]), blk["left"], font=f, fill=WHITE)
            d.text((W - 70, blk["y"]), blk["right"], font=f, fill=col(blk["color"]), anchor="ra")
        elif k == "card":
            y0, y1 = blk["y"], blk["y"] + blk["h"]
            d.rounded_rectangle((50, y0, W - 50, y1), radius=28, fill=CARD)
            d.text((90, y0 + 36), blk["title"], font=F(EB, 46), fill=ACC)
            y = y0 + 120
            for row in blk["rows"]:
                if isinstance(row, list):
                    f = F(EB, row[3] if len(row) > 3 else 52)
                    d.text((90, y), row[0], font=F(B, 46), fill=GREY)
                    d.text((W - 90, y), row[1], font=f, fill=col(row[2]), anchor="ra")
                else:
                    f = fit(d, row["t"], EB if row.get("bold") else B, row.get("s", 46), W - 180)
                    d.text((90, y), row["t"], font=f, fill=col(row.get("c", "white")))
                y += blk.get("gap", 84)
        elif k == "foot":
            for j, t in enumerate(blk["lines"]):
                d.text((W // 2, blk["y"] + j * 50), t, font=F(B, 32), fill=GREY, anchor="ma")
    return img


def ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

def _el(draw_fn, box):
    """box=(x0,y0,x1,y1) -> (RGBA crop, (x0,y0))"""
    x0, y0, x1, y1 = box
    im = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    draw_fn(d, x0, y0); return im, (x0, y0)

def picks_elements(spec):
    """관심주 화면 요소 목록: (RGBA, pos, 등장초)"""
    P = spec["picks"]; els = []
    def header(d, ox, oy):
        d.text((70 - ox, 110 - oy), spec["brand"], font=F(B, 38), fill=GREY)
        d.text((W - 70 - ox, 110 - oy), spec["date"], font=F(EB, 42), fill=WHITE, anchor="ra")
        d.line((70 - ox, 180 - oy, W - 70 - ox, 180 - oy), fill=LINE, width=3)
    els.append((*_el(header, (0, 90, W, 190)), 0.0, False))
    def title(d, ox, oy):
        d.text((70 - ox, 215 - oy), P["title"], font=F(EB, 72), fill=ACC)
        d.text((70 - ox, 305 - oy), P["sub"], font=F(B, 38), fill=GREY)
    els.append((*_el(title, (0, 200, W, 360)), 0.2, True))
    y = 390
    for k, it in enumerate(P["items"]):
        t0 = it["t"]; ch = 600
        def card(d, ox, oy, y=y):
            d.rounded_rectangle((50 - ox, y - oy, W - 50 - ox, y + ch - oy), radius=28, fill=CARD)
        els.append((*_el(card, (40, y - 10, W - 40, y + ch + 10)), t0, True))
        def name(d, ox, oy, it=it, y=y):
            d.text((90 - ox, y + 40 - oy), it["name"], font=F(EB, 66), fill=WHITE)
            d.text((W - 90 - ox, y + 44 - oy), it["price"], font=F(EB, 58), fill=WHITE, anchor="ra")
            d.text((W - 90 - ox, y + 116 - oy), it["chg"], font=F(EB, 36), fill=col(it["chg_color"]), anchor="ra")
        els.append((*_el(name, (60, y + 20, W - 60, y + 170)), t0 + 0.6, True))
        def chips(d, ox, oy, it=it, y=y):
            x = 90
            d.text((x - ox, y + 205 - oy), "이유", font=F(B, 40), fill=GREY); x += 110
            for c in it["reasons"]:
                f = F(EB, 40); w = d.textlength(c, font=f)
                d.rounded_rectangle((x - ox, y + 192 - oy, x + w + 40 - ox, y + 258 - oy), radius=33, outline=ACC, width=3)
                d.text((x + 20 - ox, y + 205 - oy), c, font=f, fill=ACC); x += w + 64
        els.append((*_el(chips, (60, y + 180, W - 60, y + 270)), t0 + 2.0, True))
        rows = it["rows"]
        for j, (lab, val, cc) in enumerate(rows):
            yy = y + 300 + j * 96
            def row(d, ox, oy, lab=lab, val=val, cc=cc, yy=yy):
                d.text((90 - ox, yy - oy), lab, font=F(B, 44), fill=GREY)
                d.text((W - 90 - ox, yy - 6 - oy), val, font=F(EB, 56), fill=col(cc), anchor="ra")
            els.append((*_el(row, (60, yy - 20, W - 60, yy + 80)), t0 + 3.4 + j * 1.4, True))
        y += ch + 40
    def foot(d, ox, oy):
        for j, t in enumerate(P["foot"]):
            d.text((W // 2 - ox, 1690 + j * 50 - oy), t, font=F(B, 32), fill=GREY, anchor="ma")
    els.append((*_el(foot, (0, 1670, W, 1860)), P["foot_t"], True))
    return els

def render_picks(spec, writer):
    els = picks_elements(spec); total = spec["picks"]["dur"]; nf = int(total * FPS)
    for f in range(nf):
        t = f / FPS
        img = Image.new("RGBA", (W, H), BG + (255,))
        for im, (x0, y0), t0, slide in els:
            if t < t0: continue
            a = ease((t - t0) / 0.5) if slide else min(1.0, (t - t0) / 0.2 + (1 if t0 == 0 else 0))
            dx = int((1 - a) * 160) if slide else 0
            layer = im if a >= 1 else Image.fromarray((np.asarray(im).astype(np.float32) * [1, 1, 1, a]).astype(np.uint8), "RGBA")
            img.alpha_composite(layer, (x0 + dx, y0))
        writer(np.asarray(img.convert("RGB")))
    return els

def main(path):
    spec = json.load(open(path)); n = len(spec["blocks"])
    states = [np.asarray(draw_state(spec, i), dtype=np.float32) for i in range(n)]
    states[0].shape
    first = draw_state(spec, n - 1); first.save(spec["thumb"])
    dur = spec["durations"]; total = sum(dur) + (spec["picks"]["dur"] if "picks" in spec else 0)
    wav = spec["work"] + "_music.wav"; os.makedirs(os.path.dirname(spec["out"]), exist_ok=True)
    make_music(wav, total + 1)
    raw = spec["work"] + "_video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", raw], stdin=subprocess.PIPE)
    prev = np.full_like(states[0], BG[0]); prev[..., 1] = BG[1]; prev[..., 2] = BG[2]
    for i, s in enumerate(states):
        nf = int(dur[i] * FPS)
        for f in range(nf):
            a = min(1.0, f / 10) if i > 0 else min(1.0, f / 6)
            frame = (prev * (1 - a) + s * a).astype(np.uint8) if a < 1 else s.astype(np.uint8)
            p.stdin.write(frame.tobytes())
        prev = s
    if "picks" in spec:
        last = [None]
        def wr(fr):
            last[0] = fr; p.stdin.write(fr.astype(np.uint8).tobytes())
        # 0.4초 동안 앞 화면을 어둡게 넘기고 관심주 화면으로
        for f in range(12):
            a = 1 - f / 12; p.stdin.write((prev * a + np.array(BG, dtype=np.float32) * (1 - a)).astype(np.uint8).tobytes())
        render_picks(spec, wr)
        Image.fromarray(last[0]).save(spec["thumb"].replace(".png", "_관심주.png"))
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", spec["out"]], check=True)
    print(spec["out"], total, "sec")

if __name__ == "__main__":
    main(sys.argv[1])
