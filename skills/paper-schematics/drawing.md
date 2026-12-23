# Drawing paper diagrams

## Scope

- Core: the **teaser** (Figure 1) and the **method overview** figure.
- Same rules, short extra guidance: **motivation** figures and **module-detail** figures
  ([rhetoric.md](references/rhetoric.md) Sections 4 and 6).
- Small data panels inside these figures (a curve in a teaser panel; one or two real inputs
  shown as a failure case or showcase inside a schematic) belong here, because they share the
  vocabulary.
- Out of scope: standalone statistical plots and qualitative result grids (several inputs by
  several methods, in the experiments); the project's plotting tools own them. Body text of
  the paper is out of scope too.
- For planning alone, use the [planning guide](references/planning/workflow.md).
  Use `$paper-visual-craft` for standalone data plots, result grids and tables.

## Design and verification

1. **Semantic colour.** Each colour stands for one role (an agent, the method, a baseline's
   cost). The same thing has the same colour in every figure of the paper. No decorative colour.
2. **One glyph vocabulary.** The same kind of thing is always drawn with the same glyph
   (e.g. a square for one instance or token). Teaser and overview share the vocabulary.
   Anything a glyph can show is shown by the glyph, and a labelled box is the fallback.
   The vocabulary file is `paper/figures/src/vocab.js` on the PPT route and
   `paper/figures/src/vocab.tex` on the TikZ route.
3. **Line types carry meaning.** Each line type (solid, dashed, dotted, thick) means one thing
   in the schematic parts; plot panels declare their series styles (e.g. a dashed variant
   curve). All of them are declared in the vocabulary file; nothing is dashed or dotted for
   decoration.
4. **Little text, dense and aligned.** Numbers only where they carry the claim. No large empty
   areas. Elements align on shared rows and columns and repeat their arrangement.
5. **Type floor at print size.** Design at the final print width and include at 100%. Printed
   text >= 6.4 pt, sub/superscripts >= 4.6 pt (no `\tiny` in TikZ). The audit checks this at
   the width given to it.
6. **Faithful to the paper.** Before drawing, list the facts the figure must match. Every
   element matches a fact; nothing shows a mechanism the authors have not stated or a result
   that was not measured.
7. **Mechanical audit.** Run the build script and inspect the rendered output at its target
   size. Inspect all tiles on a new figure. On a local repair check the changed area and its
   neighbors, then expand coverage if the layout or shared vocabulary changed.
   - PPT: `<skill>/ppt/build.sh` builds the slide, groups it, exports the PDF in the paper's
     font, runs `scripts/fig_audit.py` on that PDF, cuts the 600-dpi tiles, and renders a
     second time with Liberation Serif (the widths PowerPoint and WPS use); every sub- and
     superscript must sit on its letter in both renders.
   - TikZ: `scripts/build_fig.sh` compiles, audits and cuts the tiles.
8. **Independent review.** For a finished new figure, combine layout, factual accuracy
   and print legibility in one independent review. Follow the approved reader and data
   boundaries. Respect previews, blind reviews and any limits on sharing. Review small
   changes yourself. Document any missing independent check.

Use the current brief and accepted project conventions first. Treat the examples and
`taste-log.md` as defaults when they fit the paper.

Defaults (change them per paper only for a reason) are in
[visual-system.md](references/visual-system.md) Section 2: Helvetica 0.92, 9/8/7 pt nominal,
a tinted panel per agent or data source, the key outside the panels, numbered step badges.
On the PPT route the toolkit sets text in Times (Times New Roman in the .pptx, the paper's
Times clone in the PDF); another font family needs its own metrics file
([ppt.md](references/ppt.md), "Fonts").

## Files

Paths starting with `<skill>/` are in this skill's directory; all other paths are in the
paper's repository.

| File | Read when |
|---|---|
| `<skill>/taste-log.md` | Consult for applicable conventions when drawing. |
| [references/rhetoric.md](references/rhetoric.md) | Deciding what a figure says and which devices show it. |
| [references/visual-system.md](references/visual-system.md) | Building the vocabulary file; numeric defaults; layout craft. |
| [references/review.md](references/review.md) | Auditing, reading tiles, briefing the reviewer, stop rules. |
| [references/integration.md](references/integration.md) | Placing the figure, the caption, the page check. |
| [references/ppt.md](references/ppt.md) | PPT route: install, build, check, and the pitfalls of PowerPoint text and arrows. |
| `<skill>/ppt/` | PPT toolkit: `figlib.js` (drawing and text library), `build.sh` (every build), render and check scripts, `vocab-template.js`, `demo/selftest.sh`. |
| `<skill>/ppt/vocab-template.js`, `<skill>/vocab-template.tex` | Starting a new paper's vocabulary file (PPT route, TikZ route). |
| `<skill>/exemplars/<paper>/` | Optional examples approved by the author. None ship with this skill. Look at `*_preview.png` first; read a source only for a specific technique. Each folder has NOTES.md (claim, devices, critique history). To build one, copy the folder to a scratch directory first. |
| `<skill>/scripts/build_fig.sh` | TikZ route, every build: compile, audit, tiles, preview (`--help`). |
| `<skill>/scripts/fig_audit.py` | The audit both routes run on the figure's PDF. |

