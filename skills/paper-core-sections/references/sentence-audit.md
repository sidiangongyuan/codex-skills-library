# Sentence audit

Run the five passes on one finished paragraph at a time, in order. Earlier passes decide
what a sentence may say; later passes decide how it says it. Polishing before pass 1 wastes
work, because a claim fix rewrites the sentence again.

All Before/After examples are fictional. Letters such as *a* and *b* stand for values. A
bracketed premise states the fact that makes the After sentence correct; without that fact
the After would be a new claim. The sentence openings under "Moves that work" are quoted
from the named published papers.

## Grading

- **Error:** grammar, wrong correspondence, unsupported or drifted claim, unrecoverable
  number. Fix it (a claim change goes to the author).
- **Awkward:** idiom, collocation, overload, register. Fix it with a better sentence.
- **Preference:** a grammatical and clear alternative exists. Leave it unless the project
  rules decide it; trading one acceptable phrasing for another produces churn.

## Pass 1: claims and sources

**1.1 Number and source.** From the sentence and its explicit context, the reader can
recover each number's method, metric, population, weighting, and source. Abstract values
trace to the body. A table or figure pointer leads to that exact value.
Test: open the cited table or panel and find the value.
- Before: "Table 2 reports these failure rates." [Table 2 holds mean errors.]
- After: "Table 2 reports the mean error for each input condition."

**1.2 Claim level.** The verb matches the support: an experiment, a derivation, a
definition, or verified prior work. Causal words (because, causes, therefore) need such
support.
Test: name the support behind each causal word.
- Before: "Scores correlate weakly with quality, so the shared loss causes the errors."
- After: "Scores correlate weakly with quality. The shared loss is a candidate explanation."

**1.3 Scope words.** All, each, every, most, consistently, only, and first match the counts
in the body.
Test: list the quantifiers and check each against its source.
- Before: "The adapter improves every sample." [The summary shows higher mean accuracy;
  individual samples vary.]
- After: "The adapter improves mean accuracy on the evaluation set."

**1.4 Procedure, set, or item.** Keep apart a procedure (the ranking rule), the set it
produces (the kept proposals), and one item (the top-ranked proposal).
- Before: "We keep the selected proposals fixed." [The same proposals retain their baseline
  scores and tie-breaking rule; selection is recomputed.]
- After: "The proposals retain their baseline scores and tie-breaking rule, which preserves
  their score order."

**1.5 Citations.** Place each citation beside the claim, method, or definition it
supports, so that its coverage is unambiguous. A citation for a whole sentence goes at the
end of that sentence.

## Pass 2: correspondence

**2.1 Referents.** Each it, this, these, which, the two, and both has exactly one possible
antecedent of the right type.
Test: replace each with its noun; the meaning must stay the same.
- Before: "The teacher guides the student through an adapter, which is removed after
  training."
- After: "The adapter passes teacher features to the student and is removed after training."

**2.2 Actor, action, object.** Each predicate joins entities of the right kind: tokens have
positions, predictions have errors, scores rank predictions. Choose active or passive voice
for topic continuity, and name the actor where responsibility matters.
Test: rewrite each clause as actor, action, object and check each type.
- Before: "The token with the highest attention has a lower error." [The prediction at the
  highest-attention token has a lower measured error than the prediction at the
  lowest-attention token.]
- After: "The prediction at the highest-attention token has a lower error than the
  prediction at the lowest-attention token."

**2.3 Parallel items.** Items in a comparison or list are the same kind: input with input,
method with method.
- Before: "We compare the RGB input with the fused feature map." [The experiment compares
  RGB-only and RGB-depth inputs.]
- After: "We compare the RGB-only input with the RGB-depth input."

**2.4 Number pairing.** Each method-metric-value association is unambiguous, through labels,
parallel clauses, or "respectively" with matching order.
Test: expand the sentence into explicit pairs; if a value cannot be paired, rewrite.
- Before: "Model A and Model B raise recall and precision by *a* and *b*." [The source gives
  A an *a*-point recall gain and B a *b*-point precision gain.]
- After: "Model A raises recall by *a* points, and Model B raises precision by *b* points."

