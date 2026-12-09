# PPT route: building figures as editable PowerPoint slides

The default route. The figure is one slide of native PowerPoint shapes (rectangles, ellipses,
lines, custom geometry, text boxes; images only for real data such as photos or rendered
frames), drawn at its print size. The paper includes the PDF that LibreOffice exports in the
paper's font; the author opens and edits the `.pptx` in PowerPoint or WPS. Every check of the
TikZ route applies to the exported PDF.

## 1. Install (once per paper)

The skill keeps no `node_modules`; the dependencies live in the paper's figure folder.

```
cd paper/figures/src/<figure folder>
cp <skill>/ppt/package.json <skill>/ppt/package-lock.json .
npm ci                      # installs pptxgenjs 4.0.1 exactly as locked
```

Also needed: Node 18 or newer (tested with 20), LibreOffice (`soffice`), poppler (`pdftoppm`, `pdffonts`), a Python
with `lxml`, `pymupdf` and `PIL` (pass it as `PY=...` when `python3` lacks them), the paper's
Times clone (TeX Gyre Termes, found with `kpsewhich`), and Liberation Serif (`fc-list`).
Check the machine with `sh <skill>/ppt/demo/selftest.sh <scratch folder>`: it installs the
dependencies there, builds the demo figure and runs every check; it ends with "all outputs
present" and exit 0.

## 2. Files

