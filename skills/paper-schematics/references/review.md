# Audit and review

## 1. Mechanical audit (`ppt/build.sh` or `scripts/build_fig.sh`)

```
sh <skill>/ppt/build.sh fig.js <outdir> --width-cm 17.46 --vocab vocab.js            # PPT route
scripts/build_fig.sh figures/src/fig.tex --width-cm 17.46 [--vocab figures/src/vocab.tex]   # TikZ route
```

Exit 0: no findings. Exit 1: findings to look at. Exit 2: the build or the environment failed,
or the figure is scaled by more than 2% at the given print width; nothing is finished until
this is fixed. Both routes run `scripts/fig_audit.py` on the figure's PDF (the table below).
TikZ outputs: `fig.pdf`, `fig_preview.png` (220 dpi), `audit/<tag>_r?c?.png` (600-dpi tiles),
`audit/<tag>.audit.txt`. PPT outputs (in `<outdir>`): `fig.pptx`, `fig.pdf`, `preview.png`,
`tiles/`, `audit.txt`, plus the PPT checks: `liberation/` (the second render with
PowerPoint's widths), `scripts.txt` (how far each sub- and superscript moved between the two
renders; anything over 0.01 cm is off its letter) and `baseline.txt` (baseline error per text
size); arrows with a too-short last segment print as `CHECKS` in the build log.

| Section | Finds | Usual cause and fix |
|---|---|---|
| W | figure not at its print width | resize the canvas, never the include |
| F | printed text below 6.4 pt (scripts below 4.6 pt) | raise to the vocabulary sizes; a subscript reported as text (e.g. "+1" of t+1) is fine if it is a subscript |
| X | a shape partly inside and partly outside a box | an element leaking out of its module or panel; intended crossings (a marker on a band edge, a curve crossing a shaded band, a glyph straddling a tint) are explained in the report |
| B | marks inside a step badge | move the wire or the label away from the badge |
| O | a later fill covering text | change the drawing order or move the text |
| T | text closer than 1.2 pt to a line, border or other text | move the text or the line |
| A | an arrow whose shaft is too short to read | lengthen it or drop the arrow head |
| C | census of fills, strokes and dash patterns | compare with the vocabulary: an unnamed hex is a tint or mix of a role colour or a colour outside the vocabulary; every dash pattern must be a declared line type |

The audit samples geometry; it does not understand meaning. Every finding is either fixed or
explained in the delivery report.

## 2. Look at the tiles

Open every 600-dpi tile, not only the preview. On the PPT route also open the Liberation Serif
render at the places with sub- and superscripts and right-anchored labels; the author sees that
version in PowerPoint or WPS. Mistakes that two careful readers missed at
preview resolution in the reference figures: a trajectory fan drawn outside its box, a step badge
half hidden by a panel edge, labels at 4.6 pt. For each tile check: clipped or overlapping
glyphs, arrows that end short or overshoot, labels touching lines, uneven gaps in repeated
rows, colours that read the same in greyscale.

## 3. Critique before redesign

Before changing an existing figure, write a numbered critique of the current version. Useful
headings, from earlier redesign rounds:

- Panels speaking different visual languages (clip-art icons next to a chart next to boxes).
- Words doing work a picture could do; list each word and its glyph replacement.
- Empty areas, and where they come from.
- Long or crossing paths, and the element whose position causes them.
- Groups that are not drawn (agents without panels, rows that read as one canvas).
- Shading or line types used with two meanings.
- The key message drawn faintly (thin dashes, light grey) while minor elements are strong.

Keep what works; say so in the critique, so the redesign does not lose it.

## 4. The independent reviewer

Any fresh-context reviewer that did not draw the figure: another agent CLI or a
new subagent. Choose by availability and by the project's rule on what may leave the machine
(unpublished results and figures stay local unless the project allows a given reviewer).

Brief (write it to a file the reviewer can read; ask for a written reply file and a done
marker):

```
Figure: <name>, version <tag>. Print width <W> cm.
Material: preview <path>, tiles <paths>, PDF <path>, rendered paper page <path> (pass 3).
  PPT route, also: the .pptx <path>; the Liberation Serif render <path> with a side-by-side crop of
  every place with sub- or superscripts (paper font above, Liberation below); a grid overlay of the
  preview (ppt/grid_overlay.py: 0.5 cm grid plus the figure's own columns and rows).
Claim: <one sentence>. Devices: <list>. Hero element: <what>.
Facts the figure must match: F1 ... Fn (with section numbers).
Vocabulary: <path to vocab.js or vocab.tex> (roles, glyphs, line types).
Draft caption: <text>.
Audit: <remaining findings and why they are intended>.
Pass <1|2|3> only:
  1 layout - does the eye reach the hero first; reading order; empty areas; alignment;
    deletion test; anything a glyph could replace.
  2 accuracy - every element, arrow direction, label, symbol and number against the facts.
  3 print - on the paper page: type size, line weights, greyscale, caption matches figure.
Answer ACCEPT or a numbered list of items, each with the tile or coordinates.
```

For Stage 3, give the reviewer the two layout drafts with the claim and the deletion test and
ask for a choice with reasons.

Passes 1 and 2 run in Stage 5; pass 3 runs in Stage 6, once the figure is on the compiled page.
Run passes in order; a later pass starts after the earlier one is accepted. Repeat a pass after
substantive changes, at most three rounds per pass; then deliver with the open items listed.
The author's rules (taste-log.md) and the hard rules outrank reviewer requests: decline a
request that would break one and report it. A fork of the drawing agent is not independent.
Record the reviewer's name, the passes and the verdicts for the delivery report.

## 5. Finished

Finished when the audit has no unexplained finding, every tile was checked, the reviewer
accepted all three passes (or a pass reached its three-round cap and its open items are listed
for the author), and the figure sits on the paper page at 100% within the page limit.
