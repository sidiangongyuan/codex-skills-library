"""Contact sheets of rendered pages, six per sheet, numbered.

usage: python3 sheet.py DIR PREFIX [--glob 'p-*.png'] [--cols 2] [--per 6] [--width 800]
Reads DIR/p-NN.png (as written by pdftoppm) and writes PREFIX-1.png, PREFIX-2.png ...
"""
import argparse
import glob
import os
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('dir')
ap.add_argument('prefix')
ap.add_argument('--glob', default='p-*.png')
ap.add_argument('--cols', type=int, default=2)
ap.add_argument('--per', type=int, default=6)
ap.add_argument('--width', type=int, default=800)
a = ap.parse_args()

files = sorted(glob.glob(os.path.join(a.dir, a.glob)))
if not files:
    raise SystemExit('no pages found')
ims = []
for f in files:
    im = Image.open(f).convert('RGB')
    im.thumbnail((a.width, a.width))
    ims.append((os.path.basename(f), im))
w = max(im.size[0] for _, im in ims)
h = max(im.size[1] for _, im in ims)
for k in range(0, len(ims), a.per):
    chunk = ims[k:k + a.per]
    rows = (len(chunk) + a.cols - 1) // a.cols
    sheet = Image.new('RGB', (a.cols * w + (a.cols - 1) * 10, rows * (h + 22)), (90, 90, 90))
    d = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(chunk):
        x = (i % a.cols) * (w + 10)
        y = (i // a.cols) * (h + 22)
        d.text((x + 4, y + 4), name, fill=(255, 255, 255))
        sheet.paste(im, (x, y + 22))
    out = f'{a.prefix}-{k // a.per + 1}.png'
    sheet.save(out)
    print(out, sheet.size)
