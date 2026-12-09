#!/bin/sh
# render.sh: export a figure pptx to PDF and PNG with LibreOffice, in the paper's font.
# The pptx names Times New Roman (what PowerPoint and WPS use); LibreOffice would put Liberation Serif in its place, so
# the export uses a copy that names the paper's Times clone (TeX Gyre Termes, the font newtx sets the paper in).
# The PDF is what the paper includes at 100 %.
# usage: sh render.sh fig.pptx outdir [dpi]      -> outdir/fig.pdf, outdir/fig-1.png (one PNG per slide)
# env:   FIG_FONT (font named in the pptx, default "Times New Roman"), FIG_PAPER_FONT (default "TeX Gyre Termes"),
#        FIG_FONT_DIR (folder with the paper font; default: the TeX Gyre folder found by kpsewhich), PY (python3)
set -e
IN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
OUT=$2; DPI=${3:-600}
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
B=$(basename "$IN" .pptx)
FONT=${FIG_FONT:-Times New Roman}; PAPER=${FIG_PAPER_FONT:-TeX Gyre Termes}; PY=${PY:-python3}
FDIR=${FIG_FONT_DIR:-$(dirname "$(kpsewhich texgyretermes-regular.otf 2>/dev/null || echo /nonexistent/x)")}
[ -d "$FDIR" ] || { echo "render.sh: paper font folder not found; set FIG_FONT_DIR"; exit 2; }
LO="$OUT/.lo"; mkdir -p "$LO/home"
cat > "$LO/fonts.conf" <<XML
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>$FDIR</dir>
</fontconfig>
XML
TMP=$(mktemp -d "$LO/render.XXXX")
"$PY" - "$IN" "$TMP/$B.pptx" "$FONT" "$PAPER" <<'PYX'
import sys, zipfile
src, dst, a, b = sys.argv[1:5]
zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d = zi.read(it.filename)
    if it.filename.endswith('.xml'):
        d = d.replace(('typeface="%s"' % a).encode(), ('typeface="%s"' % b).encode())
    zo.writestr(it, d)
zo.close()
PYX
FONTCONFIG_FILE="$LO/fonts.conf" HOME="$LO/home" soffice --headless --convert-to pdf --outdir "$OUT" "$TMP/$B.pptx" > "$OUT/$B.soffice.log" 2>&1
rm -rf "$TMP"
[ -s "$OUT/$B.pdf" ] || { echo "render.sh: soffice failed; see $OUT/$B.soffice.log"; exit 1; }
rm -f "$OUT/$B"-*.png
pdftoppm -r "$DPI" -png "$OUT/$B.pdf" "$OUT/$B"
pdffonts "$OUT/$B.pdf"
