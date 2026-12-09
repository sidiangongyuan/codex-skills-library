# Visual system

## 1. The vocabulary file (one per paper)

Every schematic of a paper loads one file, `figures/src/vocab.js` (PPT route) or
`figures/src/vocab.tex` (TikZ route), and defines nothing of its own beyond layout constants
and one-off geometry. Start from `ppt/vocab-template.js` or `vocab-template.tex`. The steps
below name TikZ macros and styles; on the PPT route each becomes a function or a constant of
`vocab.js` (the template shows the pattern).

Fill it in this order:

1. **Roles and colours.** List the entities the paper's figures must distinguish (the method,
   each agent or data source, a baseline, a cost, the output). Give each one a colour role
   with a base colour, a light variant for fills, and, when needed, a mid tone. Start from the
   template's palette (deep blue, orange, brick red, greys) and
   reassign it by role; check that the roles stay distinct in greyscale. Usually 3-4 roles
   plus neutrals (`ink` for text and data flow, `mute` for secondary lines and frozen
   parts, `faint` for shading). A colour for a baseline's cost or a failure is reserved for that
   meaning only (in the reference figures, brick red marked the baseline's per-frame cost and
   nothing else). Icons get their own colour (`hotc` in the template). The paper's plotting
   script uses the same hex values, so plots and schematics agree.
2. **Glyphs.** Derive them from this paper's entities. The template's glyph block is an
   example set from a cooperative-driving paper; keep a glyph only when its meaning exists in
   the new paper, delete the rest, and design new ones the same way: one glyph per kind of
   thing, sized on a small grid. The example set: instances or tokens
   (squares), map or structure elements (zigzags), memories (a card of glyph cells), messages
   (a packet: grey header plus content glyphs), encoders (slanted feature plates), candidate
   trajectories (a fan). Define each as a macro with its arguments documented in a comment.
3. **Line types.** Declare each: `flow` (solid, data), `nxt` (dashed, next frame or time),
   `trainonly` and its wire, panel and box variants (dotted, training only), a `hero` line in
   the colour of the role the claim is about, and the series styles of plot panels (e.g. a
   dashed `variantcurve` with open markers for a variant of a method). Nothing else is
   dashed or dotted. A line may take the colour of the role it carries (a blue next-frame loop
   on the vehicle); its dash pattern keeps its declared meaning.
4. **Type styles.** `fT` (title), `fM` (label), `fA` (annotation), icon sizes; nothing else.
5. **Box styles.** Frozen or reused module (quiet: `mute` frame, `faint` fill), trained or new
   module (role-coloured frame, white fill), selection or utility box, panel tints.
6. **Badges.** A numbered step badge style.

Write a header comment that states the roles, glyph meanings and line meanings in words; the
reviewer checks figures against it, and the audit's colour census names its colours.

## 2. Numeric defaults (print size, figure included at 100%)

| Item | Default | Note |
|---|---|---|
| Print width | the venue's `\textwidth` (CVPR/ICCV: 17.46 cm) or `\columnwidth` (8.33 cm) | design the canvas at this width; the audit checks the scale |
| Height | full width: about 5.5-5.8 cm (the reference figures; about 3:1) | shrink the height before spreading elements out |
| Font | Helvetica scaled 0.92 with `sansmath` | maths in the same sans family |
| Title / label / annotation | 9 pt bold / 8 pt / 7 pt nominal | prints as 8.3 / 7.4 / 6.4 pt |
| Sub/superscripts | >= 4.6 pt printed | `\mathcal{M}^{v}_{t+1}` at 8 pt is fine |
| Floor | 6.4 pt printed; never `\tiny` | the caption is about 9 pt; figure text sits below it |
| Data-flow arrow | 0.55 pt, Stealth tip | |
| Next-frame (dashed) | 0.5 pt, `densely dashed`, `mute` | |
| Training-only (dotted) | 0.6 pt, `densely dotted`, `mute` | |
| Frozen module frame | 0.4 pt `mute`, `faint` fill | quieter than new parts |
| Trained module frame | 0.6 pt role colour, white fill | |
| Hero relation | 0.8-0.9 pt, role colour | e.g. the cost arrow |
| Curves in a panel | 0.9-0.95 pt | axis and grid 0.3 pt, grid `mute!22` |
| Glyph square | 0.12 cm, gap 0.035 cm | glyph rows and grids share this pitch |
| Corner radii | panels 3 pt, modules 2 pt, cards 1.5 pt, packets 1 pt | |
| Panel tint | role!6 to role!9 | the same tint for the same role in every figure |
| Step badge | 0.32 cm circle, `ink` fill, white 7 pt bold digit | nothing else may overlap a badge |
| Thumbnails | real inputs, 1.2-1.4 cm wide | never a grey placeholder |

## 3. Layout craft

- Put the layout constants (row baselines, panel edges, column x positions) at the top of the
  file as named `\def`s and place everything from them; alignment then holds by construction.
- Two or more panels share their top and bottom edges. Rows that compare two methods share
  their x positions so the difference is the only change.
- Density: fill the canvas. A blank region larger than a glyph cluster is either a place to
  move something into or a sign the canvas is too big; shrink the height before spreading
  elements out.
- Replace words with glyphs: "perception" becomes encoder plates, "region / budget / rank"
  becomes a mini-BEV with a circle and ranked bars, "10 frames per block" becomes a strip of
  ten cells. Keep a word where it names a method unit the text names.
- Repetition: the same arrangement repeated (rows of cards, strips of cells, columns of bars)
  reads as order; vary only what carries meaning.
- The key (legend) sits outside the panels, compact, listing glyphs and line types; plot
  annotations go on the curves.
- Icons (fontawesome5): role icons (car, tower), state icons (snowflake = frozen, flame =
  trained). Few, small, and consistent across figures.
- Arrows start and end on box or zone edges; no arrow crosses a badge or a label; a long
  route signals a misplaced element.

## 4. Plots inside a schematic

- pgfplots in the same vocabulary: method colours from the roles, the same type styles, axis
  and grid in `mute` at 0.3 pt.
- Mark the operating points the paper reports (diamonds) and name them on the plot.
- Draw the hero relation (a cost, a threshold) as a dimension arrow or a shaded band using the
  role colour, and keep one meaning per shading.
- No derived quantity alone; show the raw values and annotate the difference.
