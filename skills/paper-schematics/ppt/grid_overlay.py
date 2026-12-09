"""grid_overlay.py: draw alignment guides over a render, for the author's "tidy, regular" check and as a review
attachment: a 0.5 cm grid (magenta, every cm thicker and numbered) and, optionally, the figure's own column grid
(cyan column edges) and row centre lines (cyan).

usage: python grid_overlay.py in.png out.png [--dpi 220] [--step 0.5] [--cols X0,PITCH,N] [--rows Y1,Y2,...]
       coordinates in cm from the top-left of the figure; --cols draws N+1 edges from X0 with pitch PITCH.
"""
import argparse
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--dpi', type=float, default=220); ap.add_argument('--step', type=float, default=0.5)
ap.add_argument('--cols', default=None); ap.add_argument('--rows', default=None)
a = ap.parse_args()
im = Image.open(a.src).convert('RGB'); d = ImageDraw.Draw(im, 'RGBA'); s = a.dpi / 2.54
W, H = im.size
k = 0
while k * a.step * s <= W:
    x = k * a.step * s; d.line([(x, 0), (x, H)], fill=(230, 0, 200, 110), width=2 if (k * a.step) % 1 == 0 else 1); k += 1
k = 0
while k * a.step * s <= H:
    y = k * a.step * s; d.line([(0, y), (W, y)], fill=(230, 0, 200, 110), width=2 if (k * a.step) % 1 == 0 else 1); k += 1
for k in range(0, int(W / s) + 1):
    d.text((k * s + 2, 2), str(k), fill=(200, 0, 170))
for k in range(0, int(H / s) + 1):
    d.text((2, k * s + 2), str(k), fill=(200, 0, 170))
ys = [float(v) for v in a.rows.split(',')] if a.rows else []
if a.cols:
    x0, p, n = a.cols.split(','); x0, p, n = float(x0), float(p), int(n)
    yy0, yy1 = ((ys[0] - 0.45) * s, (ys[-1] + 0.45) * s) if ys else (0, H)
    for j in range(n + 1):
        x = (x0 + j * p) * s; d.line([(x, yy0), (x, yy1)], fill=(0, 170, 220, 200), width=1)
    xs0, xs1 = x0 * s, (x0 + n * p) * s
else:
    xs0, xs1 = 0, W
for y in ys:
    d.line([(xs0, y * s), (xs1, y * s)], fill=(0, 170, 220, 200), width=1)
im.save(a.dst)
