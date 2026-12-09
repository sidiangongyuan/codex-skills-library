#!/usr/bin/env python3
"""Mechanical audit of a one-page figure PDF, from TikZ or exported from PPT (paths are sampled, not boxed;
fills are tested against their flattened outline, so a disc's bounding-box corners do not count as the disc).

  W  print width: the PDF page against --print-width-cm; every size below is scaled to print
  F  font sizes as printed: text below --floor, sub/superscripts below --script-floor
  X  an element that lies partly inside and partly outside a box (closed shape >= 0.25 cm);
     wires (stroked polylines) are listed separately because they cross panels on purpose
  B  anything inside a step badge other than its own digit
  O  a fill painted later that covers text or a glyph
  T  text closer than --clear pt to a line, a shape border, an image or other text
  A  arrows whose shaft is too short to read
  C  census of fill colours, stroke colours and dash patterns, labelled from --vocab when given
Exit status: 0 no findings, 1 findings, 2 cannot audit (bad input or print width off by more than 2%).
Coordinates: TikZ cm (origin at the lower-left of the content, standalone border 1 pt).
"""
import math, argparse, os, sys, traceback


def _fail(t, v, tb):
    traceback.print_exception(t, v, tb)
    print('AUDIT ERROR: the audit did not complete')
    sys.stdout.flush()
    os._exit(2)


sys.excepthook = _fail
import pymupdf as fitz

CM = 2.54 / 72.0
ap = argparse.ArgumentParser()
ap.add_argument('pdf')
ap.add_argument('--floor', type=float, default=6.4)
ap.add_argument('--script-floor', type=float, default=4.6)
ap.add_argument('--tol', type=float, default=0.5, help='pt')
ap.add_argument('--clear', type=float, default=1.2, help='pt')
ap.add_argument('--border', type=float, default=1.0)
ap.add_argument('--print-width-cm', type=float, default=None, help='width at which the paper prints this PDF')
ap.add_argument('--vocab', default=None, help='vocabulary .tex with \\definecolor{name}{HTML}{RRGGBB} lines')
ap.add_argument('-v', action='store_true')
args = ap.parse_args()

pg = fitz.open(args.pdf)[0]
H = pg.rect.height
import re, sys
print('== W  print width ==')
page_cm = pg.rect.width * CM
if args.print_width_cm:
    SCALE = args.print_width_cm / page_cm
    print(f'  page {page_cm:.2f} cm, prints at {args.print_width_cm:.2f} cm: scale {SCALE:.3f}')
    if abs(SCALE - 1) > 0.02:
        print('  WIDTH the figure is scaled by more than 2%; redesign it at its print width (type sizes below are scaled)')
else:
    SCALE = 1.0
    print(f'  page {page_cm:.2f} cm; no --print-width-cm given, sizes assume 100% scale (not verified)')


def tx(x):
    return (x - args.border) * CM


def ty(y):
    return (H - args.border - y) * CM


def fr(r):
    return f"x {tx(r[0]):5.2f}..{tx(r[2]):5.2f} y {ty(r[3]):5.2f}..{ty(r[1]):5.2f}"


def fp(p):
    return f"({tx(p[0]):.2f},{ty(p[1]):.2f})"


def col(c):
    return '-' if c is None else '#%02X%02X%02X' % tuple(int(round(v * 255)) for v in c[:3])


