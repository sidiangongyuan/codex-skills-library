"""Side-by-side images: each reference page next to the deck page that follows it.

usage: python3 compare.py REF.pdf TALK.pdf "ours:ref,ours:ref,..." OUTDIR [--dpi 75]
  ours, ref: 1-based page numbers in TALK.pdf and REF.pdf
Writes OUTDIR/NN_ref_pR_vs_ours_O.png at the same size, labelled, for review.
"""
import argparse
import os
import subprocess
import tempfile
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('ref')
ap.add_argument('talk')
ap.add_argument('pairs')
ap.add_argument('outdir')
ap.add_argument('--dpi', type=int, default=75)
a = ap.parse_args()

pairs = [tuple(int(v) for v in p.split(':')) for p in a.pairs.split(',') if p.strip()]
os.makedirs(a.outdir, exist_ok=True)
tmp = tempfile.mkdtemp()


def render(pdf, page, tag):
    out = os.path.join(tmp, f'{tag}{page}')
    subprocess.run(['pdftoppm', '-r', str(a.dpi), '-f', str(page), '-l', str(page), '-png', '-singlefile', pdf, out], check=True)
    return Image.open(out + '.png').convert('RGB')


for k, (ours, ref) in enumerate(pairs, 1):
    left = render(a.ref, ref, 'r')
    right = render(a.talk, ours, 'o').resize(left.size)
    W, H = left.size
    sheet = Image.new('RGB', (2 * W + 30, H + 40), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    sheet.paste(left, (0, 40))
    sheet.paste(right, (W + 30, 40))
    d.rectangle([0, 40, W - 1, H + 39], outline=(150, 150, 150))
    d.rectangle([W + 30, 40, 2 * W + 29, H + 39], outline=(150, 150, 150))
    d.text((6, 12), f'reference p.{ref}', fill=(0, 0, 0))
    d.text((W + 36, 12), f'ours: page {ours}', fill=(0, 0, 0))
    sheet.save(os.path.join(a.outdir, f'{k:02d}_ref_p{ref}_vs_ours_{ours:02d}.png'))
print(len(pairs), 'pairs written to', a.outdir)
