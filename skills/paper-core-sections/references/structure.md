# Structure check

What 55 award papers (CVPR, ICCV, NeurIPS best papers, runners-up, and award candidates,
2021-2025) contain in their titles, Abstracts, and Introductions, and where. Every sentence
of these front matters was labelled with its function. The counts describe award papers; they
do not explain the awards.

This file decides structure. Claim strength is decided by the evidence ledger
(argument.md), and sentence form by the sentence audit. The numbers in section 6 are
reported and never used as targets.

Adapted from routing.md, introduction.md, abstract.md, and corpus-profile.md of
bestpaper-writing (CC BY 4.0, see NOTICE.md). Machine-readable counts:
`third_party/bestpaper-writing/references/corpus/corpus_stats.json`.

## 1. Paper type and motivation

Paper type (the first "yes" wins):

| Type | Main deliverable | Corpus |
|---|---|---|
| L6 theory | a theorem or bound | 4 |
| L7 resource | a dataset, benchmark, or platform | 5 |
| L8 measurement | a new sensor, optics, or physical measurement | 5 |
| L4 re-examination | a test of a popular claim | 3 |
| L5 mechanism | an explanation of a known phenomenon | 5 |
| L3 scaling | a systematic sweep that yields an empirical regularity or recipe | 4 |
| L2 capability | something that was impossible before | 6 |
| L1 method | an existing task done better | 23 |

Motivation type for L1 and L2 papers. Pick the one that explains why the method exists; a
second one may fill a later paragraph.

| Type | Choose when | Test question |
|---|---|---|
| failure | a strong method breaks under a specific, reproducible condition | Can a figure show the baseline failing? |
| cost | existing methods work but are too slow, expensive, or complex | Can the removed cost be quantified? |
| capability-gap | existing models cannot do the task at all | Is there no reasonable baseline for the full task? |
| insight | one observation makes a complex pipeline unnecessary | Is there one sentence of math or observation from which the method follows? |
| trend | the work is the next step of a visible trend | Does a three-stage history end at this paper? |

How the gap becomes a tension that the idea resolves, over the 55 papers: two goals that
pull apart (21), a missing capability (13), an obvious fix that costs too much (8), an
unexplained phenomenon (6), an open question (4), a belief that the results overturn (2),
none (1).

## 2. Introduction skeleton

| # | Element | Papers (of 55) | First appears at | Tier | The check (for a method paper) |
|---|---|---|---|---|---|
| 1 | Credit to specific prior work | 55 | 0.03 | always | Names what prior work achieves, and describes the component that the gap later blames, before the gap. |
| 2 | Gap (a limitation, its reason, a tension, or an open question) | 54 | 0.10 | always | States what fails or is missing, under which condition, and the technical reason. The method addresses this gap. |
| 3 | Method | 54 | 0.41 | always | Input, central operation, output; components introduced through the problem each one answers. |
| 4 | Results | 51 | 0.67 | always | Stated as findings with their scope. |
| 5 | Setting, task, or concrete scene | 47 | 0.00 | usual | The opening names this paper's setting (argument.md, opening test). |
| 6 | Insight or goal | 43 | 0.38 | usual | An observation about the problem, placed before the method that follows from it. |
| 7 | Contrast with prior work | 32 (the closest work is named in 24) | 0.58 | usual for L1/L2 | The closest work is named with one checkable difference: mechanism, scope, cost, assumption, input, output, or evaluation. |
| 8 | Concrete example | 36 | paragraphs 1-2 | optional | An input that breaks prior work, a scene, a measured rate. A list of application domains is no example. |
| 9 | Contributions | 33 | 0.83 | optional | List 16, prose 17, none 22 (argument.md, Contributions). |
| 10 | Stance | 28 | 0.88 | optional | What the work changes for the field; only when the evidence supports more than a benchmark gain. |

Position is the place of the first occurrence, from 0 (first sentence) to 1 (last). The
count and position describe the labelled function in the corpus. The check column is this
skill's test for a method paper; the table below reads the four "always" elements for the
other paper types.

| Type | Credit | Gap | Method | Results |
|---|---|---|---|---|
| L3 scaling | what the field uses and believes | the open question or decision | the study: variables, response, budget | the regularity found |
| L4 re-examination | the belief and its evidence | why that evidence leaves the question open | the test | the findings |
| L5 mechanism | existing explanations | what they leave unexplained | the claimed mechanism | evidence that separates the explanations |
| L6 theory | known results | the open question or missing bound | the main result in words, then the technique | comparison with known results |
| L7 resource | existing data or benchmarks | the capability they cannot deliver, and why | the resource and its collection principle | what it enables, as findings |
| L8 measurement | existing sensors | their trade-off | the sensing principle | prototype results |

