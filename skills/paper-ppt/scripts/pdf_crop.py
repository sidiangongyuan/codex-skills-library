"""Crop figures from PDF pages; find panels, white gaps, and words for marks.

FILE.pdf is a page of a paper, or a figure or table PDF written by tex_figure.sh or
tex_table.sh (one page, cropped to its ink). All boxes are fractions x0,y0,x1,y1 of
the page width and height, measured from the top left.

usage:
  python3 pdf_crop.py FILE.pdf PAGE --box x0,y0,x1,y1 OUT.png [--dpi 300]
      crop a region (use --dpi 600 for TikZ figures). Warns when ink touches an edge
      of the crop (a label cut in half, or a fragment of the neighbouring panel) and
      prints the nearest white lines to move that edge to.
  python3 pdf_crop.py FILE.pdf PAGE --auto OUT.png [--dpi 300]
      render the page and crop its white border (a single-figure PDF)
  python3 pdf_crop.py FILE.pdf PAGE --grid OUT.png [--within B] [--step 0.05] [--dpi D]
      render the page, or only region B, with a blue grid every STEP, labelled in
      fractions of the page or of B. Use it to read boxes by eye, and with
      --within B --step 0.01 to place a mark by eye where --find cannot see the
      text (text drawn as curves).
  python3 pdf_crop.py FILE.pdf PAGE --panels [--gap 2]
      print candidate panel boxes of a figure PDF: blocks of ink separated by
      white gaps of at least GAP points, cut recursively along rows and columns.
      Check them on the --grid image; merge or widen by hand where a label sits
      outside its panel. On a full paper page, text lines split too; use --grid.
  python3 pdf_crop.py FILE.pdf PAGE --gaps [--within B]
      print the white rows and columns of the page or of region B, in fractions
      of it. Veil edges and crop edges go inside these bands, never through a
      label, a tick or an arrow.
  python3 pdf_crop.py FILE.pdf PAGE --find "phrase" [--within B]
      print each occurrence of the phrase (consecutive words on one line, case
      ignored) with its box and ready deck.js calls: an underline below the
      descenders, an underline at the baseline (for tight rows such as tables), and
      an ellipse that contains the phrase. Each call says whether it would cross
      other ink on the rendered page (text, lines, frames, the descenders of the
      phrase itself) or crowd the next line below it, and a last line names the
      call to use (the baseline underline first for numbers and capitals). With --within, only
      occurrences inside that region are printed, in fractions of the region: give
      the same box as the --box crop and the calls refer to the cropped image as
      placed by fig().
"""
import argparse
import html
import math
import os
import re
import subprocess
import tempfile
from PIL import Image, ImageChops, ImageDraw

UNDER = 0.2      # underline below the descenders: box bottom + UNDER x box height
BASE = 0.86      # underline at the baseline: box top + BASE x box height (just below the
                 # baseline of the usual paper fonts; it touches g, p, y)
INK = 215        # grey level below which a pixel counts as ink for the mark checks
WHITE = 235      # grey level from which a pixel counts as white for gaps and crop edges

ap = argparse.ArgumentParser()
ap.add_argument('pdf')
ap.add_argument('page', type=int)
ap.add_argument('out', nargs='?')
ap.add_argument('--box')
ap.add_argument('--auto', action='store_true')
ap.add_argument('--grid', action='store_true')
ap.add_argument('--step', type=float, default=0.05)
ap.add_argument('--panels', action='store_true')
ap.add_argument('--gaps', action='store_true')
ap.add_argument('--gap', type=float, default=2.0, help='points')
ap.add_argument('--find')
ap.add_argument('--within')
ap.add_argument('--dpi', type=int)
a = ap.parse_intermixed_args()


def frac(s):
    v = [float(t) for t in s.split(',')]
    if len(v) != 4 or not (v[0] < v[2] and v[1] < v[3]):
        raise SystemExit('a box is x0,y0,x1,y1 with x0 < x1 and y0 < y1')
    return v


def render(dpi):
    base = os.path.join(tempfile.mkdtemp(), 'page')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(a.page), '-l', str(a.page), '-png', '-singlefile', a.pdf, base], check=True)
    return Image.open(base + '.png').convert('RGB')


def page_points():
    out = subprocess.run(['pdfinfo', '-f', str(a.page), '-l', str(a.page), a.pdf], capture_output=True, text=True).stdout
    m = re.search(r'Page\s+%d size:\s+([\d.]+) x ([\d.]+)' % a.page, out) or re.search(r'Page size:\s+([\d.]+) x ([\d.]+)', out)
    return float(m.group(1)), float(m.group(2))