def sample(items, step=0.5):
    pts = []
    for it in items:
        k = it[0]
        if k == 'l':
            a, b = it[1], it[2]
            n = max(1, int(math.hypot(b.x - a.x, b.y - a.y) / step))
            pts += [(a.x + (b.x - a.x) * i / n, a.y + (b.y - a.y) * i / n) for i in range(n + 1)]
        elif k == 'c':
            p0, c1, c2, p3 = it[1], it[2], it[3], it[4]
            L = math.hypot(c1.x - p0.x, c1.y - p0.y) + math.hypot(c2.x - c1.x, c2.y - c1.y) + math.hypot(p3.x - c2.x, p3.y - c2.y)
            n = max(8, int(L / step))
            for i in range(n + 1):
                t = i / n; m = 1 - t
                pts.append((m**3 * p0.x + 3*m*m*t * c1.x + 3*m*t*t * c2.x + t**3 * p3.x,
                            m**3 * p0.y + 3*m*m*t * c1.y + 3*m*t*t * c2.y + t**3 * p3.y))
        elif k in ('re', 'qu'):
            if k == 're':
                r = it[1]; cs = [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1)]
            else:
                q = it[1]; cs = [(q.ul.x, q.ul.y), (q.ur.x, q.ur.y), (q.lr.x, q.lr.y), (q.ll.x, q.ll.y)]
            for j in range(4):
                a, b = cs[j], cs[(j + 1) % 4]
                n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
                pts += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
    return pts


def subpaths(items, step=0.5):
    """The outline of a drawing as polylines, one per subpath: curves flattened (sampled every `step` pt, at least
    8 segments per curve), rectangles and quads as their own closed polylines. A new subpath starts where an item
    does not begin at the previous item's end."""
    polys, cur, last = [], [], None
    for it in items:
        k = it[0]
        if k in ('re', 'qu'):
            if cur:
                polys.append(cur); cur, last = [], None
            polys.append(sample([it], step))
            continue
        start = it[1]
        if last is not None and math.hypot(start.x - last[0], start.y - last[1]) > 0.01:
            polys.append(cur); cur = []
        pts = sample([it], step)
        cur += pts if not cur else pts[1:]
        last = (it[-1].x, it[-1].y)
    if cur:
        polys.append(cur)
    return [q for q in polys if len(q) >= 2]


def _seg_hits_rect(a, b, r):
    """Liang-Barsky: does the segment a-b touch the rectangle r = (x0, y0, x1, y1)?"""
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for pp, q in ((-dx, a[0] - r[0]), (dx, r[2] - a[0]), (-dy, a[1] - r[1]), (dy, r[3] - a[1])):
        if pp == 0:
            if q < 0:
                return False
        else:
            t = q / pp
            if pp < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def _inside_fill(p, polys):
    """Even-odd test of point p against the filled region bounded by the (implicitly closed) subpaths."""
    c = False
    for q in polys:
        for i in range(len(q)):
            a, b = q[i], q[i - 1]
            if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
                c = not c
    return c


def fill_hits_rect(e, r):
    """True when the filled region of path e (its real outline, not its bounding box) touches the rectangle r."""
    polys = e['polys']
    for q in polys:
        for i in range(len(q)):
            if _seg_hits_rect(q[i - 1], q[i], r):   # i = 0 closes the subpath
                return True
    return _inside_fill(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), polys)


DESC = set('gjpqy(),;[]{}|Q')
# ink extent of common symbols as (bottom, top) in em above the baseline
SYM = {'.': (0.0, 0.1), ',': (-0.15, 0.1), ':': (0.0, 0.5), '\u00b7': (0.2, 0.35), '\u22c5': (0.2, 0.35),
       '\u2205': (-0.06, 0.78), '+': (0.06, 0.6), '=': (0.18, 0.48), '-': (0.25, 0.35), '\u2212': (0.22, 0.32)}
ASC = set('bdfhiklt0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ()[]{}/|?!%&@#$')
els = []
for d in pg.get_drawings():
    r = d['rect']
    els.append(dict(kind='path', seq=d['seqno'], r=(r.x0, r.y0, r.x1, r.y1), type=d['type'], fill=d.get('fill'),
                    stroke=d.get('color'), lw=d.get('width') or 0, items=''.join(i[0] for i in d['items']),
                    pts=sample(d['items']), polys=subpaths(d['items']), dashes=d.get('dashes')))
