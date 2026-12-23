# Putting the figure in the paper

## 1. Files and widths

- Print widths: compile a probe with the paper's own class and preamble options, e.g.
  `\documentclass[...]{<venue class>}` + `\begin{document}\typeout{TW=\the\textwidth\space CW=\the\columnwidth}\end{document}`,
  and convert pt to cm (1 pt = 0.03515 cm). CVPR/ICCV: 496.8 pt = 17.46 cm and 237.1 pt = 8.33 cm.
- Float: a full-width figure uses `figure*`. A teaser on page 1 of a two-column template goes
  above the abstract with the template's pattern (CVPR/ICCV:
  `\twocolumn[{\renewcommand\twocolumn[1][]{#1}\maketitle\begin{center}...\end{center}}]`);
  follow what the paper already does.

- Source, PPT route: `paper/figures/src/<name>.js` (draws with `vocab.js`) in a folder that
  holds the toolkit's `node_modules`; its build writes `<outdir>/fig.pptx` and `<outdir>/fig.pdf`.
  The paper includes the exported PDF; the `.pptx` is kept next to the source as the editable
  version the author opens and changes.
- Source, TikZ route: `paper/figures/src/<name>.tex` (standalone class, `\input{vocab}`).
- Images in `paper/figures/src/img/`.
- Output: copy the figure's PDF to `paper/figures/<name>.pdf`; the paper includes it
  with `\includegraphics[width=\textwidth]{figures/<name>.pdf}` (or `\columnwidth`). The
  canvas is already at that width, so the include does not rescale it by more than 2%.
- The source in `src/` (`.js` or `.tex`) is the figure's single source of truth; the PDF in
  `figures/` and the `.pptx` are its build outputs. If the author edits the `.pptx` by hand,
  port the change back into the source before the next build, or the build overwrites it. Back up the previous source and PDF before a revision starts (Stage 0 of a
  revision), outside the paper tree or in a dated folder.
- Keep the 600-dpi tiles out of the paper repository: TikZ `--audit-dir` to a scratch folder;
  PPT, give `build.sh` an output folder outside the repository (or one listed in `.gitignore`)
  and copy `fig.pptx` and `fig.pdf` into the paper's figure folders.

## 2. Caption

- Takeaway first (usually the claim sentence), then each panel, then how to read the
  encodings. When `$paper-core-sections` or `$paper-visual-craft` is installed, their caption
  guidance applies as well.
- Describe exactly what is drawn: every glyph, colour and line type the reader needs, and the
  operating points or numbers shown. Use the text's names and symbols.
- The caption adds no claim the body text does not make.
- Captions and delivery reports follow the author's writing rules (for example, no sentence
  that frames a point by first denying an alternative).
- Step badges in the caption: use glyphs that match the figure's badges, e.g. `\ding{202}`-
  `\ding{205}` from `pifont` (load it in the paper preamble if missing; that is a preamble
  change to report, not body text).
- If the body text does not cite the figure yet, propose the citing sentence to the author or
  the writing workflow; inserting it is a body-text edit.
- Run the project's prose checks on the caption if it has them.

## 3. Page check

1. Compile the paper (e.g. `latexmk -pdf`); confirm no new overfull boxes or undefined
   references.
2. Render the page with the figure at 150-200 dpi and look at it at print scale.
   Include it in the same review if the brief allows.
3. Confirm the page count and where the main text ends (e.g. with `pdftotext -layout`). A
   one-line growth of a full-width caption moves two column lines and can push the last line
   of the main text to the next page.

## 4. When the figure or caption does not fit

In this order:

1. Tighten the caption (shorter wording with the same content; drop a section reference before
   dropping an encoding explanation).
2. Reduce the figure height (tighter rows, fewer blank areas), and rebuild and re-audit.
3. If the paper still does not fit, stop. Hand the author (or the writing workflow) a short list
   of proposed body-text cuts with their line savings, such as one-word widows that a trim of
   the same sentence would remove; do not make them.