Shape: 6 prose paragraphs (p10-p90: 3-8), about 610 words (430-900), 26 sentences (17-38).
The gap appears by paragraph 2 (median). The most frequent last paragraphs are
contributions (18), results (15), a stance (7), and an outline (4); eleven papers end
otherwise. Figure 1 is cited in the Introduction of 29 papers; 9 Introductions contain
mathematical expressions.

### Running the check

Fill one row per element for the text under review:

```text
| # | Element | Status | Where (paragraph, quoted opening words) | Finding |
```

Status is one of present, weak, absent, inapplicable, or settled.

- **always** (1-4): absent or weak is an error-class finding. Weak means the element is
  there but fails its check, for example a gap without a reason ("limited performance") or
  credit that names no achievement. An "always" element is never inapplicable; read it in
  the terms of the paper type.
- **inapplicable** is available for elements 5-10, with a one-line reason.
- **usual** (5-7): absent is reported with the reason the argument gives for leaving it out.
  If the materials give no reason, it becomes an author decision.
- **optional** (8-10): reported as present or absent. No change is requested.
- **settled**: the project record already decides the item. Cite the record and do not
  reopen it.

Further rules for this check:

- Order follows the paper's organization shape (argument.md). The positions above are the
  corpus medians; they justify a finding only together with a reader-visible defect, such
  as a gap that arrives after the method.
- Element 7 may live in Related Work when the Introduction has no room for it; record where
  it is. State the difference as a property of this work, with the closest work's property
  in its own clause or sentence. A sentence that presents the closest work as an untaken
  route is fork framing (core-workflow.md, fixed constraints).
- Element 6: write the observation itself. Four of 55 papers announce it with a formula
  such as "our key insight is".
- 27 of 55 papers give the idea a name of its own, distinct from the method's name. Use
  such a name only when the authors already have one; do not coin one to create a turn.
- Claim index: list every claim of the Introduction (gap, insight, each advantage, each
  result, stance) with the one paragraph that carries it. A claim listed under two
  paragraphs is merged, apart from the brief restatement that the contributions may make.
- Background: the test is the background budget of argument.md. A background sentence
  that the gap, the insight, or the mechanism does not need is a finding; a count of
  sentences is none.
- At least 7 of 55 papers state their own limitations in the Abstract or Introduction.
  Where limitations go is a project decision; a condition that changes the validity of a
  claim stays with that claim.

## 3. Typical paragraph plans by route

Use a plan to compare against the paragraph plan of the text, or as a starting point in
Draft mode. A plan never overrides the argument map.

- **failure:** (1) task and lineage ending at the method to be fixed, credited with
  specifics; (2) how that method works, including the component blamed later; (3) failure
  condition, root cause, mechanism of the failure; (4) the observation, then the
  contribution that answers each symptom; (5) how prior work handles the failure, evidence
  with numbers, contributions.
- **cost:** (1) credit the method and state the flaw; (2) its mechanism and when it works;
  (3) the obvious fix and its quantified cost; (4) the principle that moves the cost, then
  the method; (5) evidence and secondary advantages (speed, size).
- **capability-gap:** (1) a concrete scenario and why it is hard; (2) credit current
  models, the missing ability, its main reason; (3) the goal phrased as a mechanism,
  technique 1; (4) the side effect of technique 1, technique 2; (5) applications and the
  evaluation for the new task.
- **insight:** (1) why the capability matters, with an example; (2) the dominant method
  credited, its cost itemised; (3) the claim of the paper with the analytical observation;
  (4) the intuition of the resulting design and the mechanism-level difference from
  existing methods; (5) the main contribution and evidence with scope.
- **trend:** (1) problem and approach category, a three-stage history; (2) the question the
  enabler raises, the closest work with its checkable limits; (3) the method answering each
  limit, the calibrated result.
- **L3 scaling:** (1) the ingredient or decision at stake, with a number; (2) what the
  field uses and believes; (3) the open question; (4) what made the study possible; (5) the
  regularity found, headline numbers, contributions.
- **L4 re-examination:** (1) the belief and its evidence, credited fairly; (2) the question
  and why existing evidence leaves it open; (3) the test; (4) findings, then the stance
  that follows from them.
- **L5 mechanism:** (1) the phenomenon, stated so that a newcomer sees the puzzle; (2)
  existing explanations and what they leave unexplained; (3) the paper's claim; (4) the
  mechanism with intuition; (5) evidence from two sides, contributions.