**2.5 Terms.** One form per concept across the Abstract, Introduction, figures, and
captions. Define a capitalized label or coined term at its first meaningful use. A name may
sit in an apposition attached to its referent ("additional tokens - that we call
registers -", Registers); naming a different concept in an aside of a sentence about something else hides
the definition. Keep simultaneous unfamiliar terms few; three coined terms in one clause
overload the reader. Hyphenate compound modifiers before a noun ("a well-localized box").
Spell out an abbreviation at its first use in the Abstract and again at its first use in
the body; the two are read independently. This covers metric and concept abbreviations
even when the field knows them well. It leaves out the names of methods, datasets, and
venues, abbreviations that are never written out in the venue (RGB, GPU, 3D), and any
abbreviation that the project rules settle.
- Before: "We evaluate Base with a query-conditioned token routing gate, which we call
  adaptive routing." [Base denotes the original model; adaptive routing denotes the
  query-conditioned gate.]
- After: "We call the original model Base. We evaluate Base with adaptive routing, a gate
  that routes tokens according to the query."

## Pass 3: syntax and load

**3.1 Grammar.** Check subject, finite verb, clause attachment, articles, and possessives,
especially after an edit.
- Before: "The method's improves accuracy on both splits."
- After: "The method improves accuracy on both splits."

**3.2 Joining clauses.** Independent clauses with different subjects need a conjunction that
states a real relation, or separate sentences. Do not chain unrelated statements with
semicolons.
- Before: "The encoder extracts features, the head predicts labels."
- After: "The encoder extracts features, and the head predicts labels."

