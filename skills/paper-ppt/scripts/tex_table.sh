#!/bin/sh
# Typeset one table of a LaTeX paper through the paper's own preamble, as it looks in
# the paper but without its caption and citation numbers, cropped to its ink.
# usage: sh tex_table.sh PAPER_DIR MAIN_TEX TABLE_TEX OUT_PNG [DPI]
#   PAPER_DIR   folder the paper compiles from (inputs are resolved there)
#   MAIN_TEX    main file, relative to PAPER_DIR; everything before \begin{document}
#               is used as the preamble, with a "review" option of the class or a
#               package removed (KEEP_REVIEW=1 keeps it)
#   TABLE_TEX   file with the table: a table or table* environment, or a bare
#               tabular; relative to PAPER_DIR, given without .tex as \input takes it
#   OUT_PNG     output image
#   DPI         default 600
# Writes two files, as tex_figure.sh does:
#   OUT_PNG with .pdf instead of .png: the table as a PDF cropped to its ink. Use it
#     with pdf_crop.py --find to place underlines on cells.
#   OUT_PNG: that PDF rendered at DPI (fractions of the PDF page = fractions of the PNG).
# The table is set in place (no float) in one column at the paper's \textwidth;
# \caption is emptied, and \cite, \citep, \citet, \citealp, \parencite and \textcite
# print nothing (KEEP_CITE=1 keeps them). ENGINE=xelatex or lualatex selects another
# engine.
# Limits: macros that the paper defines outside the preamble (in a section file) must
# be copied into the table file; a table sized to \columnwidth comes out at the full
# text width; a table longer than one page keeps only its first page.
PAPER=$(cd "$1" && pwd) || exit 1
MAIN=$2
TAB=$3
OUT=$4
DPI=${5:-600}
ENGINE=${ENGINE:-pdflatex}
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
OUTPDF="${OUT%.png}.pdf"
mkdir -p "$(dirname "$OUT")" || exit 1
TMP=$(mktemp -d)
sed -n '1,/\\begin{document}/p' "$PAPER/$MAIN" | sed '$d' > "$TMP/pre.tex"
if [ "${KEEP_REVIEW:-0}" = 1 ]; then cp "$TMP/pre.tex" "$TMP/tab.tex"; else
  R='s/\[review\]//;s/\[review,/[/;s/,review\]/]/;s/,review,/,/;'
  sed -e "/\\\\documentclass/{$R}" -e "/\\\\usepackage/{$R}" "$TMP/pre.tex" > "$TMP/tab.tex"
fi
# After \begin{document}: packages such as caption and hyperref redefine \caption
# and the floats when the document starts, so these definitions come later.
cat >> "$TMP/tab.tex" <<'EOF'
\begin{document}
\pagestyle{empty}\thispagestyle{empty}
\makeatletter
\@ifundefined{onecolumn}{}{\onecolumn}
\renewenvironment{table}[1][]{\def\@captype{table}\par\centering}{\par}
\renewenvironment{table*}[1][]{\def\@captype{table}\par\centering}{\par}
\renewcommand{\caption}[2][]{}
\def\pptdrop#1{\@ifundefined{#1}{}{\expandafter\renewcommand\csname #1\endcsname[2][]{\unskip}}}
EOF
if [ "${KEEP_CITE:-0}" != 1 ]; then
  printf '%s\n' '\pptdrop{cite}\pptdrop{citep}\pptdrop{citet}\pptdrop{citealp}\pptdrop{parencite}\pptdrop{textcite}' >> "$TMP/tab.tex"
fi
printf '%s\n' '\makeatother' "\\input{$TAB}" '\end{document}' >> "$TMP/tab.tex"
cd "$PAPER" || exit 1
"$ENGINE" -interaction=nonstopmode -halt-on-error -output-directory="$TMP" "$TMP/tab.tex" > "$TMP/log.txt" 2>&1 || { echo "compile failed; see $TMP/tab.log"; grep -n '^!' -A3 "$TMP/tab.log" | head -12; exit 1; }
"$ENGINE" -interaction=nonstopmode -halt-on-error -output-directory="$TMP" "$TMP/tab.tex" > "$TMP/log.txt" 2>&1
pdfcrop --margins 0 "$TMP/tab.pdf" "$TMP/crop.pdf" > "$TMP/crop.txt" 2>&1 || { echo "pdfcrop failed; see $TMP/crop.txt"; exit 1; }
pdfseparate -f 1 -l 1 "$TMP/crop.pdf" "$OUTPDF" || exit 1
pdftoppm -r "$DPI" -f 1 -l 1 -png -singlefile "$OUTPDF" "${OUT%.png}"
python3 -c "from PIL import Image; im = Image.open('$OUT'); print('$OUT', im.size); print('$OUTPDF (cropped to the table; fractions of its page = fractions of the PNG)')"
