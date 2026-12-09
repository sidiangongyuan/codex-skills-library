# Taste log

Read this before every figure. Two lists, kept apart:

- **The author's rules**: entries the learning loop appends when the author corrects or praises a
  figure. Each entry starts with the author's own words, verbatim, with the date and the figure,
  then the rule derived from it. Never rewrite an entry; add a newer one if the author changes
  their mind.
- **Worked here**: lessons that came from a reviewer or from the drawing work. Useful, but they
  are not the author's rules and the author's rules override them.

## Seed rules (the house style this skill starts from)

These rules come from the reference figures the skill was distilled from; the author's own
entries below take precedence.

1. Tidy, repeated, dense; little text; let the picture speak. Align by construction, repeat
   arrangements, fill the canvas, and replace words with glyphs.
2. Compact and close-packed; a glyph wherever a glyph can say it; symbols and text in
   moderation; iterate with an independent reviewer until the figure reaches top-venue level.
3. Check at 600 dpi tile by tile plus the mechanical audit on every version; printed text
   >= 6.4 pt, no `\tiny`. (A trajectory fan outside its box, a half-hidden step badge and 4.6 pt
   labels once passed two reviewers who only looked at a 220-dpi overview.)
4. No structural template: panel count, quantification and result panels follow from the
   paper's claim. A teaser need not have three panels, need not quantify, and need not show
   results.
5. Any fresh-context reviewer; no plan checkpoint with the author; deliver the finished figure
   with its evidence.
6. Deliver after the planned review, and end the delivery with a reminder that another review
   round is available, naming what it would target; the author decides whether to run it.
7. Plots inside schematics look professional, with no clutter or self-important labels; never
   plot a derived quantity (a gain) alone: show the raw values and mark the difference.
8. Reviewer-facing terms only; no internal task or stage names in any figure.
9. When the author asks to see the current design, deliver the first version as soon as it
   builds and passes the mechanical audit, with a short walkthrough; layout drafts and reviewer
   rounds come afterwards, and only if the author asks for them.
10. The last straight segment of every arrow, after any turn, is clearly longer than its head
    (at least 0.3 cm). Text and maths in Times unless the author asks otherwise. Compact without
    crowding: leave breathing room around modules and labels and accept a taller canvas. No
    numbered step badges; the caption names the parts.
11. Choose each element's form from what it is (a spatial map as a map, an operator as an
    operator glyph, bars only for a short list of numbers) and record the choice in the contract
    comment. Fewer, larger elements drawn with finer detail. Accepting reviewer passes do not
    settle text amount, representation or finish.
12. The test for every overview: a reader who sees only the figure can tell roughly how the
    method works. One main reading path, few steps, one idea per step; titles carry names;
    inside the panels, symbols plus short plain labels (two to four words) next to the glyphs
    they explain; long sentences go to the caption.
13. A teaser needs one large, vivid element a reader wants to look at: real data drawn big and
    in saturated role colours. Do not repeat a picture that carries no new information.
14. Showcase frames are picked for the clearest contrast (the baseline visibly fails, the method
    is sharp and easy to recognise): rank candidates with per-frame scores, confirm by eye, and
    name the true source and time of every frame in the caption.
15. A figure names each node or setting with the same detail as the paper's tables; when the
    words do not fit, use a compact notation the paper or a cited source defines and give its
    key in the caption.
16. No implementation details (layer counts, code-level settings) in an overview. Tokens with
    different meanings differ in colour or shape, each channel with one job, and the key explains
    both. Draw cameras as a small camera icon, the same in every figure. When the author asks
    for PowerPoint, deliver an editable slide of native shapes, checked at print size.
17. Show the idea at a glance: one hero picture, one reading path, no generic "AI diagram" look
    (no label on every element, no box around every word, no decorative icons or textures).
    Count the words before review; explanations go to the caption.
18. An accepted figure can still get a full optimization round, up to a redraw. Draw the model
    structure tidy, dense and regular on one grid of rows and columns. Check every version for
    aesthetics, readability, logic, a complete key, and the correctness of every arrow and
    connection.

## The author's rules

(Appended by the learning loop.)

## Worked here (from reviewers and drawing work; not the author's words)

- Tinted panels per agent, glyphs in place of labelled boxes, packet glyphs for messages,
  numbered step badges cited in the caption, key outside the panels.
