"""make_metrics.py: write the advance widths (em) that figlib.js places text with, for another font family.

usage: python make_metrics.py out.json REGULAR BOLD ITALIC BOLDITALIC [--chars EXTRA]
       (font files: .otf/.ttf/.pfb that PyMuPDF can open)
metrics/times.json was made from TeX Gyre Termes (texgyretermes-{regular,bold,italic,bolditalic}.otf, found with
kpsewhich); TeX Gyre Termes and Times New Roman share these widths for ASCII. Pass the new file as
createFigure(w, h, { metrics: require('./my.json'), font: 'Font Name In PowerPoint' }) and re-check the baseline with
checkbase.py. The default character set is printable ASCII plus the symbols below; add more with --chars.
"""
import argparse, json, pymupdf
ap = argparse.ArgumentParser()
ap.add_argument('out'); ap.add_argument('r'); ap.add_argument('b'); ap.add_argument('i'); ap.add_argument('bi')
ap.add_argument('--chars', default='')
a = ap.parse_args()
chars = [chr(c) for c in range(32, 127)] + list('·×–—‖…′−≤≥') + list(a.chars)
out = {}
for st in ('r', 'b', 'i', 'bi'):
    F = pymupdf.Font(fontfile=getattr(a, st))
    out[st] = {ch: round(F.text_length(ch, fontsize=1), 3) for ch in chars}
    out[st + '_asc'], out[st + '_desc'] = F.ascender, F.descender
json.dump(out, open(a.out, 'w'))
print(f'wrote {a.out}: {len(chars)} characters x 4 styles')
