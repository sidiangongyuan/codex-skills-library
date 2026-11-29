"""Measure a reference deck (PDF): type sizes, colours, title and margin positions.

usage: python3 measure_reference.py REF.pdf OUTDIR [--pages 1,2,13,41]
Writes OUTDIR/report.txt and numbered contact sheets OUTDIR/pages-N.png of all
pages (16 per sheet) for choosing reference pages. Sizes are in points of the PDF
page; positions also as fractions of the page width and height.
"""
import argparse
import collections
import os
import subprocess
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('ref')
ap.add_argument('outdir')
ap.add_argument('--pages', default='', help='pages to sample colours from (default: first 12)')
a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)

ZOOM = 1.5  # pdftohtml -xml default
xml_path = os.path.join(a.outdir, 'ref.xml')
subprocess.run(['pdftohtml', '-xml', '-i', '-q', '-nodrm', '-zoom', str(ZOOM), a.ref, xml_path[:-4]], check=True)
root = ET.parse(xml_path).getroot()
fonts = {fs.get('id'): (float(fs.get('size')) / ZOOM, fs.get('family').split('+')[-1], fs.get('color')) for fs in root.iter('fontspec')}

lines = []
size_use = collections.Counter()
titles = []
lefts = collections.Counter()
npages = 0
W = H = None
for page in root.iter('page'):
    npages += 1
    n = int(page.get('number'))
    W, H = float(page.get('width')) / ZOOM, float(page.get('height')) / ZOOM
    items = []
    for tx in page.iter('text'):
        s = ''.join(tx.itertext()).strip()
        if not s:
            continue
        size, fam, col = fonts[tx.get('font')]
        top, left = float(tx.get('top')) / ZOOM, float(tx.get('left')) / ZOOM
        items.append((top, left, size, fam, col, s))
        size_use[(round(size), fam, col)] += len(s)
        lefts[round(left)] += 1
    if items:
        big = max(items, key=lambda t: t[2])
        if big[0] < 0.2 * H:
            titles.append((n, big))

out = []
out.append(f'page size: {W:.0f} x {H:.0f} pt ({W / 72:.2f} x {H / 72:.2f} in), {npages} pages')
out.append('\nmost used (size pt, family, colour) by characters:')
for (size, fam, col), c in size_use.most_common(20):
    out.append(f'  {size:3d} pt  {fam:28s} {col}  {c} chars')
out.append('\ntitles (largest text in the top fifth of a page):')
for n, (top, left, size, fam, col, s) in titles[:40]:
    out.append(f'  p.{n:<3d} {size:5.1f} pt {fam:20s} {col} top {top:5.1f} pt ({top / H:.3f})  left {left:5.1f} pt ({left / W:.3f})  "{s[:50]}"')
out.append('\nmost common left edges (pt): ' + ', '.join(f'{k} ({v})' for k, v in lefts.most_common(8)))

pages = [int(p) for p in a.pages.split(',') if p.strip()] or list(range(1, min(npages, 12) + 1))
cols = collections.Counter()
for p in pages:
    base = os.path.join(a.outdir, f'col{p}')
    subprocess.run(['pdftoppm', '-r', '40', '-f', str(p), '-l', str(p), '-png', '-singlefile', a.ref, base], check=True)
    im = Image.open(base + '.png').convert('RGB')
    for c, k in im.getcolors(1 << 20):
        if sum(k) < 750:
            cols['#%02X%02X%02X' % k] += c
    os.remove(base + '.png')
out.append('\nmost common non-white colours of the rendered pages: ' + ', '.join(f'{k} ({v})' for k, v in cols.most_common(14)))
open(os.path.join(a.outdir, 'report.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))

# numbered contact sheets
thumbs = os.path.join(a.outdir, 'thumb')
subprocess.run(['pdftoppm', '-r', '40', '-png', a.ref, thumbs], check=True)
files = sorted(f for f in os.listdir(a.outdir) if f.startswith('thumb') and f.endswith('.png'))
ims = [Image.open(os.path.join(a.outdir, f)).convert('RGB') for f in files]
w, h = ims[0].size
for k in range(0, len(ims), 16):
    chunk = ims[k:k + 16]
    rows = (len(chunk) + 3) // 4
    sheet = Image.new('RGB', (4 * w + 18, rows * (h + 18)), (90, 90, 90))
    d = ImageDraw.Draw(sheet)
    for i, im in enumerate(chunk):
        x, y = (i % 4) * (w + 6), (i // 4) * (h + 18)
        sheet.paste(im, (x, y + 18))
        d.text((x + 4, y + 3), f'p{k + i + 1}', fill=(255, 255, 255))
    sheet.save(os.path.join(a.outdir, f'pages-{k // 16 + 1}.png'))
for f in files:
    os.remove(os.path.join(a.outdir, f))
print('contact sheets written to', a.outdir)
