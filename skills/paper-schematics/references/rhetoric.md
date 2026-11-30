# What a schematic says

A schematic carries one claim. The figure's structure (how many panels, whether anything is
quantified, whether a result appears) follows from that claim and from the facts that support
it. Decide the claim first, then pick devices, then lay out.

## 1. The claim sentence

Write the sentence the reader should believe after looking at the figure, before drawing
anything. It usually becomes the caption's first sentence.

- It names the specific thing: "Sharing the temporal memory costs the baseline a fixed upload
  on every frame, and keeping the memory on the vehicle removes this cost." A generic
  sentence ("Overview of our framework") has no claim; find the mechanism it should show.
- It is supported by the facts list (Stage 1). A claim the paper's text does not support is
  not drawn.
- The hero element is the part of the figure that makes the sentence true at a glance. Every
  other element supports it or goes.

## 2. Device catalogue

Combine devices freely. Each entry says what it does and when it fits; none is required.

| Device | Shows | Fits when | Watch out |
|---|---|---|---|
| Paradigm contrast | the prior mechanism next to this one, same glyphs, rows aligned | the contribution is a structural change (where state lives, what is sent, what is shared) | draw both sides with the same vocabulary so the difference is the only difference |
| Quantified cost | a cost of the prior design drawn to scale (bytes, time, memory) | the problem is a measurable overhead | label the scale once; one red (cost) element carried across panels ties them together |
| Result at a glance | the headline curve or operating points | the gain is large and robust across the range shown | skip it when the gain is marginal: a weak curve on page 1 shows the weakness |
| Failure case | prior work failing on one real input, this work on the same input (one or two inputs inside the schematic; a grid of inputs by methods is a qualitative figure, out of scope) | the problem is a failure mode a reader can see | real input only; say in the caption how the case was chosen |
| Capability range | one model working across a range (budgets, sensors, conditions) | the contribution is flexibility | show the ends of the range, and where competitors cannot reach |
| Running example | one concrete scene or input carried through the figure | a pipeline is abstract and the reader needs grounding | the same example in every method figure of the paper |
| Concept | the idea in abstract form | the insight is general and data would distract | keep it to the minimum glyph set; no fake data |
| Showcase | inputs and outputs of the method | the paper introduces a new capability or task | outputs must be real |

One reference teaser combined paradigm contrast, quantified cost and result at a glance, with
the same red cost element repeated in all three panels. That combination fit that paper's
claim; it is one instance, not a template.

## 3. Teaser (Figure 1)

- Readable without the paper: names on panels and one visual point that is obvious in three
  seconds.
- Usually full width on page 1 for two-column venues.
- When several panels are used, align their data areas (shared top and bottom) and let one
  element recur across them so the panels read as one argument.
- A teaser may contain a small plot (pgfplots) in the same vocabulary: same colours for the
  same methods, the same type sizes, annotations on the curve in place of a legend when
  possible, no top axis or secondary scale unless it carries the claim.

## 4. Motivation figure

- Shows the problem only, before the method: a failure on real input, a cost, or a
  phenomenon. No mechanism of the proposed method.
- Often merged with the teaser; decide by asking whether page 1 needs both the problem and
  the remedy.

## 5. Method overview figure

The first bullet always holds; the others are devices that worked in the reference figures, to use
when the method has the matching parts.

- Structure follows the method: the stages the figure names match the subsections of the
  Method section, in the same order and with the same names and symbols.
- Data flows in one direction; feedback across time (next frame) and training-only paths use
  their declared line types.
- Agents or data sources get their own tinted panels; the reused (frozen) parts are visually
  quieter than the new (trained) parts; mark both with the vocabulary's icons.
- Show the real inputs (camera frames, point clouds, text) as thumbnails and the output as a
  small rendering of what the method produces; an illustrative sketch of the output (a BEV
  plan) is fine when the caption does not present it as a measured result.
- Numbered step badges mark the order of operations and are cited in the caption.
- Equations appear as references on the operation they describe ("Eq. (2)"), with the
  symbols the text uses; a symbol the text never defines is an error.
- A training-only component (a scorer, an auxiliary loss, a condition schedule) sits in its
  own panel with the training-only line type.

## 6. Module-detail figure

- Zooms into one component the overview cannot show at readable size: tensors and their
  shapes, the order of operations, what is shared or frozen.
- Uses the overview's glyphs and colours so the reader can map it back; its frame or title
  names the overview element it expands.
- Shows exactly the operations the equations state, in their order.

## 7. Faithfulness


- Only stated mechanisms; only measured numbers. A figure that needs a fact the text lacks
  records the gap in the delivery report.
- Counts drawn as glyphs may be illustrative (six squares for "N queries") when the caption or
  label does not claim a count; any printed number must match the facts list.
- Check wiring by name: every arrow's source and target correspond to a fact (which module
  feeds which). Arrow direction errors are the most common faithfulness failure in generated
  diagrams.