def white_runs(g, axis, min_px=2):
    """White rows (axis 'y') or columns (axis 'x') of a greyscale image, as pixel runs."""
    n = g.size[1] if axis == 'y' else g.size[0]
    out, start = [], None
    for i in range(n):
        strip = g.crop((0, i, g.size[0], i + 1)) if axis == 'y' else g.crop((i, 0, i + 1, g.size[1]))
        white = strip.getextrema()[0] >= WHITE
        if white and start is None:
            start = i
        if (not white or i == n - 1) and start is not None:
            end = i if not white else i + 1
            if end - start >= min_px:
                out.append((start, end))
            start = None
    return out


if a.find:
    xml = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(a.page), '-l', str(a.page), a.pdf, '-'],
                         check=True, capture_output=True, text=True).stdout
    m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', xml)
    W, H = float(m.group(1)), float(m.group(2))
    X0, Y0, X1, Y1 = frac(a.within) if a.within else (0.0, 0.0, 1.0, 1.0)
    q = a.find.lower().split()
    g = render(200).convert('L')
    sx, sy = g.size[0] / W, g.size[1] / H
    px = g.load()

    def inked(x, y, ry):      # points; true when ink lies within a pixel (and ry rows) of (x, y)
        cx, cy = int(round(x * sx)), int(round(y * sy))
        return any(0 <= cx + dx < g.size[0] and 0 <= cy + dy < g.size[1] and px[cx + dx, cy + dy] < INK
                   for dx in (-1, 0, 1) for dy in range(-ry, ry + 1))

    def along(points, ry=0):
        pts = list(points)
        return sum(inked(x, y, ry) for x, y in pts) / max(1, len(pts))

    def crowded(y, xa, xb, c):
        # share of the line's length with ink in the band just below it, up to c points
        n = max(20, int((xb - xa) * sx))
        rows = range(int(round(y * sy)) + 2, int(round((y + c) * sy)) + 1)
        hit = 0
        for k in range(n + 1):
            x = int(round((xa + (xb - xa) * k / n) * sx))
            hit += any(0 <= x < g.size[0] and 0 <= r < g.size[1] and px[x, r] < INK for r in rows)
        return hit / (n + 1)

    def verdict(f, below=0.0):
        if f > 0.02:
            return f'crosses ink on {f * 100:.0f}% of its length'
        if below > 0.02:
            return 'crowds the line or object just below it'
        return 'clear'

    hits = 0
    for line in re.findall(r'<line\b.*?</line>', xml, flags=re.S):
        words = [(float(w[0]), float(w[1]), float(w[2]), float(w[3]), html.unescape(w[4])) for w in
                 re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', line)]
        for i in range(len(words) - len(q) + 1):
            ws = words[i:i + len(q)]
            if not all(q[k] in ws[k][4].lower() for k in range(len(q))):
                continue
            x0, y0 = min(w[0] for w in ws), min(w[1] for w in ws)       # points
            x1, y1 = max(w[2] for w in ws), max(w[3] for w in ws)
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if not (X0 <= cx / W <= X1 and Y0 <= cy / H <= Y1):
                continue
            fx = lambda v: (v / W - X0) / (X1 - X0)
            fy = lambda v: (v / H - Y0) / (Y1 - Y0)
            h = y1 - y0
            ey = h                                                       # ellipse half-height
            ex = (x1 - x0) / 2 / math.sqrt(0.75) + 0.25 * h              # half-width that contains the corners
            ya, yb = y1 + UNDER * h, y0 + BASE * h
            n = max(20, int((x1 - x0) * sx))
            fa = along((x0 + (x1 - x0) * k / n, ya) for k in range(n + 1))
            fb = along((x0 + (x1 - x0) * k / n, yb) for k in range(n + 1))
            fr = along(((cx + ex * math.cos(t * math.pi / 180), cy + ey * math.sin(t * math.pi / 180)) for t in range(0, 360, 2)), 1)
            ca, cb = crowded(ya, x0, x1, 0.25 * h), crowded(yb, x0, x1, 0.25 * h)
            text = ' '.join(w[4] for w in ws)
            print(f'{text!r}: box x {fx(x0):.3f}-{fx(x1):.3f}, y {fy(y0):.3f}-{fy(y1):.3f}')
            calls = [
                (fa, ca, f'd.underline(s, r, {fx(x0):.3f}, {fx(x1):.3f}, {fy(ya):.3f});', 'below the descenders', 'the underline below the descenders'),
                (fb, cb, f'd.underline(s, r, {fx(x0):.3f}, {fx(x1):.3f}, {fy(yb):.3f});', 'at the baseline', 'the underline at the baseline'),
                (fr, 0.0, f'd.ring(s, r, [{fx(cx - ex):.3f}, {fy(cy - ey):.3f}, {fx(cx + ex):.3f}, {fy(cy + ey):.3f}]);', 'ellipse', 'the ellipse'),
            ]
            for f, c, call, what, _ in calls:
                print(f'    {call:<52s} // {what}: {verdict(f, c)}')
            # numbers and capitals sit on the baseline: there the baseline underline is the tidier one
            order = calls if re.search(r'[gjpqy,;]', text) else [calls[1], calls[0], calls[2]]
            best = next((c for c in order if c[0] <= 0.02 and c[1] <= 0.02), None)
            if best:
                print(f'    use {best[4]}')
            else:
                print('    every mark crosses ink here: put a red note beside the figure that names the item, or crop closer')
            hits += 1
    if not hits:
        print('no match' + (' inside the region' if a.within else '') +
              '; if the figure draws its text as curves (common for plots), read the position on '
              '--grid OUT.png --within <box> --step 0.01')
    raise SystemExit(0)

if a.gaps:
    X0, Y0, X1, Y1 = frac(a.within) if a.within else (0.0, 0.0, 1.0, 1.0)
    im = render(a.dpi or 150).convert('L')
    w, h = im.size
    g = im.crop((int(X0 * w), int(Y0 * h), int(X1 * w), int(Y1 * h)))
    gw, gh = g.size
    rows = white_runs(g, 'y')
    cols = white_runs(g, 'x')
    print('white rows    (y, fractions of the %s): ' % ('region' if a.within else 'page') +
          ', '.join(f'{s / gh:.3f}-{e / gh:.3f}' for s, e in rows))
    print('white columns (x, fractions of the %s): ' % ('region' if a.within else 'page') +
          ', '.join(f'{s / gw:.3f}-{e / gw:.3f}' for s, e in cols))
    print('put veil and crop edges inside these bands (a band at 0 or 1 is the margin)')
    raise SystemExit(0)

if a.panels:
    dpi = a.dpi or 150
    mask = render(dpi).convert('L').point(lambda v: 255 if v < 235 else 0)
    Wp, Hp = mask.size
    g = max(2, round(a.gap * dpi / 72))

    def tight(b):
        bb = mask.crop(b).getbbox()
        return (b[0] + bb[0], b[1] + bb[1], b[0] + bb[2], b[1] + bb[3]) if bb else None

    def runs(b, axis):
        x0, y0, x1, y1 = b
        n = y1 - y0 if axis == 'y' else x1 - x0
        out, start, last = [], None, None
        for i in range(n):
            strip = (x0, y0 + i, x1, y0 + i + 1) if axis == 'y' else (x0 + i, y0, x0 + i + 1, y1)
            if mask.crop(strip).getbbox() is None:
                continue
            if start is None:
                start = i
            elif i - last - 1 >= g:
                out.append((start, last + 1))
                start = i
            last = i
        if start is not None:
            out.append((start, last + 1))
        return out

    def cut(b, depth):
        for axis in ('y', 'x'):
            rs = runs(b, axis)
            if len(rs) > 1 and depth < 6:
                res = []
                for s0, s1 in rs:
                    sub = (b[0], b[1] + s0, b[2], b[1] + s1) if axis == 'y' else (b[0] + s0, b[1], b[0] + s1, b[3])
                    t = tight(sub)
                    if t:
                        res += cut(t, depth + 1)
                return res
        return [b]

    full = mask.getbbox()
    if not full:
        raise SystemExit('blank page')
    boxes = [b for b in cut(full, 0) if (b[2] - b[0]) * (b[3] - b[1]) >= 0.01 * Wp * Hp]
    pad = 0.004
    for b in sorted(boxes, key=lambda b: (round(b[1] / Hp, 1), b[0])):
        f = [max(0, b[0] / Wp - pad), max(0, b[1] / Hp - pad), min(1, b[2] / Wp + pad), min(1, b[3] / Hp + pad)]
        print('--box ' + ','.join(f'{v:.3f}' for v in f) + f'    ({(f[2] - f[0]) * 100:.0f}% x {(f[3] - f[1]) * 100:.0f}% of the page)')
    raise SystemExit(0)

if not a.out:
    raise SystemExit('give an output file')

if a.grid:
    X0, Y0, X1, Y1 = frac(a.within) if a.within else (0.0, 0.0, 1.0, 1.0)
    dpi = a.dpi
    if not dpi:
        pw, _ = page_points()
        dpi = 100 if not a.within else int(min(1200, max(100, 1600 / ((X1 - X0) * pw / 72))))
    full = render(dpi)
    w, h = full.size
    im = full.crop((int(X0 * w), int(Y0 * h), int(X1 * w), int(Y1 * h))).convert('RGBA')
    over = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    w, h = im.size
    step = a.step
    n = int(round(1 / step))

    def label_every(px):      # the finest label spacing, a multiple of the step, with labels px apart
        for m in (1, 2, 5, 10, 20, 25, 50):
            if m * step * px >= 44 or m * step >= 0.5:
                return m
        return 50
    mx, my = label_every(w), label_every(h * 2.2)
    fmt = lambda f: f'{f:.2f}'.rstrip('0').rstrip('.')
    for k in range(1, n):
        f = k * step
        for axis, m in (('x', mx), ('y', my)):
            major = k % max(1, min(m, 5)) == 0
            col = (0, 90, 255, 170) if major else (0, 90, 255, 55)
            if axis == 'x':
                d.line([(f * w, 0), (f * w, h)], fill=col, width=1)
                if k % m == 0:
                    d.text((f * w + 2, 2), fmt(f), fill=(0, 60, 220, 255))
            else:
                d.line([(0, f * h), (w, f * h)], fill=col, width=1)
                if k % m == 0:
                    d.text((2, f * h + 2), fmt(f), fill=(0, 60, 220, 255))
    Image.alpha_composite(im, over).convert('RGB').save(a.out)
    print(a.out, im.size, 'grid every %g; labels every %g across, %g down, in fractions of the %s'
          % (step, mx * step, my * step, 'region' if a.within else 'page'))
    raise SystemExit(0)

im = render(a.dpi or 300)
if a.box:
    x0, y0, x1, y1 = frac(a.box)
    W, H = im.size
    box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
    full = im.convert('L')
    im = im.crop(box)
    g = im.convert('L')
    gw, gh = g.size
    reach = 0.04

    def white_col(x, ya, yb):
        return 0 <= x < W and full.crop((x, ya, x + 1, yb)).getextrema()[0] >= WHITE

    def white_row(y, xa, xb):
        return 0 <= y < H and full.crop((xa, y, xb, y + 1)).getextrema()[0] >= WHITE

    def nearest(test, start, step, limit):
        for k in range(1, limit):
            if test(start + step * k):
                return start + step * k
        return None

    notes = []
    edges = {
        'left': ((0, 0, 2, gh), 'y', lambda c: white_col(c, box[1], box[3]), box[0], -1, W, 'x'),
        'right': ((gw - 2, 0, gw, gh), 'y', lambda c: white_col(c, box[1], box[3]), box[2] - 1, 1, W, 'x'),
        'top': ((0, 0, gw, 2), 'x', lambda c: white_row(c, box[0], box[2]), box[1], -1, H, 'y'),
        'bottom': ((0, gh - 2, gw, gh), 'x', lambda c: white_row(c, box[0], box[2]), box[3] - 1, 1, H, 'y'),
    }
    at_border = {'left': box[0] <= 0, 'right': box[2] >= W, 'top': box[1] <= 0, 'bottom': box[3] >= H}
    for name, (band, along_axis, test, start, outward, size, coord) in edges.items():
        if at_border[name]:
            continue                       # the page ends there: nothing beyond to cut
        b = g.crop(band)
        if b.getextrema()[0] >= WHITE:
            continue
        mask = b.point(lambda v: 255 if v < WHITE else 0)
        bb = mask.getbbox()
        span = (bb[1] / gh, bb[3] / gh) if along_axis == 'y' else (bb[0] / gw, bb[2] / gw)
        lim = int(reach * size)
        out_c = nearest(test, start, outward, lim)
        in_c = nearest(test, start, -outward, lim)
        opts = []
        if out_c is not None:
            opts.append(f'{coord} = {out_c / size:.3f} (outward)')
        if in_c is not None:
            opts.append(f'{coord} = {in_c / size:.3f} (inward)')
        notes.append(f'  {name} edge cuts ink at {"y" if along_axis == "y" else "x"} {span[0]:.2f}-{span[1]:.2f} of the crop; '
                     + ('white line at ' + ' or '.join(opts) + ' of the page' if opts else f'no white line within {reach:.0%} of the page'))
    im.save(a.out)
    print(a.out, im.size)
    if notes:
        print('check the crop: ink touches its edge (a cut label, or a fragment of the next panel)')
        print('\n'.join(notes))
    raise SystemExit(0)
elif a.auto:
    box = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox()
    pad = 10
    im = im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.size[0]), min(box[3] + pad, im.size[1])))
im.save(a.out)
print(a.out, im.size)
