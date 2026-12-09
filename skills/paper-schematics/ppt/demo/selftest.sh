#!/bin/sh
# selftest.sh: check that the toolkit works on this machine: install its dependencies in a scratch work folder,
# build the demo figure, render it in the paper font and in Liberation Serif, run the script and baseline checks and
# the audit. The skill folder itself stays free of node_modules.
# Then it repeats the documented setup of a paper: vocab-template.js copied into the work folder as vocab.js, a
# minimal figure that requires ./vocab, built with build.sh and PPT_TOOLKIT unset.
# usage: sh <skill>/ppt/demo/selftest.sh WORKDIR    (env PY: python with lxml, pymupdf, PIL)
H=$(cd "$(dirname "$0")/.." && pwd); WD=${1:?usage: selftest.sh WORKDIR}
mkdir -p "$WD"; cd "$WD" || exit 2
if [ ! -d node_modules/pptxgenjs ]; then
  cp "$H/package.json" "$H/package-lock.json" . && npm ci --no-audit --no-fund || { echo "selftest: npm ci failed"; exit 2; }
fi
sh "$H/build.sh" "$H/demo/demo.js" demo_out --tiles 2x1 --vocab "$H/vocab-template.js"; RC=$?
[ $RC -ge 2 ] && { echo "selftest: build failed"; exit 2; }
for x in fig.pptx fig.pdf fig-1.png preview.png tiles/t_r0c0.png liberation/liberation.pdf liberation/liberation-1.png \
         scripts.txt baseline.txt audit.txt; do
  [ -s "demo_out/$x" ] || { echo "selftest: missing demo_out/$x"; exit 2; }
done
cp "$H/vocab-template.js" vocab.js
cat > fig_min.js <<'JS'
const { createFigure, C, T } = require('./vocab');
const f = createFigure(4.0, 1.2);
f.newSlide();
f.strip(0.7, 0.6, 'a', C.roleA);
f.arrow([[1.15, 0.6], [2.25, 0.6]]);
f.label(2.45, 0.6, [['y', { i: true, sub: 't' }]], { anchor: 'w', size: T.sym });
f.save(process.argv[2]);
JS
env -u PPT_TOOLKIT sh "$H/build.sh" fig_min.js min_out > min_out.log 2>&1; R2=$?
[ $R2 -ge 2 ] && { cat min_out.log; echo "selftest: the documented setup (vocab.js + figure in the work folder) failed"; exit 2; }
[ -s min_out/fig.pdf ] || { echo "selftest: missing min_out/fig.pdf"; exit 2; }
echo "selftest: documented setup builds (exit $R2): $WD/min_out/fig.pdf"
echo "selftest: all outputs present in $WD/demo_out (build exit $RC: 0 clean, 1 something to read)"
[ $R2 -gt $RC ] && RC=$R2
exit $RC
