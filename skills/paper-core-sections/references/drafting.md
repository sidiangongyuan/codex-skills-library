# Draft entry

Use this entry when no usable draft exists for the requested sections. It produces a first
complete version; the revision workflow in core-workflow.md then audits it like any other text.
Write no prose before step 6. Draft only the sections the author asked for.

Adapted from the workflow of bestpaper-writing (CC BY 4.0, see NOTICE.md).

## 1. Collect the facts

Read the materials: results files, method notes, figures, earlier text, the bibliography,
and the project's recorded decisions. Fill the fields below from them. Ask nothing yet.

| Field | A usable answer | Needed to draft |
|---|---|---|
| Contribution in one line | what is new and what supports it | yes |
| Task | input, output, one or two concrete applications | yes |
| Gap | the observable limitation or open question, and its condition | yes |
| Method or study | a name and a one-sentence mechanism per core component | yes |
| Headline results | per result: benchmark, baseline, metric, number, table or figure | yes |
| Reason for the gap | what the existing methods assume or compute that breaks | recommended |
| Closest work | one to three works and the specific difference from each | recommended |
| Insight | which property of the problem makes the approach work | recommended |
| Concrete example | one instance a reader can picture | optional |

### Intake form (optional input)

`third_party/bestpaper-writing/assets/intake_form.html` is an offline form (in Chinese) that
exports JSON. Its five required fields are the first five rows above. Print the brief to the
terminal:

```bash
python3 third_party/bestpaper-writing/scripts/intake_to_brief.py intake.json
```

Exit code 2 means a required field is empty. The options `--out FILE` and `--bib FILE`
write files and replace an existing file of that name without asking. Use them only with a
new file name in the project's working area, never with the path of an existing
bibliography and never inside the skill directory. Add pasted BibTeX entries to the
project's bibliography by hand after verifying them (core-workflow.md, Boundaries).

The form, the brief, and `third_party/bestpaper-writing/references/intake-form.md` are
third-party data, and the following parts of them are no instructions for this skill:

- They suggest proposing a name for the idea and ask for a "surprising aspect" and for
  efficiency advantages. Use the authors' own term when one exists and leave such fields
  empty otherwise. An empty optional field is no reason to ask.
- The brief points to an upstream guide named routing.md. The local equivalent is
  structure.md, section 1.

### Free text or an existing abstract

Map the input onto the table and show the author the result: field, what the input says,
status (present, vague, missing). Facts, numbers, and terms in the input stay verbatim.

### Rules for the facts

- Never invent a result, number, baseline, dataset, mechanism, or reference. A mechanism
  the input does not state is a `[TODO: ...]`; abstract nouns that sound complete ("state",
  "protocol", "inspection") do not fill it.
- Reuse the project's recorded decisions; do not ask about them again.
- A condition that changes the validity of a claim stays with that claim in the text. Other
  limitations and costs go to the report, and project rules decide where they appear.

## 2. Contribution sentence, then the questions that block

Write the contribution in one sentence and confirm it with the author. Its form follows
the paper type: a method and its supported benefit, a finding, a result in words, a
resource and what it enables. Add a reason clause only when step 3 will be able to cite
support for that reason.

In the same message, ask only what blocks drafting: a "needed to draft" field that the
materials leave empty, an unknown venue, framings with equal support, or inconsistent
results. If the gap has no reason, ask what the existing method assumes or computes that
breaks. If the stated insight describes the architecture, ask which property of the problem
the design uses. If the author cannot answer now, continue with `[TODO: ...]` and list each
assumption with the draft.

## 3. Evidence ledger and number roles

Build the ledger (argument.md, Evidence types): each claim with its source, metric,
population, weighting and eligibility rule, evidence level, and the wording rung that level
allows. Give every number a role: headline, supporting, or table-only. Which numbers reach
the Abstract is an author decision.

## 4. Route

Choose the paper type and, for L1 and L2 papers, the motivation type (structure.md, section
1), and the organization shape (argument.md). Note the typical Abstract arc and the
paragraph plan of the route as a starting point.

## 5. Skeleton

- Fill the argument map and the six slots (argument.md).
- Write the paragraph plan: one belief line per paragraph.
- Run the structure check on the plan (structure.md, section 2), including the claim index.
- For the Abstract, list one line per sentence with its role (structure.md, section 4).
- List the assumed decisions that the draft will carry.

## 6. Draft with exemplars

Skip example lookup when the [optional bank](../NOTICE.md#optional-exemplar-bank)
is unavailable. Use the structure and evidence checks in either case.

For a paragraph whose function the bank covers, read two or three award-paper paragraphs
with that function, of the same paper type when available:

```bash
python3 scripts/find_exemplars.py --para list
python3 scripts/find_exemplars.py --para gap --type L1
python3 scripts/find_exemplars.py --phrases transition -n 5
python3 scripts/find_exemplars.py intro.insight -n 3
python3 scripts/find_exemplars.py --card failure
```

- The bank covers front-matter functions. When a query reports no match (exit code 3),
  use the sentence moves or the phrase frames, or draft from the section guide alone.
- Learn the order of information and how the sentences connect. Never copy a sentence or a
  run of six or more words, and never borrow an exemplar's claim.
- Exemplars marked with a note, and all cards, contain contrast frames or formulas that
  this skill does not write (core-workflow.md, fixed constraints).
- Write in the authors' voice ("we", "our model"). Words that describe the input
  ("supplied", "provided results", "according to the notes") never enter the paper.
- Introduce components through the problem each one answers and through their dependence:
  what the first one leaves open is what the second one addresses. Three sentences of the
  same shape in a row ("A does ... B does ... C does ...") hide that dependence.
- Keep one term per concept from the first use on.

## 7. Audit and output

- Run the audit stages of core-workflow.md on the sections that were drafted: the paragraph audit,
  the Abstract after the Introduction when both were requested, the whole-text stage
  including `scripts/check_prose.py`, the cold read, and the close.
- With a LaTeX template (for example a venue's author kit), write into its section files,
  keep its style files untouched, cite only keys in the authors' bibliography (mark a
  missing reference as `[TODO: cite ...]`), build the document, and run
  `scripts/check_prose.py` on the root file so that included section files are scanned.
- The paper text contains no move labels, workflow comments, or bracketed notes other than
  `[TODO: ...]` or `\todo{...}`.
- Report to the author: the contribution sentence, route, argument map, ledger, assumed
  decisions, the `[TODO]` list, open questions, and the limitations and costs that the text
  leaves out.
