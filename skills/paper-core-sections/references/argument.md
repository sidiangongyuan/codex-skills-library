# Argument layer

## What every good front matter does

A reading of ten award-winning papers (CVPR, ICCV, ICLR, NeurIPS, 2023-2025) found seven
different organizations and three constants. Every paper:

1. states what it studies;
2. names something identifiably new;
3. shows a support path for it (experiments, demonstrations, diagnostics, proofs, or the
   use of a resource), with each claim traceable to that support.

Treat these three as requirements. A second, larger corpus (55 award papers with every
front-matter sentence labelled by function) adds the elements that all or nearly all award
Introductions contain: credit to specific prior work, a gap with its reason, the method, and
the results. [structure.md](structure.md) lists them with their tiers, and the structure
check there is part of every argument map. The remaining items in this file are diagnostic
aids: the background length, the order of insight and method, the form of the contributions,
and the role of Figure 1 vary with the argument.

## Organization shapes

Pick the shape that matches how the contribution is established. Examples are public papers.

| Shape | Movement | Example |
|---|---|---|
| Design space narrowed | Existing designs, the limitation of each, the chosen design | UniAD (CVPR 2023) |
| Concrete task first | A user task or demonstration, the operation it needs, then nearby methods | VisProg (CVPR 2023) |
| User or feasibility question | "Can we ...?", the obstacle, the design that answers it | ControlNet (ICCV 2023), VGGT (CVPR 2025) |
| Phenomenon to representation | An observed regularity, the supervision it offers, a representation, applications | Generative Image Dynamics (CVPR 2024) |
| Anomaly-driven diagnosis | Observation, hypothesis, test, intervention | Vision Transformers Need Registers (ICLR 2024) |
| Explanation and discriminating test | A claimed phenomenon, an alternative explanation, tests that separate them | Are Emergent Abilities a Mirage? (NeurIPS 2023) |
| Resource chain or formal problem | A missing resource or a formal question, its construction or proof, its use | Rich Human Feedback (CVPR 2024), Privacy Auditing with One Training Run (NeurIPS 2023) |

Whatever the shape, the constraints in core-workflow.md still apply; in particular, never present an
untaken alternative as an equally valid route.

## Six slots

These are the information the reader must get. They are not six paragraphs: merge or
reorder them as the argument needs. Adapt them to the paper type and mark a slot that does
not apply as inapplicable.

| Slot | The reader can answer | Warning sign |
|---|---|---|
| Task and boundary | What exactly is studied: inputs, outputs, conditions, and why it matters | Generic importance ("X is crucial for autonomous driving") that never reaches the paper's question |
| Closest approaches | How the nearest methods handle the problem and what they already solve | A chronological citation list; a claim that a whole field lacks something |
| Gap | Which concrete question or capability remains open, under which condition, and with what consequence (for a method paper, often an assumption that fails); supported by a citation or the paper's own observation | "Limited performance", "lacks robustness"; a gap the method does not address |
| Insight | Which understanding of the difficulty turns the gap into a design principle | A jump from "a challenge exists" to "we propose three modules" |
| Mechanism | The input, central operation, and output; a name when one helps; unchanged components when they distinguish the claim. For a component that acts only during training or only through other parameters (an auxiliary loss, distillation, a training-only head): which parameters it updates, how they shape the deployed output, and which of the resulting output changes the evidence supports | A name or acronym without an operation; one paragraph per module; a training-only component whose effect at inference the reader must guess |
| Evidence and contributions | Which support backs which claim, and over what scope | "State of the art", "extensive experiments", dataset inventories |

Two checks for the Task and boundary slot:
- Opening test: the first sentence names this paper's setting. A sentence that could open
  most papers in the field goes.
- Background budget: keep a background sentence only when the gap, the insight, or the
  mechanism needs it. Move the rest (benchmark lists, the history of a design choice) to
  Related Work.

Claims rest on experiments, proofs, derivations, definitions, or verified prior work, as
the claim requires. An explanation without support stays a hypothesis or a design
motivation.

## Paper types

- **Method:** gap, insight, mechanism, evidence. The mechanism answers the stated gap.
- **Theory:** setting, the open question, the result (theorem or bound), what it explains
  or enables, and the assumptions it needs.
- **Analysis or diagnostic:** question, measurement, finding, implication. No new model is
  required.
- **Benchmark or dataset:** missing capability, the resource (which supervision,
  organization, or evaluation it adds), how it is used, what the use reveals.
- **System:** requirement, design and interfaces, end-to-end evidence.
- **Hybrid:** one coherent research question; each distinct contribution (for example a
  dataset and a model) with its own evidence, and a sentence on how they connect.

## Evidence types

Record for each claim the support it actually has, with its assumptions and scope. Types
include observation on a stated population, diagnostic or oracle headroom, deployable gain
under a matched setting, mechanism (an intervention that isolates the cause),
generalization to held-out data or settings, formal results, and resource validation. Labels
may overlap. An end-metric gain alone does not establish a mechanism, and a smoothing edit
must not strengthen a claim beyond its support.

The evidence level is a ceiling for the wording:

| Support | Strongest wording it allows |
|---|---|
| Proof or derivation | we prove, it follows that |
| Consistent results across benchmarks or settings | we show, X exceeds Y on A, B, and C |
| Controlled experiment or ablation | removing X lowers Y by Z, we find that |
| One setting, or a correlation | we observe, this indicates |
| Explanation that was not tested | a candidate explanation |

