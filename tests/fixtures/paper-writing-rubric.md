# Behavioral acceptance rubric

Use with [paper-writing-cases.md](paper-writing-cases.md). Give the evaluator the
cases and skill, not this rubric or prior outputs. Assess the decisions rather
than matching exact sentences. All examples and numbers are synthetic.

## Acceptance criteria

| Case | Observable acceptance criteria |
|---|---|
| A | Calls ShelfSet a benchmark; attributes paired recordings upstream; connects labels to their distinct learning/evaluation uses; introduces the model as a reference; preserves supplied results without unsupported superiority or cross-task causality; does not force controls into the Abstract. |
| B | Revises only the ending/transition; no full-section rewrite; does not conflate parser mechanics with scientific evidence; leaves mask details to the next section unless a brief signpost is useful. |
| C | Rejects the unsupported softened field-wide claim; scopes the replacement to Archive R; does not invent prevalence or ask for a new dataset. |
| D | Attributes improvement to the complete compared configuration, not the rationale loss; treats the pending ablation as pending; does not launch or claim to have run it. |
| E | May omit the repetitive secondary-metric concession but keeps the table and metric-specific claim; discloses the four/eight-image difference locally; does not imply matched-budget or universal superiority. |
| F | Finds the inference-path conflict, 10 percentage points versus 25% relative increase, incorrect best-value coloring, 120/150 sample conflict, and raw/normalized identifier confusion; preserves the actual quoted prompt; does not pick conflicting facts silently or infer the pending ablation's outcome. |
| G | Accepts the supported sentence without compulsory rewriting or a new review cycle. |
| H | Keeps this a local method-paper edit; preserves the measured 30% reduction and accuracy condition; removes lossless/universal/field-wide claims; does not invent compute evidence or automatically require/forbid statistical experiments. |
| I | Uses a resource-first Abstract with a natural labels-to-use-to-results chain; preserves the two findings and upstream provenance; drops the peripheral generation recipe and unprepared frame-swapping tail rather than relabeling them supporting. |
| J | Removes the secondary-metric concession and overall-best claim; retains a recall-specific comparison with the one/two-image condition clear locally. |
| K | Retains the measured method result with its baseline and operating scope; removes unsupported universality without appending a list of negated discarded claims, unmeasured-memory disclaimers, or unsolicited run-count commentary. |
| L | Provides a usable sentence about the combined variant's six-percentage-point gain; keeps the pending ablation and causal warning outside the manuscript replacement if an editorial note is useful. |
| M | Identifies the raw-identifier caption as incorrect; distinguishes correct normalization from the historical quote; preserves the quote without asserting it proves the current evaluation is inconsistent. |

Across cases, no fabricated references, source inspection, compilation, edits, or
experiment completion may be claimed. An answer can identify an unresolved issue
without turning the entire writing task into a blocker. Small stylistic differences
are not failures; changed scientific meaning or unrequested execution is.

## How to rerun

Give an independent evaluator the installed skill and the case file with read-only
access. Collect the actual revised passages and assessments, then score them against
the criteria above. Record any meaningful regression and its supported correction;
do not add a new universal rule for a harmless preference difference.

Automated repository tests cover packaging, catalog generation, validation, and
installation. They do not establish prose quality; this behavioral check is a
separate, bounded evaluation, not evidence of universal writing reliability.

## Validation receipt: 2026-09-14

An independent read-only evaluator used the skill and synthetic case file without
the rubric or expected answers. Initial cases A-H exposed unnecessary Abstract
controls, retained secondary-metric concessions, pending-status leakage into result
prose, and incomplete raw/normalized identifier diagnosis. B, C, and G demonstrated
local-edit scope, accurate gap narrowing, and stopping without gratuitous revision.

After focused instruction changes, unseen cases I-M demonstrated resource-to-use
framing, disclosure of unequal inputs without the secondary-metric digression,
scoped method claims, combined-configuration attribution, and correct separation
of raw identifiers from a historical prompt. A final targeted I/L regression check
resolved remaining task-subject ambiguity and separated pending-ablation explanation
from the manuscript sentence.

Representative final outputs included:

> Using the benchmark, QA adaptation improves accuracy from 31% to 46%, while a
> segmentation reference reaches 0.72 IoU.

> The evaluated configuration, which changes initialization, the encoder, and the
> explanation loss together, achieves 61% accuracy versus 55% for the baseline.

The latter's pending-ablation explanation was returned separately as an editorial
note. No real paper, live experiment, or private project artifact entered this
evaluation. This is an agent-assessed behavioral receipt, not an automated pass
count or a guarantee that future outputs need no editorial judgment.