- One element recurring across the panels of a teaser ties them into one argument.
- In the schematic parts, dashed only for "next frame"; capacity lines and region circles solid.
  Plot panels declare their own series styles (a dashed variant curve).
- Paint step badges last; nothing may overlap a badge.
- A second curve for a variant of the same method: lighter tint of the same role colour,
  dashed, open markers of a different shape; move labels so the two end points stay readable.
- A full-width caption that grows by one line can push the paper's last line to the next page;
  tighten the caption before anything else.
- When one operator produces two outputs with different targets, draw the two targets with
  different glyphs (a line lattice and a dot lattice); identical glyphs read as one output split
  in two.
- A bank that stores whole vectors per source: draw it as single-colour groups; mixed colours
  per bar mean channel-wise mixing.
- Mirroring two source lanes about the midline (direct rows outside) lets each side branch leave
  its row without crossing other wires.
- Times prints wider than Helvetica: re-measure label widths after a font switch before placing
  text near frames.
- In a long document, a caption that grows by part of a line can move later floats and add a
  page; test a caption change in a scratch copy of the paper and keep its old line count.
- Before changing a vocabulary glyph, re-read this list: a redraw once brought back a glyph
  variant that review had already rejected.
- A role icon on a data wire reads as a transmitter; mark a frame origin with a dot and put the
  role icon in the corner of the sketch.
- Print a pose label once on a wire, where the receiver takes it; two copies on one wire read as
  two warps.
- A heading range drawn as a short thin dotted arc reads as noise at print size; a light wedge of
  the role colour with a dotted outer arc reads as a range.
- Two training panels can mirror each other (frames on the main row, a framed label map on the
  bottom row with a dotted wire to the loss); the mirror fills an empty strip with a real input.
- Reviewer agents outside the drawing agent's sandbox cannot read its scratch folder: copy the
  600-dpi tiles into the repository before sending the brief.
- A shared macro that places a label at a fixed height under a module collapses its arrow when
  one module is taller; give the macro an optional height.
- An arrow with rounded corners loses length at the turn; the 0.3 cm rule applies to the
  straight part after the corner.
- A join bar means "merged"; an operation that replaces one input with the other draws no join,
  and the kept input can change colour where it becomes the result.
- Before accepting a reviewer's colour change on a recurring object, check where the running
  example says that object came from; received content keeps the receiver's colour.
- A multi-channel map reads as one when two thin sheets step out behind it; use the device on
  every multi-channel map and scale the step with the width: max(0.045 cm, 5 % of the width).
- Draw every directional glyph of one field at the field's angle; glyphs at two angles hide the
  alignment the field shows.
- Show a turned field on a fixed lattice at full size and crop it to the lattice; shrinking the
  turned outline suggests a scaling the method does not do.
- Soft blobs in TikZ: a radial pgf fading (`\pgfdeclarefading` from a radial shading, then
  `path fading=..., fit fading=true` on an ellipse) prints smoothly at any size.
- Shapes inside a clip still report their full bounding box to the audit; pre-clip polygons in
  the source so that the remaining findings are real.
- In the key, draw shape entries in ink when their colour in the figure names a source; draw a
  tint entry in its role colours, since a grey swatch matches anything else that is grey.
- A footprint drawn as tinted cells or a tinted region replaces a separate mask glyph. Once it
  has a visible edge, every blob of that source sits fully inside it; check blob centres plus
  radius against the footprint before review.
- A map drawn after a turned tile shows its footprint in the same turned pose; a mirrored copy
  (`yscale=-1` on its scope) gives the opposite turn for a second panel.
- When a training panel repeats modules of the inference part, repeat their short step labels;
  a cold reader does not look back to name a tile or a box.
- An arrow that carries something away from a glyph starts on the glyph's outline; a tail that
  floats away breaks the trace.
- Two glyph types that alternate over the cells of a grid read as two kinds of cell; say in the
  key when one cell holds both.
- Give every small label style one fixed `text height` and `text depth` (5.3 pt and 1.7 pt at
  7.5 pt), so labels with and without descenders share a baseline.
- Brief the reviewer to write a cold read from the images alone before it opens the source, the
  facts or the caption; its low-confidence items name the labels the figure still lacks.
- Record where an illustrative output image came from (frame, sensor, prediction folder, model
  date) in the caption's source note when the image is made.
- Two tiles that a sign compares (before/after, train/deploy) need one named landmark in every
  tile.