- **L6 theory:** (1) the question and why it is open; (2) known results and what is
  missing; (3) the main result in words, then the technique; (4) comparison with known
  results, implications, outline.
- **L7 resource:** (1) the wanted capability and why existing data cannot deliver it; (2)
  why the obvious collection fails, the collection principle; (3) contents with scale
  numbers, the closest datasets and the checkable difference; (4) what the resource enables,
  stated as findings; (5) release and contributions.
- **L8 measurement:** (1) the phenomenon and why measuring it matters; (2) existing sensors
  and their trade-off; (3) the principle and how it avoids the trade-off; (4) prototype and
  demonstrations.

Full Introduction breakdowns for failure, cost, capability-gap, insight, and trend:
`python3 scripts/find_exemplars.py --card <type>`.

## 4. Abstract skeleton

| Fact | Value |
|---|---|
| Length | median 174 words (p10-p90: 132-219), 7 sentences (6-9), one paragraph |
| Roles present | a result in 54 of 55, the method in 53, a gap in 38 (19 of 23 L1 papers, 1 of 6 L2 papers), a setting in 37 |
| First sentence, most frequent | setting 32, the method 13, the gap 7 |
| Most common arc | Setting, Gap, Method, Result |
| Last sentence, most frequent | a result 21, release of code or data 18, a secondary result 8, a stance 5 |
| Insight sentence | 14 of 55 |
| Stance sentence | 10 of 55 |

Typical arcs by type: L1 Setting, Gap, Method, Result. L2 Method, Result, or Setting,
Method, Result. L3 Question, the study, the regularity, the recipe. L4 Setting, the test,
several Results, Stance. L5 Setting, Puzzle, Method, Explanation, Result. L6 Setting, the
problem, the results in words, implication. L7 Gap, Resource with a scale number, what it
enables, a baseline result, release. L8 Setting, the sensing principle, Mechanism, Result.

Check, after tagging each sentence with its role (argument.md, Abstract):

- always: a reader can name the method (or the study, result, or resource) and the
  evidence after one pass. An absent or unidentifiable one is an error-class finding.
- usual: the gap is identifiable. Its absence is a finding for an L1 paper and for any
  paper whose Introduction is built on a gap; elsewhere it is reported. In a paper that
  rests on a measured gap, the gap is weak when it is phrased as a dependency and its
  answer follows a procedure sentence (argument.md, Abstract). Question-led arcs (L3, L4)
  are exempt.
- Where a gap is stated, the method sentence answers it.
- A role may span several sentences that carry distinct facts. Sentences that repeat the
  same information are merged.
- The arc is reported against the type's typical arc. A different arc that the argument
  explains is fine.
- Which numbers appear is an author decision (argument.md, Author decisions).

## 5. Title

Forms in the corpus: descriptive 25, "Name: description" 23, a claim 4, a question 2, a
metaphor 1. Check that the title names the setting and the contribution in the terms the
Abstract uses, and that a method name in the title is the name used in the text.

## 6. Corpus ranges (reported, never targets)

`scripts/check_prose.py` prints these as INFO lines with the percentile band of the text.

| Metric (median; p90) | Abstract | Introduction |
|---|---|---|
| Words | 174; 219 | 613; 898 |
| Mean sentence length (words) | 24 | 23 (p10-p90: 20-29) |
| Sentences of 12 words or fewer | 0%; 17% | 11%; 22% |
| Numbers | 1; 5.6 | 4; 14.6 |
| Connectors per 100 words | 0.6; 1.6 | 0.9; 1.4 |
| Share of a paper's sentences that end in a participial clause | 8%; 25% | 8%; 20% |
| Hedges (may, might, could, likely, suggest) | 0; 1 | 1; 3.6 |
| Boosters (significantly, remarkably, notably) | 0; 1 | 1; 3 |
| Evaluative words (outperform, efficient, first, novel) | 1; 3 | 3; 7.6 |
| Sentences opening with We or Our | 29% | 18% |

How to use them:

- Report the values that the script marks as below or above the range (outside p10-p90) in
  one line each. They request no change.
- A value far outside the range is a reason to look, and the finding must come from the
  sentence audit: a long Introduction with many numbers is correct when those numbers are
  the paper's measurements.
- Every metric has two failure directions. Removing all connectors gives choppy prose,
  merging every short sentence produces trailing clauses, and adding evaluative words to
  reach a count adds claims. Never edit toward a number.
- The connector definitions differ from sentence-audit.md, which counts transitions between
  sentences in fourteen papers; use that calibration for links and this table for the rest.
