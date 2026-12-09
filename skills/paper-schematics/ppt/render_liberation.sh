#!/bin/sh
# render_liberation.sh: second render with Liberation Serif, which has the advance widths of Times New Roman, so the
# layout matches what the author sees in PowerPoint or WPS. Compare it with the paper-font render (scriptcheck.py):
# every separately placed sub- or superscript must sit on its letter in both.
# usage: sh render_liberation.sh fig.pptx outdir [dpi]   -> outdir/liberation.pdf, outdir/liberation-1.png
# env:   FIG_FONT (font named in the pptx, default "Times New Roman"), PY (python3)
set -e
IN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
OUT=$2; DPI=${3:-600}; FONT=${FIG_FONT:-Times New Roman}; PY=${PY:-python3}
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); mkdir -p "$OUT/.lo/home"
fc-list | grep -qi "Liberation Serif" || { echo "render_liberation.sh: Liberation Serif is not installed"; exit 2; }
"$PY" - "$IN" "$OUT/liberation.pptx" "$FONT" <<'PYX'
import sys, zipfile
src, dst, a = sys.argv[1:4]
zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d = zi.read(it.filename)
    if it.filename.endswith('.xml'):
        d = d.replace(('typeface="%s"' % a).encode(), b'typeface="Liberation Serif"')
    zo.writestr(it, d)
zo.close()
PYX
HOME="$OUT/.lo/home" soffice --headless --convert-to pdf --outdir "$OUT" "$OUT/liberation.pptx" > "$OUT/liberation.soffice.log" 2>&1
[ -s "$OUT/liberation.pdf" ] || { echo "render_liberation.sh: soffice failed; see $OUT/liberation.soffice.log"; exit 1; }
rm -f "$OUT"/liberation-*.png
pdftoppm -r "$DPI" -png "$OUT/liberation.pdf" "$OUT/liberation"
pdffonts "$OUT/liberation.pdf"
