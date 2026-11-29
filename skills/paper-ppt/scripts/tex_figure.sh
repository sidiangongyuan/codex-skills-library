#!/bin/sh
# Compile one figure file of a LaTeX paper through the paper's own preamble.
# usage: sh tex_figure.sh PAPER_DIR MAIN_TEX FIGURE_TEX OUT_PNG [DPI]
#   PAPER_DIR   folder the paper compiles from (inputs are resolved there)
#   MAIN_TEX    main file, relative to PAPER_DIR; everything before
#               \begin{document} is used as the preamble, with a "review" option
#               of the class or a package removed (review rulers and line numbers
#               would widen the crop; KEEP_REVIEW=1 keeps it)
#   FIGURE_TEX  file with the figure body (tikzpicture, forest, ...), relative to
#               PAPER_DIR, given without .tex the way \input takes it
#   OUT_PNG     output image
#   DPI         default 600
# Writes two files:
#   OUT_PNG with .pdf instead of .png: the figure as a PDF cropped to its ink
#     (pdfcrop, no margin). Use it with pdf_crop.py: --box to cut a panel,
#     --find to get word positions as fractions of the figure or of the panel.
#   OUT_PNG: that PDF rendered at DPI, so fractions of the PDF page are
#     fractions of the PNG.
# ENGINE=xelatex or lualatex selects another engine (default pdflatex).
PAPER=$(cd "$1" && pwd) || exit 1
MAIN=$2
FIG=$3
OUT=$4
DPI=${5:-600}
ENGINE=${ENGINE:-pdflatex}
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
OUTPDF="${OUT%.png}.pdf"
mkdir -p "$(dirname "$OUT")" || exit 1
TMP=$(mktemp -d)
sed -n '1,/\\begin{document}/p' "$PAPER/$MAIN" | sed '$d' > "$TMP/pre.tex"
if [ "${KEEP_REVIEW:-0}" = 1 ]; then cp "$TMP/pre.tex" "$TMP/fig.tex"; else
  R='s/\[review\]//;s/\[review,/[/;s/,review\]/]/;s/,review,/,/;'
  sed -e "/\\\\documentclass/{$R}" -e "/\\\\usepackage/{$R}" "$TMP/pre.tex" > "$TMP/fig.tex"
fi
printf '%s\n' '\begin{document}' '\pagestyle{empty}' '\thispagestyle{empty}' '\begin{center}' "\\input{$FIG}" '\end{center}' '\end{document}' >> "$TMP/fig.tex"
cd "$PAPER" || exit 1
"$ENGINE" -interaction=nonstopmode -halt-on-error -output-directory="$TMP" "$TMP/fig.tex" > "$TMP/log.txt" 2>&1 || { echo "compile failed; see $TMP/fig.log"; grep -n '^!' -A3 "$TMP/fig.log" | head -12; exit 1; }
"$ENGINE" -interaction=nonstopmode -halt-on-error -output-directory="$TMP" "$TMP/fig.tex" > "$TMP/log.txt" 2>&1
pdfcrop --margins 0 "$TMP/fig.pdf" "$OUTPDF" > "$TMP/crop.txt" 2>&1 || { echo "pdfcrop failed; see $TMP/crop.txt"; exit 1; }
pdftoppm -r "$DPI" -f 1 -l 1 -png -singlefile "$OUTPDF" "${OUT%.png}"
python3 -c "from PIL import Image; im = Image.open('$OUT'); print('$OUT', im.size); print('$OUTPDF (cropped to the figure; fractions of its page = fractions of the PNG)')"