for s in pg.get_texttrace():
    chars = [c for c in s['chars'] if chr(c[0]).strip()]
    if not chars:
        continue
    txt = ''.join(chr(c[0]) for c in s['chars'])
    size = s['size']
    x0 = min(c[3][0] for c in chars); x1 = max(c[3][2] for c in chars)
    top, bot = 1e9, -1e9
    for c in chars:
        ch, oy = chr(c[0]), c[2][1]
        if ch in SYM:
            lo, hi = SYM[ch]
            t, b = oy - hi * size, oy - lo * size
        elif c[0] >= 0xE000:
            hgt = c[3][3] - c[3][1]
            t, b = c[3][1] + 0.12 * hgt, c[3][3] - 0.12 * hgt  # icon font: trim the font box
        elif c[0] > 0x2000 or ch not in ASC and not ch.isalpha():
            t, b = c[3][1], c[3][3]  # symbols: font box
        else:
            t = oy - (0.72 if ch in ASC else 0.53) * size
            b = oy + (0.21 * size if ch in DESC else 0.0)
        top, bot = min(top, t), max(bot, b)
    b = s['bbox']
    els.append(dict(kind='text', seq=s['seqno'], r=(b[0], b[1], b[2], b[3]), ink=(x0, top, x1, bot), txt=txt.strip(),
                    size=size))
for im in pg.get_image_info():
    b = im['bbox']
    els.append(dict(kind='image', seq=-1, r=(b[0], b[1], b[2], b[3])))
paths = [e for e in els if e['kind'] == 'path']
texts = [e for e in els if e['kind'] == 'text']


def W(r): return r[2] - r[0]
def Hh(r): return r[3] - r[1]
def inside(p, r, m): return r[0] + m < p[0] < r[2] - m and r[1] + m < p[1] < r[3] - m
def outside(p, r, m): return p[0] < r[0] - m or p[0] > r[2] + m or p[1] < r[1] - m or p[1] > r[3] + m
def contains(a, b, tol=0.0): return a[0] - tol <= b[0] and a[1] - tol <= b[1] and a[2] + tol >= b[2] and a[3] + tol >= b[3]
def overlap(a, b): return min(a[2], b[2]) - max(a[0], b[0]) > 0 and min(a[3], b[3]) - max(a[1], b[1]) > 0


def rdist(p, r):
    dx = max(r[0] - p[0], 0, p[0] - r[2]); dy = max(r[1] - p[1], 0, p[1] - r[3])
    return math.hypot(dx, dy)


def desc(e):
    if e['kind'] == 'text':
        return f"text '{e['txt']}'"
    if e['kind'] == 'image':
        return 'image'
    return f"path[{e['type']}] fill {col(e['fill'])} stroke {col(e['stroke'])} lw {e['lw']:.2f} {e['items'][:8]}"


def is_wire(e):
    return e['kind'] == 'path' and e['fill'] is None and set(e['items']) <= {'l'}


n = 0
print('== F  font sizes as printed ==')
print('sizes as printed:', sorted(set(round(t['size'] * SCALE, 2) for t in texts)))
for t in sorted(texts, key=lambda t: t['size']):
    script = any(o is not t and o['size'] > t['size'] * 1.15 and max(o['r'][0] - t['r'][2], t['r'][0] - o['r'][2]) < 1.0
                 and min(t['r'][3], o['r'][3]) - max(t['r'][1], o['r'][1]) > -1.0 for o in texts)
    fl = args.script_floor if script else args.floor
    if t['size'] * SCALE < fl - 0.03:
        n += 1
        print(f"  SMALL {'script' if script else 'text'} {t['size'] * SCALE:.2f}pt printed '{t['txt']}' {fr(t['r'])}")

print('== X  elements partly inside, partly outside a box ==')
def closed(e):
    p = e['pts']
    return len(p) > 2 and math.hypot(p[0][0] - p[-1][0], p[0][1] - p[-1][1]) < 0.5