**3.3 Load.** Give each sentence one center. A comparison may carry its explanation. Split
when a sentence holds two independent claims, or a claim plus a pointer clause plus a
contrast. Two or more of yet, whereas, because, and a non-restrictive which in one sentence
signal overload. Consecutive steps of one operation count as one center ("takes an
instruction, generates a program, and executes it"). Advisors read long multi-claim
sentences as the most common failure.
Test: label the functions in the sentence; independent claims go to separate sentences that
keep a shared topic. A split drops the relation word (whereas, which, because) that joined
the clauses; carry the relation into the new sentence with one of the devices in 4.1.
- Before: "We freeze the encoder, train a probe, obtain higher accuracy, and therefore
  recover the underlying mechanism." [The probe achieves higher accuracy than the reference probe.]
- After: "We train a probe on frozen encoder features. The probe reaches higher accuracy
  than the reference probe."

Splitting has a cost too. A run of short sentences that repeat one subject can become choppy
when their relations are left implicit. Join a definition, a purpose, or a dependent detail
into the sentence it serves (a relative clause, an apposition, a purpose phrase) when the
result keeps one center.
- Before: "We freeze the encoder. The encoder uses architecture B. We then train only the head."
- After: "We freeze the architecture-B encoder and then train only the head."

**3.4 Order inside the sentence.** By default, open with information the reader already has
and end with the new point or number; a leading condition is fine when the inference
depends on it ("If denoisers induce biases, then ..."). Keep long modifiers away from the
subject-verb link when they impede reading.
- Before: "For *a*% of validation samples, which we evaluate at the default threshold, the
  refined output is better." ["Better" means lower error than the original output.]
- After: "At the default threshold, the refined output has a lower error than the original
  output for *a*% of validation samples."

**3.5 Trailing participial clause.** A clause appended with a comma and an -ing verb
(", making ...", ", enabling ...", ", yielding ...") is fine when it states a result or a
means that the text supports. It fails when it restates the sentence's significance or
attaches a new claim without support. Then end the sentence, or express the relation with
because, while, by, or a relative clause when the text supports that relation. In 55 award
papers the median paper ends about 8% of its sentences this way (p90: 25% of an Abstract,
20% of an Introduction).
- Before: "The adapter caches the features, making real-time inference possible." [The
  paper reports no latency.]
- After: "The adapter caches the features."

## Pass 4: the paragraph read through

Items 4.1-4.7 concern how sentences connect; the rest concern the paragraph as a whole.
Test for 4.1-4.7: write down the first few words of each sentence and every connector, in
order. The openings should show where each sentence picks up the previous one, the
connectors should name the relations a reader needs, and no connector should repeat.

Calibration (descriptive, never a target): in fourteen award and oral papers (CVPR, ICCV,
ICLR, NeurIPS, 2023-2025), about 40% of Introduction transitions (range 25-54%) and 28% of
Abstract transitions carried an explicit connector. Contrast and concession were marked
most often; consequence connectors made up about one in nine, and "therefore" appeared three
times across all fourteen Introductions. Every unmarked transition read well because topic
continuity, a colon, a list, or method-then-result order carried it.

**4.1 Links between sentences.** The relation between consecutive sentences must be
recoverable. Four devices carry it: a topic chain (4.2), a back-reference (4.3), structure
(a colon, a list, a parallel frame, method-then-result order), or a connector. Add a
connector where the relation is a contrast, a concession, a consequence drawn from evidence,
a purpose, or a change of topic, and no other device carries it. Leave elaboration after a
colon, list continuations, a result right after its method, and procedure steps unmarked.
A connector only makes a relation explicit that the text already asserts. It never adds a
cause, a generalization, or a contrast the text does not make; if every candidate connector
would add a claim, leave the transition unmarked and let topic continuity carry it.
Test: for each unmarked transition, name the relation from the text alone; if you cannot,
the transition needs a device. For each connector, name its relation and its support.
- Before: "The encoder sees every frame. The decoder reads only the last frame." [The text
  argues that the decoder ignores information the encoder holds.]
- After: "The encoder sees every frame. The decoder, however, reads only the last frame."
- Before: "Likewise, the second model reaches higher recall." [Nothing similar precedes.]
- After: "The second model reaches higher recall."
- Before: "Recall drops at night. This happens because the camera saturates." [The text
  reports saturation rates but tests no effect of saturation on recall.]
- After: "Recall drops at night. Saturated pixels are also more frequent at night."

**4.2 Old before new across sentences.** When a sentence develops the new information that
ended the previous sentence, open with that information or a precise back-reference to it.
A stable paragraph topic, or a short purpose or condition frame (4.4), may come first.
- Before: "Each image is split into patches. The router assigns a learned score to every
  patch."
- After: "Each image is split into patches. Every patch then receives a learned score from
  the router."

**4.3 Back-reference.** When "this" or "it" points to a clause or to a noun more than one
sentence back, add a summary noun ("this mismatch", "these two rates"). A bare pronoun is
fine when its referent is immediate and unique. Vary the devices within a paragraph
(summary noun, repeated keyword, opening frame); keep technical names fixed.
- Before: "Source labels are dense, while target labels cover a few classes. This makes
  transfer hard."
- After: "Source labels are dense, while target labels cover a few classes. This label
  mismatch makes transfer hard."

**4.4 Openers for actions.** Introduce a new action with its purpose, its condition, or the
observation it builds on ("To separate these explanations, we ...", "With the scores fixed,
...", "Based on this observation, ..."). A run of "We therefore + verb" sentences usually
hides these purposes.
- Before: "Accuracy may drop because of blur or because of occlusion. We therefore blur
  unoccluded images."
- After: "Accuracy may drop because of blur or because of occlusion. To separate the two
  causes, we blur unoccluded images."

**4.5 Variety and recurrence.** Within a paragraph, use each connector once, except in a
deliberate parallel frame ("While A ... While B ..."). Across a section, vary connectors of
the same relation, and keep consequence markers (therefore, thus, hence) for the inferences
that matter. Adjacent sentences open with different words unless they continue one topic or
form a parallel frame.
- Before: "The loss is convex; we therefore use gradient descent. The step size is bounded;
  we therefore fix it."
- After: "Because the loss is convex, gradient descent suffices. The step size is bounded, so
  we fix it."

**4.6 Parallel frames.** Express comparable results or operations in comparable frames, so
that the reader compares content and ignores form.
- Before: "Model A reaches *a*% recall on clean images. On blurred images, a recall of *b*%
  is obtained."
- After: "Model A reaches *a*% recall on clean images and *b*% on blurred images."

**4.7 Paragraph shape.** The first sentence states the paragraph's point, its question, or
the setup it needs; the last sentence lands the result, the remaining need, or the
implication. The next paragraph opens from that landing.
Test: read only the first and last sentence of each paragraph in order; the argument should
still be recoverable.
A paragraph carries one belief (the line it has in the paragraph plan). Split it where the
role changes when its belief line needs two independent clauses, or when it holds a setup,
several findings, and a conclusion that each take more than a sentence or two. Typical
cases: a comparison is set up and its observations are reported in one paragraph; a method
paragraph also carries applicability and deployment. After a split, the new paragraph
opens from the landing of the previous one. Award Introductions run to about four
sentences per paragraph (26 sentences in 6 paragraphs at the median); a paragraph of nine
or more sentences is a reason to apply this test, and its length alone is no finding.

**4.8 Redundancy.** Within a paragraph, state each fact once. Do not restate what a term
implies: suppression already removes candidates, and a training-only branch is already
absent at inference. Keep distinct information, such as an unchanged inference cost, and the
path by which a training-only component's effect reaches the deployed model (argument.md,
Mechanism slot); only its removal is implied. The Abstract, Introduction, and contributions
may restate a central claim briefly, each for its own function.
- Before: "The auxiliary branch, used only during training, is removed at inference."
- After: "The auxiliary branch is used only during training."

**4.9 Register.** Prefer literal technical verbs. Colloquial or personified verbs (lags
behind, turns on, asks) read as informal; judge each in context.
- Before: "Accuracy at the strict threshold lags behind." [Compared with the loose
  threshold.]
- After: "Accuracy is lower at the strict threshold than at the loose threshold."

**4.10 Metaphor.** Optional. Use one when it clarifies a specific idea, give the technical
meaning, and follow any project rule on placement. A metaphor that explains a method's name
works best right after the name.
Test: remove the metaphor; the text must still be clear.

**4.11 Vagueness.** Ground an abstract noun (quality, structure, realization, gap, benefit)
where the reader needs it: through a definition, observable behavior, an example, or a
measurement. A comparative or quantitative claim needs an identifiable metric and scope.
- Before: "The compressor improves quality." [The compressor yields a lower mean
  reconstruction error on held-out images than the baseline.]
- After: "The compressor reduces the mean reconstruction error on held-out images relative
  to the baseline."

**4.12 Nominalization and idiom.** Prefer verbs to count nouns built from them
("suppressions", "realizations"). Prefer idiomatic collocations ("depends on" over "is
decided by").

**4.13 Number density.** Choose numbers by explanatory value and readability. Secondary
numbers move to tables, with a pointer.

**4.14 Word sweep.** Search the paragraph for words that add no information or misstate
the claim level (`scripts/check_prose.py` lists candidates for this item and for 2.5, 3.3,
4.3, 4.5, and 4.7, and reports 3.5 as an INFO line when the share is above the corpus
range; it finds candidates and judges none of them):
- fillers: actually, quite, rather, very, really, basically, essentially, a bit;
- intensifiers: highly, extremely, and "significantly" outside a statistical test (readers
  take it as one);
- reflexive hedges: may, can, could where the support is direct. Keep a hedge that matches
  indirect support (1.2); deleting it strengthens the claim;
- contractions: write "do not", "it is".
Some uses are literal ("can" for a capability, "rather than" in a definition); keep those.
- Before: "The refined boxes may be very significantly better localized." [The refined
  boxes have a higher mean IoU on the evaluation set.]
- After: "The refined boxes have a higher mean IoU on the evaluation set."

## Pass 5: before/after meaning

Compare each rewrite with the original sentence, or in Draft mode with the evidence ledger.
Check quantifiers, setting, strength (constrains versus guarantees), comparison, causality,
and invariants (an unchanged architecture versus unchanged weights). A smoother sentence can
carry a different meaning. Restore each unintended difference, or raise it as an author
decision with its evidence.

## Recurring traps

- A patch edit that splices two clauses and leaves a broken construction.
- Smoothing that adds a setting, a cause, or a universal quantifier.
- A table pointer that drifts away from the number it supports.
- A decision (term, metaphor placement) reverted in a later session because nobody recorded
  it.
- An advisor's mark fixed in one sentence while the same pattern stays elsewhere.
- A sentence the author or advisor has to ask about ("does this compare A with B?") has
  failed, whatever its grammar.
- A long sentence split for load whose relation word disappeared with the split.
- A connector added for flow that asserts a cause or generality the text never made.
- One connector, often "therefore", carrying most of the links in a section.
- A signal pushed to zero. Removing every connector gives choppy prose, merging every short
  sentence produces trailing clauses, and deleting every hedge strengthens claims. Fix the
  sentence that fails a pass, and leave a count alone.
- A turn left unmarked: a premise followed directly by an open question, a remedy, or a
  condition that changes direction (an assumption, then "How much ...?"; a problem, then
  "This would matter little if ..."). Name the step: "Yet this assumption has rarely been
  tested", "The cost of this X depends on ...".
- Consecutive statistics over different units or populations (per item, per pair, per
  group) joined by a contrast, with the new population unnamed.

## Moves that work

Sentence openings from award-winning papers whose value comes from a recoverable logical
relation:

- Direct framing: "We consider the problem of ..." (VGGT).
- Concrete back-reference: "This same observed motion ..." (Generative Image Dynamics).
- Goal followed by operation: "To study these inductive biases, ..." (Generalization in
  diffusion models, ICLR 2024).
- Explanation followed by test: "In order to test this hypothesis, ..." (Registers).
- Marked intuition with its condition: "Intuitively, if ..." (Privacy Auditing).
- Summary noun picking up the last sentence: "These smooth feature maps ..." (Registers).
- Basis for the next step: "Based on the above observation, ..." (LATR, ICCV 2023 oral).
- Perspective frame: "From a game theory perspective, ..." (GameFormer, ICCV 2023 oral).
- Announced procedure: "Our auditing procedure operates as follows." (Privacy Auditing).
