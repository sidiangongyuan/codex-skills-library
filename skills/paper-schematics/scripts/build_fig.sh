#!/bin/bash
# Build and audit one standalone TikZ figure.
#
# usage: build_fig.sh <figure.tex> --width-cm <print width> [--vocab <vocab.tex>] [--tag <tag>]
#                     [--tiles CxR] [--audit-dir <dir>] [--verbose]
#
#   --width-cm   width at which the paper prints the figure (\textwidth of the venue for a full-width
#                figure, \columnwidth for a one-column figure). Required: the type floor is checked at
#                this width.
#   --vocab      the paper's vocabulary file; the colour census names its colours. Default: vocab.tex
#                next to the figure, if present.
#   --tag        label for the tiles and the audit file (default: the file name).
#   --tiles      columns x rows of the 600-dpi tiles (default 4x2 for wide figures, 2x2 otherwise).
#   --audit-dir  where tiles and the audit text go (default: audit/ next to the figure). Use a scratch
#                folder to keep 600-dpi tiles out of the paper repository.
#   --verbose    also list the wire crossings of section X.
#
# Writes next to the .tex: <name>.pdf, <name>.build.log, <name>_preview.png (220 dpi); in the audit dir:
# <tag>_r?c?.png (600-dpi tiles), <tag>_full_600dpi.png and <tag>.audit.txt.
# Exit status: 0 clean, 1 audit findings to look at, 2 build, environment or audit failure, or the figure
# is not drawn at its print width.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
TEX=""; WIDTH=""; VOCAB=""; TAG=""; TILES=""; AUDIT=""; VERB=""
need() { [ $# -ge 2 ] && [ -n "$2" ] && [ "${2#--}" = "$2" ] || { echo "ERROR: $1 needs a value"; exit 2; }; }
while [ $# -gt 0 ]; do
  case "$1" in
    --width-cm) need "$@"; WIDTH=$2; shift 2;;
    --vocab) need "$@"; VOCAB=$2; shift 2;;
    --tag) need "$@"; TAG=$2; shift 2;;
    --tiles) need "$@"; TILES=$2; shift 2;;
    --audit-dir) need "$@"; AUDIT=$2; shift 2;;
    --verbose) VERB=-v; shift;;
    -h|--help) sed -n 2,21p "$0"; exit 0;;
    -*) echo "ERROR: unknown option $1"; exit 2;;
    *) TEX=$1; shift;;
  esac
done
[ -n "$TEX" ] && [ -f "$TEX" ] || { echo "ERROR: no figure .tex given or file missing: '$TEX'"; exit 2; }
[ -n "$WIDTH" ] || { echo "ERROR: --width-cm is required (the print width of this figure)"; exit 2; }
# resolve every path before changing directory
abspath() { (cd "$(dirname "$1")" 2>/dev/null && echo "$(pwd)/$(basename "$1")"); }
if [ -n "$VOCAB" ]; then VOCAB=$(abspath "$VOCAB"); [ -f "$VOCAB" ] || { echo "ERROR: vocab file not found"; exit 2; }; fi
if [ -n "$AUDIT" ]; then mkdir -p "$AUDIT" && AUDIT=$(cd "$AUDIT" && pwd) || { echo "ERROR: cannot create $AUDIT"; exit 2; }; fi

# ---------------------------------------------------------------- environment check (fail loudly)
PY=${FIG_PYTHON:-}
if [ -z "$PY" ]; then
  REALHOME=$(getent passwd "$(id -un)" 2>/dev/null | cut -d: -f6)
  CONDA_BASE=$(command -v conda >/dev/null 2>&1 && conda info --base 2>/dev/null)
  for c in python3 python ${CONDA_BASE:+"$CONDA_BASE/bin/python"} "$HOME/miniconda3/bin/python" "$HOME/anaconda3/bin/python" \
           ${REALHOME:+"$REALHOME/miniconda3/bin/python"} ${REALHOME:+"$REALHOME/anaconda3/bin/python"}; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c "import pymupdf, PIL" >/dev/null 2>&1; then PY=$c; break; fi
  done
