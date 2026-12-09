"""tiles.py: cut a 600-dpi render into overlapping tiles for reading at full resolution.

usage: python tiles.py render.png outprefix [cols rows]      (default 4 x 2; tiles overlap by 40 px)
"""
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]
nc, nr = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (4, 2)
im = Image.open(src); W, H = im.size
for r in range(nr):
    for c in range(nc):
        x0, y0 = c * W // nc, r * H // nr
        im.crop((max(0, x0 - 40), max(0, y0 - 40), min(W, x0 + W // nc + 40), min(H, y0 + H // nr + 40))).save(f'{out}_r{r}c{c}.png')
print(W, H)