boxes = [e for e in paths if W(e['r']) >= 0.25 / CM and Hh(e['r']) >= 0.25 / CM and
         (e['items'] in ('re', 'qu') or e['items'].startswith('lclclclc') or e['items'] in ('llll', 'lllll')) and
         (e['items'] in ('re', 'qu') or closed(e))]
wires = []
for B in boxes:
    R = B['r']
    for e in els:
        if e is B or contains(e['r'], R, 0.3):
            continue
        if e['kind'] == 'path':
            pin = [p for p in e['pts'] if inside(p, R, args.tol)]
            pout = [p for p in e['pts'] if outside(p, R, args.tol)]
            if not pin or not pout:
                continue
            depth = max(min(p[0] - R[0], R[2] - p[0], p[1] - R[1], R[3] - p[1]) for p in pin)
            far = max(rdist(p, R) for p in pout)
            if depth < 1.0 and is_wire(e):
                continue  # a wire that ends on the border
            msg = f"BOX {desc(B)} [{fr(R)}] / {desc(e)} [{fr(e['r'])}] in {depth*CM:.2f} out {far*CM:.2f} cm"
            (wires if is_wire(e) else [None]).append(msg)
            if not is_wire(e):
                n += 1; print('  ' + msg)
        else:
            r = e['ink'] if e['kind'] == 'text' else e['r']
            if not overlap(r, R) or contains(R, r, args.tol):
                continue
            n += 1
            print(f"  BOX {desc(B)} [{fr(R)}] / {desc(e)} [{fr(r)}] partly outside")
print(f'  ({len(wires)} wire crossings, listed with -v)') if wires else None

print('== B  foreign marks inside step badges ==')
badges = [e for e in paths if e['fill'] is not None and e['items'].count('c') >= 4 and 0.2 / CM < W(e['r']) < 0.45 / CM
          and abs(W(e['r']) - Hh(e['r'])) < 0.5 and max(e['fill'][:3]) < 0.25]
for bd in badges:
    R = bd['r']; cx, cy, rad = (R[0] + R[2]) / 2, (R[1] + R[3]) / 2, W(R) / 2
    for e in els:
        if e is bd:
            continue
        if e['kind'] == 'text':
            if contains(R, e['ink'], 0.5):
                continue
            if overlap(e['ink'], R):
                n += 1; print(f"  badge at {fp((cx, cy))}: {desc(e)}")
        elif e['kind'] == 'path':
            hit = [p for p in e['pts'] if math.hypot(p[0] - cx, p[1] - cy) < rad + 0.8]
            if hit and not contains(e['r'], R, 2.0):
                n += 1; print(f"  badge at {fp((cx, cy))}: {desc(e)} {'(wire)' if is_wire(e) else ''}")

print('== O  later fills covering text or glyphs ==')
for a in texts:
    for e in paths:
        if e['seq'] > a['seq'] and e['fill'] is not None and overlap(e['r'], a['ink']) and W(e['r']) > 0.08 / CM \
                and fill_hits_rect(e, a['ink']):
            n += 1; print(f"  {desc(a)} [{fr(a['ink'])}] covered by later {desc(e)} [{fr(e['r'])}]"); break