fi
[ -n "$PY" ] && "$PY" -c "import pymupdf, PIL" >/dev/null 2>&1 || {
  echo "ERROR: no Python with pymupdf and Pillow found (set FIG_PYTHON, or: pip install pymupdf pillow)."
  echo "       The audit cannot run, and a figure without the audit is not finished."; exit 2; }
command -v pdflatex >/dev/null || { echo "ERROR: pdflatex not found"; exit 2; }
command -v pdftoppm >/dev/null || { echo "ERROR: pdftoppm (poppler-utils) not found"; exit 2; }
for sty in standalone.cls tikz.sty pgfplots.sty helvet.sty sansmath.sty fontawesome5.sty; do
  kpsewhich $sty >/dev/null || echo "WARNING: $sty not found by kpsewhich; the build may fail"
done

# ---------------------------------------------------------------- build
DIR=$(cd "$(dirname "$TEX")" && pwd); N=$(basename "$TEX" .tex); TAG=${TAG:-$N}
cd "$DIR"
[ -z "$VOCAB" ] && [ -f vocab.tex ] && VOCAB="$DIR/vocab.tex"
AUDIT=${AUDIT:-$DIR/audit}; mkdir -p "$AUDIT"
pdflatex -interaction=nonstopmode -halt-on-error "$N.tex" > "$N.build.log" 2>&1 || {
  echo "BUILD FAILED"; grep -n "^!" -A6 "$N.build.log" | head -30; exit 2; }
grep -i "overfull\|underfull\|missing character\|font warning" "$N.build.log" | head -8
BORDER=$(grep -m1 '\\documentclass' "$N.tex" | sed -n 's/.*border=\([0-9.]*\)pt.*/\1/p'); BORDER=${BORDER:-1}

# ---------------------------------------------------------------- audit
ARGS=("$N.pdf" --border "$BORDER" --print-width-cm "$WIDTH")
[ -n "$VOCAB" ] && ARGS+=(--vocab "$VOCAB")
[ -n "$VERB" ] && ARGS+=("$VERB")
"$PY" "$HERE/fig_audit.py" "${ARGS[@]}" > "$AUDIT/$TAG.audit.txt" 2>&1
STATUS=$?
grep -v -i deprecat "$AUDIT/$TAG.audit.txt"
if grep -q '^  WIDTH' "$AUDIT/$TAG.audit.txt"; then
  echo "NOT AT PRINT WIDTH: redraw the canvas at $WIDTH cm (never rescale the include)."
  exit 2
fi
if [ $STATUS -gt 1 ] || ! grep -q '^== [0-9]* findings ==' "$AUDIT/$TAG.audit.txt"; then
  echo "AUDIT FAILED (status $STATUS): the audit did not complete; nothing is finished until it does."
  exit 2
fi
if [ -z "$TILES" ]; then
  TILES=$("$PY" -c "import pymupdf;r=pymupdf.open('$N.pdf')[0].rect;print('4x2' if r.width>2*r.height else '2x2')") || exit 2
fi
"$PY" "$HERE/fig_tiles.py" "$N.pdf" "$AUDIT" "$TAG" "${TILES%x*}" "${TILES#*x}" 600 2>&1 | grep -v -i deprecat
[ "${PIPESTATUS[0]}" -eq 0 ] || { echo "TILES FAILED"; exit 2; }
pdftoppm -r 220 -png -singlefile "$N.pdf" "${N}_preview" || { echo "PREVIEW FAILED"; exit 2; }
echo "preview: $DIR/${N}_preview.png   tiles: $AUDIT/${TAG}_r*c*.png   audit: $AUDIT/$TAG.audit.txt"
exit $STATUS
