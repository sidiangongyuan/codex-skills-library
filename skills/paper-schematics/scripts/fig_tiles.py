#!/usr/bin/env python3
"""Render a one-page PDF at high resolution and cut it into overlapping, labelled tiles."""
import sys, os
import pymupdf as fitz
from PIL import Image, ImageDraw

pdf, outdir, tag = sys.argv[1], sys.argv[2], sys.argv[3]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 4
rows = int(sys.argv[5]) if len(sys.argv) > 5 else 2
dpi = int(sys.argv[6]) if len(sys.argv) > 6 else 600
os.makedirs(outdir, exist_ok=True)
pg = fitz.open(pdf)[0]
pix = pg.get_pixmap(dpi=dpi, alpha=False)
img = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
img.save(os.path.join(outdir, f'{tag}_full_{dpi}dpi.png'))
W, H = img.size
ov = int(0.06 * W / cols)
tw, th = W // cols, H // rows
cm_per_px = 2.54 / dpi
for r in range(rows):
    for c in range(cols):
        x0, y0 = max(0, c * tw - ov), max(0, r * th - ov)
        x1, y1 = min(W, (c + 1) * tw + ov), min(H, (r + 1) * th + ov)
        t = img.crop((x0, y0, x1, y1))
        d = ImageDraw.Draw(t)
        lab = f'{tag} r{r}c{c}  x {x0*cm_per_px:.2f}-{x1*cm_per_px:.2f} cm'
        d.rectangle((0, 0, 9 * len(lab), 20), fill=(255, 255, 255))
        d.text((4, 4), lab, fill=(200, 0, 0))
        t.save(os.path.join(outdir, f'{tag}_r{r}c{c}.png'))
print(W, H, 'tiles', rows * cols, 'in', outdir)