print('== T  text clearance ==')
for t in texts:
    I = t['ink']; worst = None
    for e in els:
        if e is t:
            continue
        if e['kind'] == 'text':
            J = e['ink']
            same = min(I[3], J[3]) - max(I[1], J[1]) > 0.3 * min(Hh(I), Hh(J)) and (abs(J[0] - I[2]) < 3.0 or abs(I[0] - J[2]) < 3.0)
            if same or contains(J, I, 0.5) or contains(I, J, 0.5):
                continue
            d = 0.0 if overlap(I, J) else min(rdist(p, J) for p in [(I[0], I[1]), (I[2], I[1]), (I[0], I[3]), (I[2], I[3]),
                                                                       ((I[0] + I[2]) / 2, I[1]), ((I[0] + I[2]) / 2, I[3])])
        elif e['kind'] == 'image':
            if not overlap(e['r'], (I[0] - args.clear, I[1] - args.clear, I[2] + args.clear, I[3] + args.clear)):
                continue
            d = 0.0
        else:
            if e['fill'] is not None and e['stroke'] is None:
                if contains(e['r'], I, 0.0) or not overlap(e['r'], (I[0] - args.clear, I[1] - args.clear, I[2] + args.clear, I[3] + args.clear)):
                    continue  # background, or far away
                if contains(I, e['r'], 0.5) or W(e['r']) < 0.02 / CM:
                    continue
                if not e['pts']:
                    d = 9
                elif overlap(e['r'], I) and fill_hits_rect(e, I):
                    d = 0.0
                else:
                    d = min(rdist(p, I) for p in e['pts'])
            else:
                if not e['pts'] or (e['stroke'] is not None and min(e['stroke'][:3]) > 0.88 and e['fill'] is None):
                    continue  # no geometry, or a light plot grid line
                d = min(rdist(p, I) for p in e['pts'])
        if d < args.clear and (worst is None or d < worst[0]):
            worst = (d, e)
    if worst:
        n += 1
        print(f"  '{t['txt']}' {t['size']:.1f}pt [{fr(I)}] {worst[0]:.2f}pt from {desc(worst[1])} [{fr(worst[1]['r'])}]")
print('== A  arrows with a short shaft ==')
heads = [e for e in paths if e['fill'] is not None and e['items'] in ('llll', 'lll', 'lllll', 'lcl', 'lclc', 'clcl', 'cccc', 'lcc', 'ccl') and W(e['r']) < 0.2 / CM and Hh(e['r']) < 0.2 / CM]
for wv in paths:
    if not is_wire(wv) or len(wv['pts']) < 2:
        continue
    segs = wv['items'].count('l')
    L = sum(math.hypot(wv['pts'][i + 1][0] - wv['pts'][i][0], wv['pts'][i + 1][1] - wv['pts'][i][1]) for i in range(len(wv['pts']) - 1))
    if segs == 1 and L < 0.11 / CM:
        end = wv['pts'][-1]
        if any(rdist(end, h['r']) < 1.0 for h in heads):
            n += 1; print(f"  shaft {L*CM:.3f} cm at {fp(wv['pts'][0])} -> {fp(end)}")
print('== C  colour and dash census ==')
names = {}
if args.vocab:
    for m in re.finditer(r'\\definecolor\{(\w+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}', open(args.vocab).read()):
        names['#' + m.group(2).upper()] = m.group(1)
def lab(c):
    h = col(c)
    return f"{h} {names.get(h, '')}".rstrip()
from collections import Counter
fills = Counter(lab(e['fill']) for e in paths if e['fill'] is not None)
strokes = Counter(lab(e['stroke']) for e in paths if e['stroke'] is not None and e['lw'] > 0)
dashes = Counter((e['dashes'] or '').strip() for e in paths if e['stroke'] is not None and e['dashes'] and e['dashes'].strip() not in ('[] 0', '[]0', ''))
print('  fills  :', ', '.join(f'{k} x{v}' for k, v in fills.most_common()))
print('  strokes:', ', '.join(f'{k} x{v}' for k, v in strokes.most_common()))
print('  dashes :', ', '.join(f'{k} x{v}' for k, v in dashes.most_common()) or 'none')
print('  (hex values without a name are tints or mixes of the named colours, or colours outside the vocabulary)')
if args.v and wires:
    print('== X  wire crossings (verbose) ==')
    print('\n'.join('  ' + w for w in wires))
print(f'== {n} findings ==')
if args.print_width_cm and abs(SCALE - 1) > 0.02:
    sys.exit(2)
sys.exit(1 if n else 0)
