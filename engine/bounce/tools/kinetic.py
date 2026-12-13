"""Music-video (AMV) finishing pass on a finished mp4: kinetic lyric text, white flashes, impact shake,
anime speed-line bursts, RGB split on hits, vignette.

    python bounce/tools/kinetic.py <kinetic.json> <in.mp4> <out.mp4>

kinetic.json:
  {"text": [{"t0": 9.2, "t1": 10.4, "text": "STAND UP!", "color": "#ff2a3a", "y": 0.42, "size": 0.16,
             "style": "pop"|"slam"|"side"|"type", "x": 0.5, "align": "c"|"l"}],
   "flash": [[t, peak]], "shake": [[t, amp_px_at_1080, dur]], "lines": [[t0, t1, "#hex"]],
   "rgb": [[t, dur]], "vignette": 0.35}
Sizes and positions are fractions of the frame; text is drawn at the output size, so it stays crisp.
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = os.path.join(ROOT, "assets", "fonts", "Montserrat-900.ttf")
_fc = {}


def font(px):
    px = max(8, int(px))
    if px not in _fc:
        _fc[px] = ImageFont.truetype(FONT, px)
    return _fc[px]


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate", "-of", "csv=p=0", p], capture_output=True, text=True)
    w, h, fr = r.stdout.strip().split(",")
    a, b = fr.split("/")
    return int(w), int(h), float(a) / float(b)


def ease_out(u):
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** 3


def draw_text(layer, it, t, W, H):
    """One lyric item on an RGBA layer."""
    dt = t - it["t0"]
    style = it.get("style", "pop")
    size = it.get("size", 0.12) * W
    col = hexc(it.get("color", "#ffffff"))
    words = it["text"].split("\n")
    if style == "type":                               # typewriter: letters appear over 'dur' seconds
        n = int(len(it["text"]) * min(1.0, dt / max(0.05, it.get("dur", 0.5)))) + 1
        words = it["text"][:n].split("\n")
    sc = 1.0
    if style == "pop":
        sc = 1.35 - 0.35 * ease_out(dt / 0.16)
    elif style == "slam":
        sc = 2.4 - 1.4 * ease_out(dt / 0.12)
    alpha = 255
    out = it["t1"] - t
    if out < 0.08:
        alpha = int(255 * max(0.0, out / 0.08))
    f = font(size * sc)
    sw = max(2, int(size * sc * 0.07))
    lh = size * sc * 1.08
    y0 = it.get("y", 0.45) * H - lh * (len(words) - 1) / 2
    # wobble so big words feel alive
    jx = math.sin(t * 37.0 + it["t0"] * 3) * size * 0.012
    jy = math.cos(t * 29.0 + it["t0"] * 5) * size * 0.012
    d = ImageDraw.Draw(layer)
    glow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for k, ln in enumerate(words):
        if not ln:
            continue
        tw = d.textlength(ln, font=f)
        if it.get("align", "c") == "l":
            x = it.get("x", 0.08) * W
        else:
            x = it.get("x", 0.5) * W - tw / 2
        if tw > W * 0.94:                              # never run off the frame
            f2 = font(size * sc * W * 0.94 / tw)
            tw = d.textlength(ln, font=f2)
            x = (W - tw) / 2
        else:
            f2 = f
        y = y0 + k * lh
        gd.text((x + jx, y + jy), ln, font=f2, anchor="lm", fill=col + (int(alpha * 0.8),))
        d.text((x + jx + sw * 0.6, y + jy + sw * 0.9), ln, font=f2, anchor="lm", fill=(0, 0, 0, int(alpha * 0.55)),
               stroke_width=sw, stroke_fill=(0, 0, 0, int(alpha * 0.55)))
        d.text((x + jx, y + jy), ln, font=f2, anchor="lm", fill=col + (alpha,), stroke_width=sw,
               stroke_fill=(0, 0, 0, alpha))
        if col != (255, 255, 255):                    # white inner highlight band on coloured words
            d.text((x + jx, y + jy), ln, font=f2, anchor="lm", fill=col + (alpha,))
    return glow


def speed_lines(img, t, t0, col, rng):
    H, W = img.shape[:2]
    cx, cy = W / 2, H * 0.45
    ov = np.zeros_like(img)
    n = 70
    rr = np.random.RandomState(int(t * 24) * 7 + 3)
    R = math.hypot(W, H)
    for i in range(n):
        a = rr.rand() * 2 * math.pi
        r0 = R * (0.18 + rr.rand() * 0.25)
        w = 1 + int(rr.rand() * W * 0.006)
        p0 = (int(cx + math.cos(a) * r0), int(cy + math.sin(a) * r0))
        p1 = (int(cx + math.cos(a) * R), int(cy + math.sin(a) * R))
        c = col if rr.rand() < 0.6 else (255, 255, 255)
        cv2.line(ov, p0, p1, c[::-1], w, cv2.LINE_AA)
    ov = cv2.GaussianBlur(ov, (0, 0), 1.2)
    return cv2.add(img, ov)


def main():
    cfg = json.load(open(sys.argv[1]))
    src, dst = sys.argv[2], sys.argv[3]
    W, H, fps = probe(src)
    S = W / 1080.0
    texts = cfg.get("text", [])
    flashes = cfg.get("flash", [])
    shakes = cfg.get("shake", [])
    lines = cfg.get("lines", [])
    rgbs = cfg.get("rgb", [])
    vig = cfg.get("vignette", 0.3)
    yy, xx = np.mgrid[0:H, 0:W]
    vmask = 1 - vig * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1)
    vmask = vmask.astype(np.float32)[..., None]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           stdout=subprocess.PIPE)
    tmp = dst + ".silent.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H),
                            "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                            "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    fsz = W * H * 3
    k = 0
    rng = np.random.RandomState(1)
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz:
            break
        img = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        t = k / fps
        # impact shake
        dx = dy = 0.0
        for st, amp, dur in shakes:
            if 0 <= t - st < dur:
                a = amp * S * (1 - (t - st) / dur) ** 2
                dx += math.sin(t * 91 + st) * a
                dy += math.cos(t * 77 + st * 2) * a
        if dx or dy:
            M = np.float32([[1.04, 0, dx - W * 0.02], [0, 1.04, dy - H * 0.02]])
            img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        for t0, t1, c in lines:
            if t0 <= t < t1:
                img = speed_lines(img, t, t0, hexc(c), rng)
        for st, dur in rgbs:
            if 0 <= t - st < dur:
                o = int(10 * S * (1 - (t - st) / dur)) + 1
                b, g, r = cv2.split(img)
                r = np.roll(r, o, axis=1)
                b = np.roll(b, -o, axis=1)
                img = cv2.merge([b, g, r])
        if vig:
            img = (img.astype(np.float32) * vmask).astype(np.uint8)
        live = [it for it in texts if it["t0"] <= t < it["t1"]]
        if live:
            pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert("RGBA")
            layer = Image.new("RGBA", pil.size, (0, 0, 0, 0))
            glows = []
            for it in live:
                glows.append(draw_text(layer, it, t, W, H))
            for g in glows:
                pil.alpha_composite(g.filter(ImageFilter.GaussianBlur(14 * S)))
            pil.alpha_composite(layer)
            img = cv2.cvtColor(np.array(pil.convert("RGB")), cv2.COLOR_RGB2BGR)
        fa = 0.0
        for st, peak in flashes:
            d = (t - st) * 30
            if 0 <= d < 18:
                fa = max(fa, peak * 0.5 ** (d / 2.5))
        if fa > 0.02:
            img = cv2.addWeighted(img, 1 - fa, np.full_like(img, 255), fa, 0)
        enc.stdin.write(img.tobytes())
        k += 1
    enc.stdin.close()
    enc.wait()
    dec.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "copy",
                    "-c:a", "copy", "-movflags", "+faststart", dst], check=True)
    os.remove(tmp)
    print("kinetic done ->", dst, k, "frames")


if __name__ == "__main__":
    main()
