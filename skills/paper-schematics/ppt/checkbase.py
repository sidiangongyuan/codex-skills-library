"""checkbase.py: check where LibreOffice put each baseline against where figlib meant it to go.

usage: python checkbase.py fig.pdf raw.labels.json
Prints the mean, min and max baseline error per text size in em. Errors within about +-0.02 em are fine; a larger
systematic error means the BASE constant of figlib (opts.base) does not fit the font: set opts.base to the old value
plus the mean error and rebuild."""
import json, sys, pymupdf
CM = 2.54 / 72
log = json.load(open(sys.argv[2]))
pg = pymupdf.open(sys.argv[1])[0]
spans = [s for b in pg.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']]
d = []
for e in log:
    if e['rot']: continue
    best = None
    for s in spans:
        if s['text'].strip() and e['t'].strip().startswith(s['text'].strip()[:6]) and abs(s['size'] - e['size']) < 0.2:
            dx = s['origin'][0] * CM - e['x0']
            dy = s['origin'][1] * CM - e['yb']
            if abs(dx) < 0.1 and abs(dy) < 0.2 and (best is None or abs(dy) < abs(best)):
                best = dy
    if best is not None: d.append((e['size'], best, e['t']))
import statistics
for sz in sorted(set(x[0] for x in d)):
    v = [x[1] / (sz / 72 * 2.54) for x in d if x[0] == sz]
    print(f'size {sz}: n={len(v)} baseline error {statistics.mean(v):+.3f} em (min {min(v):+.3f}, max {max(v):+.3f})')
