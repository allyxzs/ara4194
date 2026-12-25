#!/usr/bin/env python3
"""Generate assets/print.png, assets/demo.gif and assets/logo.svg (PIL)."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont
CFG = json.loads(open(os.path.join(os.path.dirname(__file__), "config.json")).read())
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
ACC, BG, CARD, MUT = hx(CFG["palette"]), (11, 15, 20), (24, 30, 38), (167, 179, 192)
def frame(W, H, frac):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for k in range(26):
        r = 30 + k * 26
        d.ellipse([W - r, -r // 2, W + r, r], outline=ACC + (26,))
    lay = CFG["layout"]
    d.rounded_rectangle([36, 32, W - 36, 150], 26, fill=CARD)
    d.text((60, 48), "ARA %d - CRYSTAL" % CFG["n"], font=font(20, True), fill=ACC)
    d.text((60, 78), CFG["name"][:44], font=font(38, True), fill=(244, 246, 248))
    d.text((60, 124), CFG["function"][:78], font=font(19), fill=MUT)
    vals, outs = CFG["result"], CFG["outputs"]
    big = vals[0] * frac
    if lay in ("dial", "orbit"):
        cx, cy, R = W // 2, 330, 120
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=ACC, width=10)
        d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 300 * frac, fill=(255, 255, 255), width=6)
        s = ("%.2f" % big).rstrip("0").rstrip(".")
        d.text((cx, cy), s, font=font(54 if len(s) <= 6 else 38, True), fill=ACC, anchor="mm")
        y0 = 480
    else:
        x0 = 36 if lay != "rail" else 330
        d.rounded_rectangle([x0, 172, W - 36, 330], 26, fill=CARD)
        s = ("%.2f" % big).rstrip("0").rstrip(".")
        d.text((x0 + 28, 196), outs[0], font=font(20), fill=MUT)
        d.text((x0 + 28, 228), s, font=font(76, True), fill=ACC)
        if lay == "rail":
            d.rounded_rectangle([36, 172, 306, 560], 26, fill=CARD)
            for j, lab in enumerate(CFG["inputs"]):
                d.text((58, 200 + j * 88), lab[:26], font=font(17), fill=MUT)
                d.rounded_rectangle([58, 228 + j * 88, 284, 262 + j * 88], 12, outline=(70, 80, 92))
                d.text((70, 234 + j * 88), str(CFG["defaults"][j]), font=font(19, True), fill=(244, 246, 248))
        y0 = 356
    mx = max(abs(v) for v in vals) or 1
    cw = (W - 72 - 36) // 4 if lay != "rail" else (W - 330 - 36 - 36) // 4
    sx = 36 if lay != "rail" else 330
    for j in range(4):
        x = sx + j * (cw + 12)
        d.rounded_rectangle([x, y0, x + cw, y0 + 128], 20, fill=CARD)
        d.text((x + 16, y0 + 14), outs[j][:24], font=font(16), fill=MUT)
        d.text((x + 16, y0 + 48), "%.2f" % (vals[j] * frac), font=font(30, True), fill=(244, 246, 248))
        d.rounded_rectangle([x + 16, y0 + 96, x + cw - 16, y0 + 106], 5, fill=(50, 58, 68))
        w = int((cw - 32) * min(abs(vals[j]) / mx, 1) * frac)
        d.rounded_rectangle([x + 16, y0 + 96, x + 16 + max(w, 4), y0 + 106], 5, fill=ACC)
    d.text((36, H - 38), "127.0.0.1:%d - EN/PT/ES - local-first" % CFG["port"], font=font(17), fill=MUT)
    return im
os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
frame(1200, 675, 1.0).save(os.path.join(ROOT, "assets/print.png"))
frames = [frame(800, 450, 0.15 + 0.85 * k / 7).resize((640, 360)) for k in range(8)]
frames[0].save(os.path.join(ROOT, "assets/demo.gif"), save_all=True, append_images=frames[1:], duration=180, loop=0)
open(os.path.join(ROOT, "assets/logo.svg"), "w").write(CFG["logo_svg"])
print("assets ok", CFG["n"])
