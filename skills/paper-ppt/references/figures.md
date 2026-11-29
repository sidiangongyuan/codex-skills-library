# Figures

The paper's own figures are the evidence; reproduce them sharply and change nothing
inside them (keep their own colours, labels and notes). Crops are fine. Marks (red
underlines, ellipses, fading) go on top as separate shapes.

Keep the export in a script in the work folder (for example `make_assets.py`) that
writes every figure, crop and table with its box, so that a changed paper figure is
re-exported with one command. After any change to a paper figure, run it again,
check the crop boxes and the marks against the new images, render, and compare the
old and new deck page by page.

## Own paper with LaTeX source

- **Image figures** (`\includegraphics{x.pdf}` or `.png`): render the PDF with
  `pdftoppm -r 200 -png -singlefile x.pdf out` (use 110 to 170 dpi for very large
  pages so the file stays small); copy PNG/JPG as they are.
- **TikZ or pgfplots figures** in their own `.tex` files: compile each through the
  paper's own preamble:

  ```sh
  sh scripts/tex_figure.sh PAPER_DIR main.tex figures/x WORK/assets/x.png
  ```

  It writes `x.pdf` (the figure alone, cropped to its ink) and `x.png` (that PDF at
  600 dpi). Fractions of the PDF page are fractions of the PNG, so every tool below
  works on `x.pdf` with page number 1. A `review` option of the class or a package
  is removed (its line numbers would widen the crop).
- **Figures drawn inline** in a section file: copy the `tikzpicture` into its own
  file first, then use `tex_figure.sh`.
- **Figures drawn by a script** (matplotlib and the like): render the PDF the paper
  uses. When the figure has connectors or arrows that cross panels and the steps will
  fade some panels, run the script once more with those connectors switched off and
  use that version for the step pages.
- Save large photographs as JPEG (quality 90) and diagrams as PNG. Keep each slide
  image below about 3000 px wide.

## Tables

- **Own paper**: typeset the table from its own file, as it looks in the paper:

  ```sh
  sh scripts/tex_table.sh PAPER_DIR main.tex tables/main WORK/assets/tab_main.png
  ```

  The table is set in place, without its caption and citation numbers, and
  written as a cropped PDF and a PNG, like `tex_figure.sh`. Place underlines on its
  cells with `pdf_crop.py --find` on the PDF.
- **Someone else's paper**: crop the table from the PDF page (`--grid`, `--box`).
- To show only some rows, veil the others (rows not yet discussed) or crop. Drawing
  a short table yourself with `table3` is fine when it carries a few numbers in the
  slide language; keep the paper's values and units exactly.

## One panel of a figure

1. Get candidate boxes: `python3 scripts/pdf_crop.py x.pdf 1 --panels` prints one
   `--box x0,y0,x1,y1` per block of ink separated by white gaps (2 pt by default).
2. Check them by eye: `python3 scripts/pdf_crop.py x.pdf 1 --grid grid.png` draws a
   grid every 0.05 (`--step 0.01` for a finer one; `--within B` for one region,
   labelled in its own fractions). Widen a box where a panel label or caption sits
   outside it.
3. Crop: `python3 scripts/pdf_crop.py x.pdf 1 --box B assets/x_b.png --dpi 600`.
   When ink touches an edge of the crop (a label cut in half, a stray bracket or
   legend fragment of the next panel), it says so and prints the nearest white line
   on each side; move the edge there and crop again.

## Someone else's paper (PDF only)

- Locate the figure on its page with `--grid` (and `--find "Figure 3"` for the
  caption), then crop with `--box ... --dpi 300`. `--panels` also works on a
  paper page but splits text lines too.
- Every borrowed figure gets a grey source line at the bottom right:
  `图：Author et al., Venue Year, Fig. N` (use the slide language).

## Size on the slide

Text inside a figure should show at about 12 pt or more. The size on the slide is
the printed size times the scale (the width on the slide divided by the printed
width of the crop): a 7 pt label in a 3.3 in wide panel shown 6.6 in wide shows at
14 pt. When the whole figure would be smaller than that, show it whole for one step
and read the parts from crops.

## Marks on a figure

- Crop to the part the page talks about; a crop that the audience cannot read is
  worse than none.
- Place underlines and ellipses from the words themselves:

  ```sh
  python3 scripts/pdf_crop.py x.pdf 1 --find "decision: unchanged" --within B
  ```

  prints, for each occurrence inside box `B` (the same box as the crop), three
  ready calls in fractions of the crop: an underline below the descenders, an
  underline at the baseline, and an ellipse. Each call says whether it would cross
  other ink on the rendered figure (other text, lines, frames, the phrase's own
  descenders) or crowd the line below it, and a last line names the call to use: the
  baseline underline first for numbers and capitals and in tight rows such as
  tables, the lower underline for words with g, p or y. `r` is the rectangle returned
  by `d.fig()` for that crop.
- A word inside a framed node (a box, a rounded label, a callout bubble): every mark
  crosses the frame. A callout that the figure already frames needs no extra mark;
  for a plain node, put a red note beside the figure that names it, or underline the
  whole node just below its outline when that line stays inside its panel.
- Text drawn as curves (many plots) is invisible to `--find`; read the position on
  `--grid OUT.png --within B --step 0.01` and check the render.
- Use an ellipse only around something with white space all round; where it would
  cut neighbouring text or lines, underline instead.
- Check the render at reading size after placing marks.
- A page that uses a crop shows the whole figure on the step before it, the first
  time the figure is used (see the pattern "Whole figure, then the part" in
  page-patterns.md).
- A full-page overview figure is placed with its aspect ratio kept; the margins left
  on the sides take the source line.

## Fading

- A whole figure or panel not yet discussed: `d.fig(..., { faded: true })`.
- Part of a figure: `d.veil(s, r, [x0, y0, x1, y1])` over that part (a white shape
  with no outline). Put each edge of the veil in a white gap of the figure:
  `python3 scripts/pdf_crop.py x.pdf 1 --gaps --within B` lists the white rows and
  columns of the crop in its own fractions. An edge through a tick label, an axis
  title or an arrow leaves half of it dark, which reads as a rendering error.
- Connectors that cross panels: fade them whole with the panel they come from, or
  use the version of the figure without them (above).
- Text that belongs to the faded part: colour `S.faded`.
- The values live in `deck.js` (`fadeImage`, `fadeVeil`): the faded part shows at
  about a fifth to a quarter of its strength. Do not hide parts behind opaque white
  boxes; the audience should see that more is coming.
