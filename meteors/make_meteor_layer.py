"""Generate a black-background meteor layer (Geminids-style shower) for
blending in Photoshop with Screen or Lighten.

Usage: python3 make_meteor_layer.py [base_image] [out_png] [seed]
"""
import sys, math, random
import numpy as np
from PIL import Image, ImageFilter

base = sys.argv[1] if len(sys.argv) > 1 else None
out = sys.argv[2] if len(sys.argv) > 2 else "meteor_layer.png"
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 12
rng = random.Random(seed)

W, H = 2000, 1331
SS = 2                                  # supersampling factor
RADIANT = (600, 470)                    # near Castor/Pollux (above the bright Jupiter)
N = 45                                  # number of meteors

# Horizon polyline of the photo; meteors must stay above it.
HOR = [(0, 1092), (600, 1066), (950, 1046), (1400, 1042), (2000, 1070)]
def horizon_y(x):
    for (x0, y0), (x1, y1) in zip(HOR, HOR[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return HOR[-1][1]

w, h = W * SS, H * SS
core = np.zeros((h, w, 3), np.float32)

def draw_streak(buf, p0, p1, width, color, peak):
    """Tapered streak: faint start, bright about 65% along, fading end."""
    x0, y0 = p0; x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0)
    minx, maxx = int(max(0, min(x0, x1) - 4 * width)), int(min(w, max(x0, x1) + 4 * width))
    miny, maxy = int(max(0, min(y0, y1) - 4 * width)), int(min(h, max(y0, y1) + 4 * width))
    if maxx <= minx or maxy <= miny:
        return
    ys, xs = np.mgrid[miny:maxy, minx:maxx].astype(np.float32)
    dx, dy = (x1 - x0) / L, (y1 - y0) / L
    t = ((xs - x0) * dx + (ys - y0) * dy) / L              # 0..1 along streak
    d = np.abs((xs - x0) * -dy + (ys - y0) * dx)            # distance from axis
    inside = (t >= 0) & (t <= 1)
    tc = np.clip(t, 0, 1)
    prof = np.where(tc < peak, (tc / peak) ** 1.6, ((1 - tc) / (1 - peak)) ** 0.7)
    wid = width * (0.35 + 0.65 * prof)                      # thicker where brighter
    inten = prof * np.exp(-(d / wid) ** 2) * inside
    for c in range(3):
        buf[miny:maxy, minx:maxx, c] += inten * color[c]

palette = [(1.0, 1.0, 1.0), (0.85, 1.0, 0.9), (0.8, 0.92, 1.0), (1.0, 0.95, 0.85), (0.75, 1.0, 0.8)]

placed = 0
while placed < N:
    ang = rng.uniform(0, 2 * math.pi)
    start = rng.uniform(130, 720) * (0.8 + 0.4 * rng.random())
    length = rng.choice([rng.uniform(40, 120)] * 3 + [rng.uniform(120, 260)] * 2 + [rng.uniform(260, 420)])
    length *= min(1.6, 0.6 + start / 600)                   # meteors far from radiant look longer
    sx = RADIANT[0] + math.cos(ang) * start
    sy = RADIANT[1] + math.sin(ang) * start
    ex = sx + math.cos(ang) * length
    ey = sy + math.sin(ang) * length
    if not (5 < sx < W - 5 and 5 < sy < H and 5 < ex < W - 5 and 5 < ey):
        continue
    if ey > horizon_y(ex) - 12 or sy > horizon_y(sx) - 12:
        continue
    bright = rng.uniform(0.55, 1.0) if length > 150 else rng.uniform(0.35, 0.85)
    width = (1.2 + 2.2 * bright * min(1, length / 300)) * SS
    col = [c * bright for c in rng.choice(palette)]
    draw_streak(core, (sx * SS, sy * SS), (ex * SS, ey * SS), width, col, rng.uniform(0.55, 0.8))
    placed += 1

# soft glow around the bright streaks
img = np.clip(core, 0, 1)
pil = Image.fromarray((img * 255).astype(np.uint8))
glow = np.asarray(pil.filter(ImageFilter.GaussianBlur(6 * SS))).astype(np.float32) / 255
final = np.clip(img + glow * 1.4, 0, 1)
pil = Image.fromarray((final * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
pil.save(out)
print("saved", out)

if base:
    b = np.asarray(Image.open(base).convert("RGB").resize((W, H))).astype(np.float32) / 255
    m = np.asarray(pil).astype(np.float32) / 255
    screen = 1 - (1 - b) * (1 - m)
    prev = out.replace(".png", "_preview_screen.jpg")
    Image.fromarray((screen * 255).astype(np.uint8)).save(prev, quality=92)
    print("saved", prev)
