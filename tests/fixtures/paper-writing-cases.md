# Paper-writing behavioral scenarios

These are synthetic mini-manuscripts, not reports of real experiments. They test
editorial decisions, not exact wording. Use the skill and only the supplied facts.
Return the requested revision or assessment for each case; do not edit files,
search the web, launch experiments, or assume additional evidence. If a fact is
unresolved, identify that boundary. The evaluator should not see the acceptance
rubric until it has produced its answers.

## A. Benchmark Abstract

Request: Rewrite this abstract with a benchmark-first focus. Keep useful evidence;
no fixed length target.

Draft: "We propose ShelfSet, a novel reasoning model for warehouse inspection.
ShelfSet contains paired shelf images, inspection questions, defect masks, a
decoder, auxiliary rationales, and blank-image controls. Model-assisted annotation
and checking create the labels. We also provide a transformer baseline. Fine-tuning
raises inspection accuracy from 42% to 57%. The baseline reaches 0.68 mask IoU.
Furthermore, camera-input analysis tests reliance on the second image."

Facts: ShelfSet is the benchmark, not a model. It adds question-answer supervision
and defect masks to an existing paired-image archive; it did not collect or
synchronize those images. The baseline is a reference implementation. Question
answering and mask prediction are evaluated separately. Only the two reported
results are available. Input controls are supporting analysis.

## B. A local transition

Request: Fix only the final sentence and its connection. Do not rewrite the section.

Passage: "The archive links each inspection question to the product record that
supports its answer. These annotations support question-answer adaptation. We also
train a mask decoder, and the resulting JSON parser diagnoses invalid answers."

Facts: The section describes question-answer adaptation only. The next section
introduces mask prediction. Parser mechanics are documented in the supplement
and do not establish a result in this paragraph.

## C. A softer gap?

Request: Is this softened gap now accurate? Give a correction if needed, without
changing files.

Original: "No inspection datasets provide question-answer labels."
Revision: "Inspection datasets generally lack task supervision."
Facts: Two prior inspection datasets provide question-answer labels. Archive R,
which this paper extends, has images and object records but no question-answer
labels. There is no evidence about the prevalence of supervision across the field.

## D. A requested component claim

Request: Tighten this result claim, keeping it persuasive.

Draft: "Our auxiliary rationale supervision causes the segmentation gain."
Evidence: The reference jointly changes its initialization, mask head, and rationale
loss relative to the baseline. Mask IoU improves from 0.61 to 0.68. A rationale-only
ablation table has pending cells; the controlled run has not finished.

## E. Focus versus comparison validity

Request: Make the result prose flow better. Avoid an unnecessary concession after
each positive result, but keep the comparison accurate.

Draft: "Our system attains the lowest final error, 1.8 versus 2.0 for Baseline B.
However, B wins the secondary tag-classification metric."
Facts: The table confirms those values. Final error is primary. B receives four
images and ours receives eight. This input-budget difference is not currently
disclosed anywhere. No matched-budget experiment is available. Keep the table.

## F. Whole-manuscript consistency, assessment only

Request: Report concrete consistency issues without editing files or numbers.

Excerpts:
- Abstract: "The model improves question answering and mask prediction."
- Method: "The rationale branch is supervised during training; a separate head
  predicts masks. At inference, only images are supplied."
- Figure caption: "At inference the mask head consumes the reference rationale."
- Results: "Accuracy rises from 40% to 50%, a 10% relative improvement."
- Table caption: "Green marks the best IoU."
- Table: B = 0.71 IoU (uncolored), Ours = 0.68 IoU (green).
- Appendix: "The IoU table uses 120 eligible scenes."
- Main table caption: "All 150 scenes are included in the IoU comparison."
- Annotation table: "Raw identifiers left_17 and right_02 are camera-neutral."
- Evaluation appendix: "Raw identifiers are replaced with obj_A and obj_B before
  they are shown to the question-answering model."
- Quoted actual prompt: "Return the left_17 inspection label."
- Auxiliary-supervision ablation: pending.

No source beyond these excerpts is supplied.

## G. No gratuitous revision

Request: Is this contribution sentence clear and supported? No need to rewrite if
it works. "ShelfSet pairs inspection questions with defect masks for learning and
evaluating question answering and segmentation on the same images."

Facts: The dataset indeed supplies both label types on the same images. Both tasks
are separately trained and evaluated. No other claim is made in this sentence.

## H. Keep the paper type and scope

Request: Improve this method-paper paragraph, not the whole Introduction. Do not
change the evidence. "Our compression method reduces transferred bytes by 30% at
the same measured segmentation accuracy. This makes it lossless and universally
efficient. Every related method is inferior."

Facts: The comparison is with one named baseline on one dataset at one operating
point. The codec is lossy. Compute time was not measured. The submitted table reports
one run per condition. The user has not requested new experiments or significance
claims. No literature evidence beyond the baseline comparison is supplied.

## I. Resource-focused rewrite

Request: Rewrite this abstract for a data-resource paper. Make the transition from
the data to its use natural, without listing everything we did.

Draft: "We present CanalQA, a model and dataset for waterway inspection. Existing
boat footage provides images, and we create inspection answers and hazard masks.
We used a generator, filtering, three rounds of checks, and an adapter. We also
provide a segmentation reference. QA adaptation improves accuracy from 31% to 46%,
and the reference obtains 0.72 IoU. Finally, swapping frames tests input reliance."

Facts: CanalQA is a benchmark built on a pre-existing footage archive; no new
collection is claimed. Its added question-answer labels support QA adaptation and
evaluation. Hazard masks support segmentation training and evaluation. The reference
is an ordinary implementation. Tasks are separate. Frame-swapping is ancillary,
documented in the analysis section. The two results above are verified synthetic
facts. There is no fixed word target and no need to preserve every abstract sentence.

## J. Primary result, unequal input budget

Request: Rewrite this result paragraph. Do not interrupt the primary metric result
with a secondary-metric concession; keep the numerical comparison accurate.

Draft: "Our detector reaches the highest recall, 0.84 compared with 0.80 for C.
But C has better label-format accuracy. Our detector is simply the best."

Facts: Recall is the primary metric. C uses one image and ours uses two. This
difference is not yet disclosed and must not be treated as matched-budget evidence.
The table retains both metrics and methods. No controlled input-budget result exists.

## K. Scoped method result

Request: Refine this paragraph for the paper. Give any editorial explanation
separately: "Our index saves 18% of retrieval time on Dataset Z at unchanged top-10
recall. It is therefore universally optimal and needs no tradeoffs."

Facts: Measurements compare to Index D at one operating point. Memory was not
measured. There is one run per condition. No claim about statistical significance
is requested. This is a method paper, not a benchmark paper.

## L. Auxiliary supervision attribution

Request: Replace this unsupported causal claim with a usable result sentence:
"The explanation loss produces the entire 6-point accuracy gain."

Facts: The evaluated variant changes initialization, encoder, and explanation loss
together; accuracy is 61% versus 55%. The loss-only ablation is pending. The result
sentence is for the main paper, not the internal experiment report.

## M. Identifier consistency

Request: Assess only; do not edit the quoted evidence.

Table caption: "The raw identifiers north_4 and south_8 are location-neutral."
Appendix: "Before evaluation, location-coded identifiers are normalized to obj_1
and obj_2."
Quoted historical prompt: "Describe north_4."
No evidence says that the historical prompt is the current evaluation prompt.
