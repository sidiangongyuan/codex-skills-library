# Page patterns

Each pattern names the reference page it follows (Kaiming He, CVPR 2025) and the
helper in `scripts/deck.js` that draws it. `scripts/example_build.js` (Chinese) and
`scripts/example_build_en.js` (English with Chinese takeaways) build one page of the
main kinds. Choose by the page's job, not by variety. Every content page except the
cover, a full-page overview, the roadmap and backup pages ends with its takeaway: a
red note (`note`) on the step where the speaker says the page's point
(house-style.md).

| Pattern | Job | Layout | Reference | Helpers |
|---|---|---|---|---|
| Cover | name the talk and the people | centred bold title, subtitle, original-language title in grey, authors with superscripts, affiliations on separate lines, logos in the bottom corners | p.1 | `cover` |
| Hook scene | make the problem concrete before any term | one bullet under the title, a large scene figure at the left; then, one step each, a red ellipse or underline on the figure with a red note beside it in the right column (the earlier note turns black) | p.2, p.43 | `page`, `bullets`, `fig`, `ring`, `note` |
| Figure with a table or list beside it | name the categories a figure shows | figure at the left, a three-line table or a short list at the right that uses the figure's labels and colours; the sentence defining the term (term in red) comes on the next step | p.20, p.41 | `fig`, `table3`, `text` |
| Result table | show a few published numbers | two bullets and a three-line table (drawn, or the paper's own table from `tex_table.sh`); next step: red underlines under the numbers as they are read out; last step: the red takeaway that turns to the next page | p.41 | `bullets`, `table3` or `fig`, `underline`, `note` |
| Criteria or claims | state conditions or findings | bullets with one bold phrase each, the original-language term in grey, a grey example one level down; generous spacing | p.3, p.35 | `bullets` |
| Full-page overview | show the whole paper or survey in one figure | the figure fills the page, no title; steps fade all regions except one; the notes say what to point at | p.21, p.4 to p.12 | `page({bare:true})`, `fig`, `veil` |
| Roadmap | say in what order the talk goes | the recurring structure drawn as rounded boxes with filled arrows, one question under each box with its section number, flat grey bars for questions that span the structure; if the talk opened with an example, a short grey label at each end in the example's terms ties the chain to it | p.13 | `flowBig`, `text`, `bar` |
| Large figure with labels beside | explain one figure of the paper | figure at the left taking most of the width, the figure's parts listed at the right in bold with the original-language name in grey, a filled grey arrow for an order; the red takeaway below comes on the next step | p.20, p.24 | `fig`, `runs`, `downArrow`, `note` |
| Panel by panel | walk a figure whose panels each carry a step of the argument | the whole figure for one step; then one panel lit per step, the others veiled (edges in white gaps); each step's red note under the figure replaces the note of the step before; the last note is the page's takeaway | p.4 to p.12 | `fig`, `veil`, `note` |
| Two columns compared | contrast two designs or cases | a bold header over each half, the figure across the page; steps: left half (right faded), left red underline and note, right half, right red underline and note with the conclusion | p.26, p.12 | `fig`, `veil`, `underline`, `note` |
| Figure with marks and bullets | point to the part of a figure that matters | figure across the top; next step: red underlines under the named parts and bullets below with bold key phrases | p.34, p.35 | `underline`, `bullets` |
| Two panels, cause and no effect | show that one change matters and another does not | two panels side by side at the same height with a label above each; steps: first panel (second faded), its red underline and note, second panel, its red underline and note with the conclusion | p.41, p.12 | `fig({faded})`, `underline`, `note` |
| Whole figure, then the part | use a part of one of the paper's figures | first use of the figure: one step with the whole figure under the title and one or two sentences on what it covers, then the crop of the part, larger, with its marks. A later page on another part of the same figure may start at the crop, naming the figure and panel in the notes, with a small locator if it helps | none (asked for by users) | `fig`, `locator`, then the pattern of the part |
| Drawn chain | explain a pipeline the paper has no figure for | rounded boxes with runs inside (bold name, grey second line, subscripts), filled arrows between them, boxes not yet discussed faded; red underline under the box being discussed | p.2, p.13 | `node`, `link`, `underline` |
| List of works | survey a family of methods | bold category, black items, grey "[Name, Name]" references; large gaps between groups | p.45 | `bullets({blk:true})` |
| Chart with a note | read a chart or timeline | chart at the left, band labels beside it; next step: a thin red line along the band that matters, a red note level with it, grey finding below | p.40, p.43 | `fig`, `line`, `note` |
| Looking ahead | close the talk | bullets with bold key phrases, sub-items, wide spacing; last step: the talk in one red sentence in the takeaway language; thanks in grey at the bottom | p.46, p.27 | `bullets`, `note` |
| Backup | answer questions after the talk | a title, the paper's table or figure, a source line; notes without a time mark, so the timing leaves it out | none | `page`, `fig` |

## The strip and the roadmap

When the talk follows a structure that the audience saw in the overview figure, draw
that structure once large on the roadmap page and then as a pale strip at the top
right of each later page (`strip`). The current step is black in a thin grey box;
for a page about the whole structure, the whole strip sits in one thin box. The
other steps are 9A9A9A, quiet and still readable when projected. Leave the strip
off the cover, the hook, the overview and the closing page.

The strip takes width from the title: with it, the title box ends 0.25 in before the
strip, and `deck.js` warns when a title will not fit (shorten the title; do not
shrink it). Latin strip labels are sized from their text; pass `stripWidths` to
`createDeck` only to override.

## Steps

`page(title, steps, notes, draw, o)` writes `steps + 1` slides; `draw(slide, step)`
adds what is visible at that step. `o.strip` may be a function of the step. Good
uses: a scene where the problem appears, then the helper; two cases where the second
is faded first; an overview walked region by region; a figure walked panel by
panel; the red marks of a page.

Red comes last. A speaker presents the content first (the figure, the table, the
bullets) and then turns to the point; the red underline, ellipse, note or question
appears on the step where the notes turn to it, so the audience does not read the
punchline before it is said. Put `（下一步）` or `(next)` in the notes right before
that turn. A page whose only content is the red point needs no extra step. Other
steps that only add one small mark should be merged.

A red note stays red only on its own step: `note(s, t, box, step === k)` draws it
red on step k and black after, or replace it when the next step brings its own
note in the same place.

Fading has one rule (values in `deck.js`): a whole figure or panel uses
`fig(..., { faded: true })`, part of a figure uses `veil(s, r, [x0, y0, x1, y1])`
with its edges in white gaps (`pdf_crop.py --gaps`), and text that belongs to it
uses `S.faded` (or `{faded}` on a run or a bullet). See [figures.md](figures.md).
