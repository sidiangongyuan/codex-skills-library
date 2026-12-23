# Figure plan and captions

This file covers which figures the paper needs and what their captions say. Drawing,
layout, and visual style belong to the project's figure tools.

Adapted from figures.md of bestpaper-writing (CC BY 4.0, see NOTICE.md); statistics from
the figures of 44 of its 55 award papers (26 two-column CVPR/ICCV papers, 18 one-column
NeurIPS papers).

## 1. What the corpus shows

| Observation | Two-column | One-column |
|---|---|---|
| Figures in the main paper | median 7 (p10-p90: 3-9), 21 papers counted | median 5 (3-6), 13 papers counted |
| Tables in the main paper | median 3 (0-5), 21 papers | median 0 (0-2), 13 papers |
| Figure 1 on page 1 | 21 of 26 | 1 of 18; on page 2 in 13 of 18 |
| Figure 1 at full width | 16 of 26 | 17 of 18 |
| Method overview figure | 15 of 26; it is Figure 2 in 6 of these 15 | 6 of 18; Figure 2 in 3 of these 6 |
| Caption length (words) | median 42 over 187 captions; Figure 1 median 65.5 | median 46.5 over 122 captions; Figure 1 median 66 |
| First caption sentence (words) | median 7 | median 10 |
| Caption opens with a bold title | 48% | 30% |

These are reported as context and set no quota.

## 2. Figure plan

Plan the figures from the evidence map (experiments.md, rule 1). One row per figure:

```text
| Fig | Place | Claim it carries | Type | Panels | Material needed | Status |
```

- Every figure carries one claim. A figure that carries none is a candidate for the
  supplement. A main empirical claim usually has a figure or a table; a claim with other
  support (a proof, an implementation fact, a release record) needs neither.
- Write the claim as the caption's first sentence before the figure is drawn.
- Material needed is concrete: which scenes, baselines, metric, axis, and population.
- Schematics show only mechanisms the authors have stated. Anything that shows results
  (images, curves, numbers) uses measured data; until the data exists the figure is a
  planned placeholder. Never fabricate figure content.

## 3. Figure 1 by route

| Type | Shows | Corpus (two-col / one-col) | Fits |
|---|---|---|---|
| showcase | inputs and outputs, what the method can do | 9 / 2 | capability-gap, trend, L8 |
| contrast-schematic | the prior mechanism next to this one | 6 / 2 | cost, insight |
| diagnosis or contrast-results | prior work failing on a real input, this work on the same input, the failure mechanism | 2 / 0 | failure |
| concept | the idea or phenomenon, abstracted | 3 / 5 | L5, L6, insight |
| plot | the headline result or motivating phenomenon as a chart | 2 / 7 | L3, L4 |
| system | task, model, and data in two or three panels | 2 / 2 | L7 |
| resource | the dataset with its scale | 2 / 0 | L7 |

Figure 1 is understandable without the paper: names on the panels, one visual contrast.
Cite it in the Introduction at the claim it supports (29 of 55 papers do).

## 4. Method overview and result figures

- Overview: data flows in one direction; boxes carry the names of the method units and the
  symbols of the equations; the new component is visually distinct from reused parts;
  training-only parts are marked as such. A symbol in the figure that the text never
  defines is an error.
- Qualitative comparison: rows are inputs, columns are methods, same crop and view for every
  method; the caption says how the inputs were chosen.
- Plots: one colour per method across the paper; axis labels with units.
- Ablation or analysis figure: one question per figure; the caption states the answer.

## 5. Captions

- The first sentence states the takeaway ("Decoding on demand."); "Results on dataset X"
  describes and explains nothing. Then say what each panel shows, then how to read it
  (colours, symbols, insets).
- Name sub-panels with (a), (b) or left and right.
- State whether a panel is an illustrative case or a population statistic, and how a case
  was selected. A quantitative panel uses the population and weighting of the statistic the
  text cites (argument.md, Figures in the front matter).
- Keep the caption's terms, symbols, and method names identical to the text.
- A bold title or none: either works; be consistent across the paper.
- Two failure tests replace a length rule: a reader cannot identify the panels and
  encodings from the caption alone, or the caption repeats the result paragraph. The corpus
  medians above are context.
- Captions go through the sentence audit like any paragraph, in particular passes 1 and 2.

## 6. Checklist

- [ ] Each figure has one claim; each main empirical claim has a figure, a table, or other
      named support.
- [ ] Figure 1 matches the route and is cited at its claim.
- [ ] Captions open with the takeaway and name panels, colours, and case selection.
- [ ] Symbols, names, and numbers in figures match the text and the tables.
- [ ] No fabricated content.
