#!/bin/sh
# build.sh: build and check one version of a PPT figure.
#   node fig.js -> post.py (groups) -> render.sh (paper font: the PDF the paper includes, 600 dpi PNG) -> preview
#   (220 dpi) -> tiles -> render_liberation.sh (PowerPoint widths) -> scriptcheck.py -> checkbase.py -> fig_audit.py
# usage: sh <skill>/ppt/build.sh fig.js outdir [--width-cm W] [--tiles CxR] [--vocab vocab.js|vocab.tex]
#   Run it from the folder that holds node_modules/pptxgenjs (see references/ppt.md, "Install"); fig.js draws with
#   figlib.js and saves to process.argv[2]. --width-cm: print width (default: the slide width, i.e. include at 100 %).
#   --vocab: the colour census of fig_audit names the colours of vocab.js (its export C) or of a vocab.tex.
# writes outdir/: raw.pptx, raw.labels.json, fig.pptx (deliver this), fig.pdf (the paper includes this), fig-1.png,
#   preview.png, tiles/, liberation/, scripts.txt, baseline.txt, audit.txt
# env: PY (python with lxml, pymupdf and PIL; default python3), FIG_FONT, FIG_PAPER_FONT, FIG_FONT_DIR (render.sh),
#      PPT_TOOLKIT (set here to this folder unless given)
# exit: 0 clean; 1 something to read (arrow CHECKS, a script off its letter, audit findings); 2 tool failure
H=$(cd "$(dirname "$0")" && pwd); SK=$(dirname "$H")
export PPT_TOOLKIT=${PPT_TOOLKIT:-$H}          # vocab.js finds figlib.js through it
JS=$1; OUT=$2; shift 2 || { sed -n '2,13p' "$0"; exit 2; }
W=""; TILES=4x2; VOCAB=""
while [ $# -gt 0 ]; do case $1 in
  --width-cm) W=$2; shift 2;; --tiles) TILES=$2; shift 2;; --vocab) VOCAB=$2; shift 2;;
  *) echo "build.sh: unknown option $1"; exit 2;; esac; done
PY=${PY:-python3}
"$PY" -c "import lxml, pymupdf, PIL" 2>/dev/null || { echo "build.sh: $PY lacks lxml, pymupdf or PIL; set PY"; exit 2; }
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); RC=0
node "$JS" "$OUT/raw.pptx" > "$OUT/build.log" 2>&1 || { cat "$OUT/build.log"; exit 2; }
cat "$OUT/build.log"; grep -q '^CHECKS:' "$OUT/build.log" && RC=1
"$PY" "$H/post.py" "$OUT/raw.pptx" "$OUT/fig.pptx" || exit 2
PY="$PY" sh "$H/render.sh" "$OUT/fig.pptx" "$OUT" 600 > "$OUT/fonts.txt" || { cat "$OUT/fonts.txt"; exit 2; }
echo "fonts in fig.pdf: $(tail -n +3 "$OUT/fonts.txt" | awk '{print $1}' | sort -u | tr '\n' ' ')"
pdftoppm -r 220 -png -f 1 -l 1 -singlefile "$OUT/fig.pdf" "$OUT/preview"
rm -rf "$OUT/tiles"; mkdir -p "$OUT/tiles"
"$PY" "$H/tiles.py" "$OUT/fig-1.png" "$OUT/tiles/t" "${TILES%x*}" "${TILES#*x}" > /dev/null
PY="$PY" sh "$H/render_liberation.sh" "$OUT/fig.pptx" "$OUT/liberation" 600 > /dev/null || exit 2
"$PY" "$H/scriptcheck.py" "$OUT/fig.pdf" "$OUT/liberation/liberation.pdf" > "$OUT/scripts.txt" || RC=1
echo "scripts: $(tail -1 "$OUT/scripts.txt")"
"$PY" "$H/checkbase.py" "$OUT/fig.pdf" "$OUT/raw.labels.json" > "$OUT/baseline.txt"; sed 's/^/baseline /' "$OUT/baseline.txt"
[ -n "$W" ] || W=$("$PY" -c "import pymupdf,sys; print(round(pymupdf.open(sys.argv[1])[0].rect.width*2.54/72,3))" "$OUT/fig.pdf")
VT=""
case "$VOCAB" in
  *.js) VT="$OUT/.vocab_colours.tex"
        node -e "const v=require(require('path').resolve(process.argv[1])); for (const [k,c] of Object.entries(v.C||{})) console.log('\\\\definecolor{'+k+'}{HTML}{'+c+'}')" "$VOCAB" > "$VT" || exit 2;;
  *.tex) VT=$VOCAB;;
esac
"$PY" "$SK/scripts/fig_audit.py" "$OUT/fig.pdf" --print-width-cm "$W" --border 0 ${VT:+--vocab "$VT"} > "$OUT/audit.txt"; A=$?
[ $A -ge 2 ] && { cat "$OUT/audit.txt"; exit 2; }; [ $A -eq 1 ] && RC=1
echo "audit: $(grep -E 'findings' "$OUT/audit.txt" | tail -1)  ($OUT/audit.txt)"
echo "outputs in $OUT: fig.pptx, fig.pdf, fig-1.png, preview.png, tiles/, liberation/"
exit $RC