- A gain printed above a bar needs its reference on the bar: a white hairline at the baseline's
  value shows that the part above it is the gain. Print the gain directly above its own bar.
- A bar for the best method of a family says "best" in the legend; a family name that could
  include another bar's family gets a narrower name, the same in the row title and the legend.
- A legend beside bars can be right-aligned with its swatches at the right edge; keep a legend
  row off the baseline of a number label to its left, or the two read as one phrase.
- A faded point-cloud backdrop: dots of about 0.13 pt print radius, ground returns at a tenth of
  the weight, alpha capped near 0.6; labels on it need a white backing.
- A real scene in an oblique parallel view (screen y = ground y sin(e) + height cos(e), e about
  40 deg) keeps one scale everywhere, so cards and to-scale boxes still work; heights above a
  ground surface fitted to the points keep boxes on the ground.
- Two scans of one frame in two role colours (ground light, objects darker) look far richer than
  one faded scan.
- A scene that mixes training-time and deployment-time things needs the phase on every tag and a
  key that says whose points each colour shows.
- Two arrows from one point read as a chevron; a dot at their common origin makes them axes.
- When several instances of a glyph appear and one is the example another panel shows, give the
  others a thinner stroke and put the tag beside the example.
- A dagger on an axis label is explained by a footnote line under the axis; in the legend it
  reads as a series.
- Two tags whose last lines share a baseline 2 mm apart read as one phrase; give each tag its own
  corner.
- Real objects cast a soft shadow (footprint shifted sideways, about 13 % ink) and inserted
  virtual objects cast none: a cheap depth cue that also separates real from virtual.
- A ring too small to hold its radius label: draw the radius as a dimension line under the ring;
  the ring stays free of strokes.
- A glyph that appears in only one row of a row-aligned teaser keeps a short role label placed
  clear of every stroke; without it, a cold read lists the glyph as low-confidence.
- Before a frame goes into a showcase, read what the paper says about that sequence; when the
  text reports a weakness there, the caption describes only the frames shown. The showcase rule
  covers frame strips inside schematics too.
- A strip of method frames over time must show the camera moving: compare each frame with the
  ground truth at the same time; frames that repeat one place mean a stalled camera.
- Use one phrasing for the method's operation in every caption and test it on a fresh reader; a
  threshold phrase can parse two ways, so name the condition and the result separately.
- A panel with more columns than the panels above it stays one continuous strip of the same
  outer width; sharing the upper panel's gutter splits it into two.
- A narrow bar group cannot carry a table header's words; label each node with the cited
  benchmark's notation, map every symbol to the table's words in the caption, and measure label
  widths in the built PDF before choosing.
- A set that two parts both read: every entry drops a comb tooth onto one bus, one stem leaves the
  bus in the gap between the entry groups, and one junction splits it with equal arms into the
  readers; the set's label is printed once, on the stem.
- Name a key entry by its role; a key entry that adds a condition of the method becomes the
  definition for a cold reader.
- A running example that shows the same objects in two places needs equal counts there; put the
  extra object where the panel has empty space.
- An equation reference ("Eq. (6)") inside a figure means nothing to a reader who sees only the
  figure; the caption carries it.
- When shapes encode kinds of token in the schematic parts, the series of a plot panel use one
  marker shape; colour and direct labels tell them apart.
- Colour the symbols of a formula drawn in the figure like the labels of the glyphs they name;
  the formula then visibly applies to those glyphs only.
- In a row of group labels, label every group, the newest one included.
- When a key entry pairs two glyphs, leave between them at least three times the gap between the
  cells inside a glyph (about 1.5 mm at print size).
- Grey secondary text on a tinted panel: RGB 100-110 (about 5:1 contrast); RGB 140 prints faint.
  Grey lines may stay lighter than grey text.
- An arrow that points at a glyph ends at least 1.5 mm short of the glyph's outline, computed
  from the outline.
- Panels side by side end their contents on one bottom line; elements stacked in one panel share
  their edges; a plot axis ends at its top tick, with ticks at round steps that cover the data.
- The PowerPoint toolchain lessons (scripts as their own text boxes, the Liberation Serif check
  and the anchoring around scripts, text-box slack, rare math glyphs as shapes, arrowheads as
  grouped triangles, zero insets and groups, arrow ends from the glyph's outline) are in
  references/ppt.md, Section 4.
