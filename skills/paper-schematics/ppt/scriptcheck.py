"""scriptcheck.py: compare two renders of the same figure (paper font vs. Liberation Serif) and report how far every
small separately placed text (sub- and superscripts, default <= 6.5 pt) and every prime moved between them.

usage: python scriptcheck.py fig.pdf liberation.pdf [--max-size 6.5] [--tol 0.01]
A script that moves more than --tol cm is not anchored to its letter (see references/ppt.md, "Scripts").
Exit status 1 when any script moved more than --tol.
"""
import argparse, sys, pymupdf
CM = 2.54 / 72
ap = argparse.ArgumentParser(); ap.add_argument('a'); ap.add_argument('b')
ap.add_argument('--max-size', type=float, default=6.5); ap.add_argument('--tol', type=float, default=0.01)
args = ap.parse_args()
def spans(p):
    out = []
    for blk in pymupdf.open(p)[0].get_text('rawdict')['blocks']:
        for l in blk.get('lines', []):
            for s in l['spans']:
                ch = [c for c in s['chars'] if c['c'].strip()]
                if not ch: continue
                t = ''.join(c['c'] for c in ch)
                if s['size'] <= args.max_size or t in ("′", "'", '″'):
                    out.append((t, ch[0]['bbox'][0] * CM, s['origin'][1] * CM, s['size']))
    return sorted(out, key=lambda e: (round(e[2], 1), e[1]))
A, B = spans(args.a), spans(args.b)
bad = 0
if len(A) != len(B):
    print(f'different number of scripts: {len(A)} vs {len(B)}'); sys.exit(1)
for (ta, xa, ya, sa), (tb, xb, yb, sb) in zip(A, B):
    dx, dy = xb - xa, yb - ya
    flag = abs(dx) > args.tol or abs(dy) > args.tol
    bad += flag
    print(f"{ta!r:6} {sa:4.1f} pt at ({xa:6.3f}, {ya:6.3f}) cm: moved {dx:+.3f}, {dy:+.3f} cm{'  <-- check' if flag else ''}")
print(f'{len(A)} scripts, {bad} moved more than {args.tol} cm')
sys.exit(1 if bad else 0)
