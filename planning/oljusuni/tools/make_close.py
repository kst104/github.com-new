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

def main(path):
    spec = json.load(open(path)); n = len(spec["blocks"])
    states = [np.asarray(draw_state(spec, i), dtype=np.float32) for i in range(n)]
    states[0].shape
    first = draw_state(spec, n - 1); first.save(spec["thumb"])
    dur = spec["durations"]; total = sum(dur)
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
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-shortest", spec["out"]], check=True)
    print(spec["out"], total, "sec")

if __name__ == "__main__":
    main(sys.argv[1])
