# Experiments section

Read this before writing, revising, or reviewing the Experiments. Then audit the text one
paragraph at a time with sentence-audit.md.

Sections 1-2 are adapted from experiments.md of bestpaper-writing (CC BY 4.0, see
NOTICE.md), which derives them from 55 award papers.

## 1. What the corpus shows

| Observation | Value |
|---|---|
| Length | median about 1,500 words in the main paper |
| Opener | the formula "In this section, we" appears in 18 of 55; 12 of 55 frame experiments as questions somewhere in the section |
| Setup (datasets, metrics, baselines, implementation) | usually first; a titled subsection in 13 of 42, run-in paragraphs elsewhere |
| Main results | one unit per benchmark or task |
| Ablations | 28 of 55, usually the last numbered unit before analysis |
| Qualitative results | 30 of 55 |
| Limitations in the body | 43 of 55, at the end of the Experiments or in their own section |
| Supplementary material cited | 44 of 55 |

These are reported as context and set no quota.

## 2. Six moves

1. **Opener.** A short statement of what is evaluated and in which order, or of the
   questions the experiments answer.
2. **Setup.** Datasets (size, split, why chosen), metrics with their direction, baselines
   and how they were run, the implementation. Run-in headings are normal here.
3. **Main results.** Each paragraph leads with the finding, cites the table or figure,
   quantifies the margin that matters, and points to the qualitative evidence.
4. **Ablations mirror the claims.** Each variant is named by what is removed or replaced
   and answers one question about a design claim.
5. **Analysis, generalization, applications.** What else the method shows or enables, each
   with its own finding-first paragraph.
6. **Limitations.** Concrete, with the cause. Their place (Experiments, a separate section,
   the supplement) follows the project and the venue.

## 3. Rules

1. **Evidence map first.** List every claim of the Abstract, Introduction, and Method with
   its actual support and evidence type: a table or figure, a proof, the code or
   configuration, a release record, or a verified citation (argument.md, Evidence types).
   Fill the experiment and ablation columns where they apply. An empirical claim without
   support is an evidence gap: report it and propose supported wording for the author's
   approval. This skill neither launches nor requires experiments. An experiment that
   supports no claim is a candidate for the supplement.
2. **Organize by question.** Order experiments by the questions that support the paper,
   following the order in which the Introduction raised them, and never by the order in
   which jobs ran. Keep capability comparison, component attribution, and supporting
   diagnostics apart.
3. **Read the comparison before interpreting it.** Identify what the rows share and what
   changes: data, supervision, initialization, output format, model, budget, checkpoint
   selection, test-time inputs. A complete system's gain shows that the system is useful;
   attributing it to one component needs the controlled comparison that isolates that
   component.
4. **Fair comparison is stated once, in the setup.** Same data, official code, same
   backbone, matched schedule. A fact that the reader needs to interpret the headline cannot
   live only in the supplement. Do not repeat the qualifier in every result sentence.
5. **Metrics.** Define an unfamiliar metric before drawing conclusions: quantity,
   aggregation population, unit, direction, and the reference of any difference. Check
   denominators, eligibility rules, averaging, precision, and percentage points against
   relative change.
6. **Finding first.** Write "X lowers the error on all five benchmarks (Table 2), most on A" and
   keep "Table 2 shows the results" for navigation. Report the margins the argument uses and
   leave the rest in the table. Each number in a sentence must pair unambiguously with its
   method, metric, and split (sentence-audit.md, 2.4). Quote table values when a rounded
   difference would disagree with the displayed cells.
7. **Reasons need support.** Add the reason for a result when an ablation or a controlled
   comparison supports it. A paragraph may simply state what the comparison shows; it does
   not manufacture a cause for every gain.
8. **Tables carry secondary trade-offs.** When a table reports a secondary metric with its
   unit, direction, scope, and conditions, let the table carry it and use the prose for the
   main finding. Keep a secondary result in prose when it changes fairness, applicability,
   or the meaning of the central claim; state it once, directly. A table-visible trade-off
   does not become a closing "but" clause after a positive result.
9. **Scope words match the results.** "All", "most", "every threshold", and counts ("seven of
   the ten datasets") are checked against the results before they are written
   (sentence-audit.md, 1.1 and 1.3).
10. **Ablations.** Each reported ablation is named by its change, answers one question, and
    pairs with the method unit it validates. Scope a comparison to the setting in which it
    holds. A claim that one component causes a gain needs the comparison that isolates that
    component; when the paper has none, report the gap and propose wording that the
    existing comparison supports.
11. **Tense.** Past tense for what was done ("we trained"), present tense for what the
    results show ("X exceeds Y").

Use the approved single-seed comparison and existing evidence. When a claim goes beyond
the measured results, narrow it. Keep additional runs and statistics out of the plan
unless the user explicitly commissions them.

## 4. Narrowing a claim

After replacing an overbroad claim with a supported one, do not add sentences that negate
each deleted claim. Explain the removed overclaims to the author separately. Before keeping
a caveat in the replacement, ask which surviving claim it qualifies; if it only refutes the
discarded claim, it belongs in the note to the author.

## 5. Tables and captions as one unit

- Read values from the accepted source artifact. Do not introduce display overrides or
  change results to fit the prose. If two sources disagree, report the conflict before
  treating either as authoritative.
- Check cells, headers, caption, and interpretation together: metric names, units, sample
  counts, row groups, reference conditions, signs of differences, best-value marking, and
  colour meanings.
- Mark best values, give the direction of each metric in the header, and state the setting
  in the caption. A missing value is a visible placeholder (the project's symbol for
  pending or for inapplicable) and supports no claim.
- A caption explains how to read the display and the comparison, with the main observation
  when useful. It does not repeat the result paragraph.
- Cross-reference by stable labels; numbering changes when floats move.

## 6. Audit additions for this section

Run the five passes of sentence-audit.md on each paragraph, with these additions:

- Pass 1: check every number, count, and scope word against the accepted source of the
  results. Means and differences come from the full-precision records under the stated
  aggregation rule (population, weighting, eligibility). Use the displayed cells to check
  pairing, scope, and rounding: an aggregate recomputed from rounded cells can differ in
  the last digit, and subgroup means with different denominators do not average to the
  overall mean.
- Pass 2: each value is paired with its method, metric, and split; a population change
  between consecutive statistics (per item, per pair, per group) is named.
- Pass 4: one result per sentence where the results differ in kind; comparable results in
  parallel frames (4.6).

## 7. Checklist

- [ ] Every claim of the paper has named support of the right type, and every main-text
      table supports a claim.
- [ ] The setup states datasets, metrics with direction, baselines, and comparison
      conditions once.
- [ ] Result paragraphs open with the finding; reasons have support.
- [ ] Each reported ablation is named by its change and paired with a design claim.
- [ ] Numbers, counts, and scope words match the accepted results; no pending cell supports
      a claim.