| File | Role |
|---|---|
| `ppt/figlib.js` | Drawing library: `createFigure(w, h, opts)` returns `f` with `rect`, `ellipse`, `line`, `geom` (custom geometry with Bezier segments), `poly`, `smooth`, `arrow`, `runsAt`, `label`, `mathAt`, `mathWidth`, `image`, `group`, `save`. Helpers: `placePolys` (place a glyph outline), `polyDist`, `clearEnd` (arrow end that keeps a gap to a glyph's outline). |
| `ppt/vocab-template.js` | Start of the paper's `vocab.js`: role colours, type sizes, example glyph functions (placeholders). |
| `ppt/build.sh` | Every build: node, `post.py`, `render.sh`, preview, `tiles.py`, `render_liberation.sh`, `scriptcheck.py`, `checkbase.py`, `scripts/fig_audit.py`. |
| `ppt/post.py` | Turns the `G<n>:<name>` shape runs of `f.group` into PowerPoint groups; round caps for shapes named `... [rnd]`; counts text boxes with insets or autofit (should be 0). |
| `ppt/render.sh` | LibreOffice export in the paper font (the `.pptx` names Times New Roman; a copy names TeX Gyre Termes). |
| `ppt/render_liberation.sh` | Second export with Liberation Serif, which has Times New Roman's widths: what PowerPoint and WPS show. |
| `ppt/scriptcheck.py` | Compares the two exports: how far each sub- and superscript moved. |
| `ppt/checkbase.py` | Compares each baseline in the PDF with where `figlib` meant it. |
| `ppt/tiles.py`, `ppt/grid_overlay.py` | 600-dpi tiles; 0.5 cm grid plus the figure's own columns and rows, for the review. |
| `ppt/metrics/times.json`, `ppt/make_metrics.py` | Advance widths that text is placed with; regenerate for another font family. |
| `ppt/demo/` | A small generic figure and the self-test. |

## 3. A figure script

```js
const { createFigure, C, T } = require('./vocab');        // vocab.js from ppt/vocab-template.js
const W = 17.46, H = 6.0;                                  // print size (cm); layout constants next
const f = createFigure(W, H);
f.newSlide();
f.rect(0, 0.06, 5.0, 5.8, { fill: 'EFF7F6', r: 0.10, name: 'panel' });
f.label(0.14, 0.30, 'title', { anchor: 'w', size: T.title, bold: true, color: C.roleA });
f.label(2.0, 2.0, [['x', { i: true, sup: '′', sub: 't' }]], { size: T.sym });
f.arrow([[1.0, 3.0], [3.0, 3.0]], { color: C.ink });
f.save(process.argv[2]);
```

Build from the figure folder: `sh <skill>/ppt/build.sh fig.js out/v1 --width-cm 17.46 --vocab vocab.js`.
`build.sh` sets `PPT_TOOLKIT` to `<skill>/ppt`, which `vocab.js` uses to find `figlib.js`; to run
`node fig.js` by hand, set `PPT_TOOLKIT` yourself.
Deliver `out/v1/fig.pptx`; the paper includes `out/v1/fig.pdf`. Keep one output folder per
version, so earlier versions stay comparable.

## 4. Pitfalls and the rules that avoid them

These come from figures that looked right in LibreOffice and broke in PowerPoint or WPS.

- **Scripts are separate text boxes.** PowerPoint and LibreOffice scale baseline-shifted runs
  differently (LibreOffice draws them at about 58 %), so a sub- or superscript set as a run
  property lands at different sizes and heights. `figlib` draws every script as its own small
  text box with an explicit size (`sizes.script`, primes at full size).
- **Anchor the text around a script.** A script placed at an x computed from one font's widths
  drifts off its letter in a font with other widths (PowerPoint uses Times New Roman; the
  paper PDF uses a Times clone). The run before a script is right-aligned and ends where the
  script starts; the run after the last script is left-aligned from it (`mathAt`, on by
  default). Only the outer ends of the label move between fonts.
- **Check with Liberation Serif.** `render_liberation.sh` shows what PowerPoint shows;
  `scriptcheck.py` must report 0 scripts moved by more than 0.01 cm. Look at the crops too.
- **Width slack of text boxes.** Text boxes have zero inset and a little width slack so a
  slightly wider font does not wrap. Put the slack on the side the text grows into: a
  right-aligned box ends at the text's right end, a left-aligned box starts at its left end.
  When a box switches from left to right alignment, move the slack to the other side, or the
  text shifts by twice the slack.
- **Rare math glyphs as shapes.** A symbol outside the common Times set (e.g. ‖, U+2016) may be
  narrower or missing in Times New Roman, and PowerPoint then takes it from another font. Draw
  it as shapes (two thin strokes for ‖) sized from the paper font's render.
- **Arrowheads are filled triangles.** Line-end arrowheads scale with the line width in
  PowerPoint only. `arrow()` draws the head as its own triangle, grouped with the shaft, and
  warns (`CHECKS`) when the last segment is shorter than 0.3 cm or not longer than the head.
- **Zero insets, no autofit, groups.** Every text box has zero insets and no autofit (checked
  by `post.py`), and every composite element (a glyph, a label with scripts, a plot, a key
  entry) is one group, so the author can move it without breaking it apart.
- **Arrow ends from the glyph's outline.** An arrow that points at a glyph ends at least
  1.5 mm short of the glyph's outline. Compute the end from the outline with `clearEnd`; a
  distance from the glyph's centre misjudges long or rotated glyphs. Closer than about 1 mm,
  tip and glyph merge at print size.
- **Baseline.** LibreOffice puts the baseline of a vertically centred line 0.40 em below the
  box centre for these fonts (`opts.base`). `checkbase.py` reports the error per size; keep it
  within about ±0.02 em. PowerPoint may place baselines slightly differently; leave at least
  1.5 pt between text and nearby lines.

## 5. Fonts

`metrics/times.json` holds the advance widths of TeX Gyre Termes, which match Times New Roman
for the characters used. For another family (e.g. a sans-serif house style), make a metrics
file from the four font files with `make_metrics.py`, pass it with `font` (the name PowerPoint
knows) to `createFigure`, set `FIG_FONT`, `FIG_PAPER_FONT` and `FIG_FONT_DIR` for the renders,
find a font with the PowerPoint font's widths for the second render, and re-check the baseline
with `checkbase.py`.

## 6. When to use TikZ instead

When the author asks for TikZ, or the figure to revise is already TikZ. Mixing routes inside
one figure is not supported; across figures, keep the vocabulary identical (same hex colours,
same glyph shapes and sizes in cm).