## Workflow

Match the stages to the request. Preserve accepted originals and keep previews separate.
A local fix needs the relevant drawing and output checks. For a redesign, inspect the existing
source and PDF and identify the problem before choosing a new layout (review.md, Section 3).

**Stage 0 - Set up.** Choose the route: **PPT by default**; **TikZ** when the author asks for
it or when the figure to revise is already TikZ. The later stages are the same on both routes;
only the build and audit commands differ. Find the paper source and the figure folder (default
`paper/figures/src/` for sources, `paper/figures/` for the PDFs the paper includes). Find the
venue's `\textwidth` and `\columnwidth` (integration.md, Section 1). Choose a scratch folder for
the 600-dpi tiles. Read `<skill>/taste-log.md`. Open the paper's vocabulary file (`vocab.js`
or `vocab.tex` in `paper/figures/src/`); if there is none, create it from the route's template
(visual-system.md, Section 1) before any figure. On the PPT route, install the toolkit's
dependencies in the figure folder once (ppt.md, "Install"). Use only permitted examples.

**Stage 1 - Facts.** List the facts this figure must match, numbered F1, F2, ... with their
source: the paper draft (section), the author's notes or messages, the code, or experiment
logs. Include names, symbols and equation numbers the figure will use, and every number it will
print with its source. A result that is not measured yet is drawn as a marked placeholder and
listed as pending in the delivery report. If a fact the figure needs is missing, draw only what
is stated and report the gap.

**Stage 2 - Claim and devices.** Write the one sentence the reader should believe after this
figure. Choose the devices that make it visible (rhetoric.md). Put a contract comment at the
top of the figure's source (`.js` or `.tex`; the exemplars show the format): claim, devices and why, the hero
element (what the eye should hit first), what each panel or zone contributes, and the deletion
test (what could be removed without weakening the claim; remove it). Panel count,
quantification and result panels follow from the claim; none is required.

**Stage 3 - Layout.** Choose a reading order that supports the claim. Compare rough
layouts when there is a meaningful tradeoff. Define rows, columns and panel edges as named
constants (`const` in JavaScript or `\def` in TeX).

**Stage 4 - Draw.** Use only the vocabulary file's colours, glyphs and styles; add a missing
glyph or style to the vocabulary file. Build after each round of changes:
- PPT (from the figure folder): `sh <skill>/ppt/build.sh <name>.js <outdir> --width-cm <print width> --vocab vocab.js`
- TikZ: `<skill>/scripts/build_fig.sh paper/figures/src/<name>.tex --width-cm <print width> --audit-dir <scratch>`

Fix one class of defect per round. If the same defect survives two rounds, change the layout
around it. Before review, run two self-checks and fix what they find:
- **Words and key.** Read labels alongside the marks they explain. Retain needed symbols,
  short step labels and measured values. Remove redundant text. Check the entire figure for
  meaningful glyphs, colors and line styles. Explain each in place or in the key.
- **Space:** list every blank region larger than a module box, and move an element into it
  or reduce the canvas height.

Draft the caption when the figure is stable.

**Stage 5 - Check the output.** Prepare a preview, the facts, the claim and a draft
caption where requested. Confirm the figure uses final results when available. For a preview
request, return the checked draft and wait for the author's direction.

**Stage 6 - Integrate if requested.** Use [the integration guide](references/integration.md)
to check actual width, caption, citations and page count in the rendered paper. If fitting
the figure requires body edits beyond the request, identify them for the author.

**Stage 7 - Review and deliver.** Arrange the one applicable independent check
([review guide](references/review.md), Section 4) with approved inputs. Resolve supported
findings and check the changed area yourself. Report deliverable paths, checks performed,
remaining concerns and any pending publication decisions. Distinguish previews from final
assets.

## Reuse

Keep project-specific feedback with the project. Obtain approval before editing reusable
skill files or retaining examples. Respect the author's privacy and licensing limits.