Choose the verb from the specific proposition and its support. A narrower accurate claim is
always available below the ceiling. Causal wording needs support for the causal relation
itself, and a measured gain alone does not supply it. Moving a claim up or down a rung
changes its strength, so it is an author decision. A design rationale ("we add this term
so that ...") states the authors' intent and needs no hedge; a statement that the design
causes a measured gain is an empirical claim and takes its rung.

Give every number a role: headline (the few results that carry the main claim, plus a scale
number when it defines the work), supporting (the Introduction's evidence paragraph), or
table-only (ablation values, secondary metrics). Which numbers appear in the front matter
is an author decision (item 5 below).

## Author decisions

These are the interview items. Settle everything else from the materials.

1. The problem in one sentence, and the reader it is for.
2. The gap: the closest methods, what they solve, the condition under which a gap remains,
   and its consequence.
3. The insight.
4. The contributions: what is new (finding, method, resource, analysis) and the support for
   each.
5. The headline numbers, each with a source, chosen by explanatory value.
6. Where the main "why not X" alternative goes: background, a comparison the paper runs, or
   future work.
7. Where the closest work and its checkable difference are stated: the Introduction or
   Related Work (structure.md, element 7).

## Paragraph plan

Write one belief line per paragraph and check:

- each line follows from the previous one;
- the structure check passes on the plan (structure.md, section 2), including the claim
  index: each claim has one home paragraph;
- each difficulty the Introduction raises is answered later and supported, without
  inventing one difficulty per module;
- paragraphs follow logical dependence. An observation, hypothesis, and test sequence is
  fine when it establishes the contribution; incidental project history (failed attempts,
  the order in which runs happened) stays out;
- a research question earns its place when the paper answers it; a rhetorical question that
  the text never tests is noise;
- a paragraph that reports a measurement opens with the question or claim it serves and
  gives the procedure only the detail needed to read the number.

## Contributions

- Each item names a finding, artifact, or measured benefit with its scope. Scope words
  (all, most, held-out) match the body exactly.
- A finding item states the finding. Bookkeeping such as which datasets or backbones were
  used belongs in the evidence paragraph, unless the resource itself is the contribution.
- Count distinct scientific claims or reusable artifacts. Outcomes of one method may be
  separate items when their settings and evidence differ; merge repeated descriptions of the
  same outcome, and never split one method into names for its components.
- A list and prose both work; choose by readability.
- Keep each item to about two lines in a two-column layout. The Introduction has already
  argued it: name the finding, artifact, or outcome with its scope, and its cause when that
  makes it a finding; do not re-derive it.
- Group evidence by the claim it supports (for example effectiveness and generalization)
  and leave the list of experiments to the evidence paragraph.
- Vague items fail: "we study X", "extensive experiments".

## Abstract

Make the contribution, scope, central idea, and supporting evidence identifiable when the
Abstract is read alone. Allocate sentences and order by explanatory need.
- Tag each sentence with its role (setting, gap, idea, mechanism, evidence, implication).
  Merge sentences that repeat the same information and cut a sentence with no role. A role
  may span sentences that carry distinct facts.
- Evidence covers the few claims a reader must remember, often effectiveness and scope.
  Which numbers appear, accuracy gains included, is an author decision (Author decisions,
  item 5) that follows the field's convention; choose them by explanatory value. Among the
  ten award papers above, none reported an accuracy gain in the Abstract and several
  reported runtime or scale; that sample sets no default for other papers.
- State a finding before the measurement that supports it. Keep the conditions needed to
  interpret that measurement, and leave the remaining procedure to the body. When the
  finding is the point, as in a method paper that rests on a measured gap, a procedure
  sentence that precedes its finding in the Abstract is graded awkward: lead with the
  finding and attach the condition as a phrase ("at the same input positions, ...").
- In such a paper, state the gap as a claim that a reader can quote ("X leaves Y unused").
  A gap that is phrased as an open dependency ("whether X holds depends on Y") and is
  answered only after a procedure is weak.
- These two items do not apply where the question, the study, or the test is itself the
  contribution: a scaling study, a re-examination, a feasibility question, or a
  discriminating test opens with its question and its test by design (structure.md,
  section 4).
  - Before: "To test robustness, we evaluate the model on night images. Its error is *a*%
    higher than on day images."
  - After: "The model is less accurate at night: its error on night images is *a*% higher
    than on day images."
- Name the mechanism with the field's searchable terms.
- Compare the role sequence with the typical arc of the paper type (structure.md, section
  4) and report the difference; an arc that the argument explains stays.

Every value
traces to the body, and terms and scope match the Introduction. Compare the headline claims
of the Abstract and the Introduction: when one states a headline result with a number or a
scope word and the other states the same result without it, list the difference as an
author decision (item 5 above) with both versions, even when each is supportable.
Supporting numbers and settings that belong only to the Introduction's evidence paragraph
are no difference. If the venue registers
abstracts before the deadline, the registered text uses the evidence available then;
synchronize the final version.

## Figures in the front matter

Choose each figure's role explicitly: motivation, mechanism, resource, example, or result.
State what it depicts and how it was selected or aggregated when ambiguity could affect
interpretation, for example whether a panel is an illustrative case or a population
statistic. Cite it at the claim it supports. A quantitative panel uses the population and
weighting of the statistic the text cites.
