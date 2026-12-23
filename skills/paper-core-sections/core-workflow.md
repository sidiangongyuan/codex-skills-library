# Paper Core Sections: Title, Abstract, Introduction, Method, Experiments

Three layers fail in a paper's core sections. The argument layer says what problem the paper
addresses, which gap remains, what the authors do, and what supports it. The structure layer
decides which elements the reader meets and in which order. The sentence layer carries both
through grammar, logic, and correspondence. Advisors often accept the paragraphs and reject
the sentences. Settle the argument and the structure first, then audit the text one
paragraph at a time.

Three sources decide three different things, and they do not trade off:

- The **evidence** decides what may be claimed and how strongly (argument.md).
- The **award-paper corpus** decides which structural elements are checked (structure.md).
  Its style statistics are reported and never used as targets.
- The **project and user rules** decide terms, phrasing, and every settled choice.

## Scope

- Core: title, Abstract, Introduction.
- Same workflow with a section guide: Method ([method.md](references/method.md)) and
  Experiments ([experiments.md](references/experiments.md)).
- Figure plan and captions: [figures.md](references/figures.md).
- For other sections, consult [the manuscript guide](manuscript.md) as needed.
  Leave independent acceptance-risk review to `paper-review-panel`.

Work on what was asked. Match the stages to the request:

- **A structural request** (write or restructure the front matter, a section, or the
  argument): use the relevant stages on the requested sections. Reserve Stage 5 for finalization or an explicit request.
- **A local request** (one paragraph, one sentence, one caption, an advisor's mark): the
  Stage 2 audit on that passage and on the passages its change touches. Reuse the settled
  argument map and structure table; build them only when the request shows that they are
  wrong. Check an isolated edit yourself. Preserve exact wording when requested.
- **A request for one section**: read the neighbouring sections for the facts the audit
  needs, and write only in the requested section. A defect found elsewhere is reported.
- Text that passes every check is left as it is.

## Modes

Choose from the request; ask only when it is unclear.

- **Revise** (the main mode): improve an existing text. Keep passages that pass every check.
- **Review:** read-only. Every later write, fix, build, and recording step becomes a report
  item; write only the requested review artifact.
- **Wording Q&A:** the author wants to settle sentences together ("逐句改", "问答式改写").
  Same workflow; the author has opted into sentence-level questions (see "Asking the
  author").
- **Draft:** no usable text exists for the requested sections. Follow
  [drafting.md](references/drafting.md) to produce a first version from the authors' facts,
  then audit what was drafted with the stages below.

In the editing modes, apply wording fixes directly. Present changes to meaning or claim
strength for author decision before applying them. A change is a claim change when it
alters what the text asserts: a scope word, a metric or population, an actor or object, a
causal word, a hedge, or a sentence that adds or removes a fact or a claim. Splitting or
merging sentences while keeping every proposition is a wording fix. A correction that
makes a false statement true is still a claim change; put it first in the report with its
evidence. When
the author cannot be asked, apply none of them and list each with its candidates. Update
project style files only within the authorized scope. A missing experiment is an evidence gap: report it and propose a
narrower claim; writing work does not launch or request experiments.

## Read first

Use only the permitted materials. For a local edit, read the passage, immediate context
and evidence for the facts that may change. For an independent reading task, skip
project background, other reviews and sources outside the brief. Use the fuller list
below for substantive writing when the inputs are in scope.


- Project and user writing rules (style sections, term lists, recorded decisions, declined
  suggestions). They override this skill's defaults. Do not reopen settled decisions.
- The current title, Abstract, Introduction, contribution list, teaser figure and caption,
  and Conclusion; for Method or Experiments work, those sections with their figures and
  tables.
- The tables, figures, or summaries behind every number the text cites; the Method section
  for the mechanism that the front matter describes; and the code or configuration behind
  every statement about the implementation. The front matter must agree with what the
  Method tells the reader, and the Method with what the code does.
- Advisor or reviewer comments. Resolve them first. Treat each as an instance of a type that
  Stage 4 sweeps for across the whole text.
- Venue rules (abstract length, registration date, page limit, mandatory statements) when
  compliance is in scope. Check the current year's official page.

## Workflow

### Stage 1: skeleton, before writing sentences

1. **Argument map.** Check the three constants in [argument.md](references/argument.md),
   choose the organization shape that matches how the contribution is established, and fill
   the slots from the materials. Mark each slot stated, implied, missing, contested, or
   inapplicable.
2. **Structure check.** Identify the paper type and motivation type, then fill the element
   table of [structure.md](references/structure.md) for the Introduction and the role
   sequence for the Abstract. An absent or weak "always" element is an error-class finding;
   an absent "usual" element needs the argument's reason or an author decision; optional
   elements are only reported. An item that the project record settles is marked settled
   and stays closed.
3. **Evidence ledger.** A compact working table that reuses existing records: for each claim
   the text makes, its source, metric, population and weighting, evidence level, and the
   wording rung that level supports.
4. **Author decisions.** Ask only the open items from the list in argument.md, one at a
   time with a recommendation. Skip items the materials or earlier decisions settle. In
   Draft mode, confirm the one-sentence contribution first, and ask other items beforehand
   only when they block drafting (unknown venue, framings with equal support, inconsistent
   results). Otherwise draft, and list each assumed decision with the draft ("Framed X as
   the main finding; change if needed").
5. **Paragraph plan.** One belief line per paragraph: what the reader should believe after
   it. A line that needs two independent clauses marks a paragraph to split where the role
   changes (sentence-audit.md, 4.7). Each line follows from the previous one. Order by logical dependence; an observation,
   hypothesis, and test sequence is fine when it establishes the contribution, and incidental
   project history stays out.

In Revise and Review modes, build the map, the structure table, and the plan as a reverse
outline of the existing text. When the paragraphs already carry the argument and the
structure check raises no error-class finding, say so and go to Stage 2.

### Stage 2: paragraph by paragraph, write then audit

Read the paragraph with its neighbors and give each sentence a short role (claim, evidence,
cause, transition, result). Write or take the complete paragraph, then run the five passes
of [sentence-audit.md](references/sentence-audit.md) before starting the next paragraph:

1. claims and sources;
2. correspondence: referents, verb-object fit, scope words, number pairing, terms;
3. syntax and load;
4. the paragraph read through: links between sentences (connectors, old before new,
   back-references, openers, variety), paragraph shape, redundancy, register, vagueness,
   word sweep;
5. before/after meaning.

After every edit, re-read the whole sentence and paragraph; partial edits leave broken
constructions. Grade findings as error, awkward, or preference (definitions in
sentence-audit.md); fix the first two and leave preferences. Show the completed paragraph
in wording Q&A mode or when the author requests a detailed audit.

### Stage 3: Abstract and title

Validate the complete Introduction first. Then write the Abstract from the settled
argument so that it reads on its own (guidance in argument.md, skeleton in structure.md),
and audit both sections together: same terms, numbers, and claim scope. When one section
states a headline result with a number or a scope word and the other states it without,
list the difference as an author decision. Check the title
against structure.md, section 5.

### Stage 4: whole text

- Check term drift across paragraphs, facts stated more than once, and claim scope in the
  Abstract, Introduction, contributions, captions, and Conclusion.
- Sweep the whole text for every error type found in Stage 2 or in the advisor comments.
- Run `python3 scripts/check_prose.py <root file>` (add `--rules` when the project has a
  pattern file). Rewrite every FIX in the authors' own prose; a quotation or a term of art
  stays, with a note. Decide every CHECK: rewrite it, or keep it and name the reason (a
  literal use, direct support). Report the INFO values marked as outside the corpus range
  in one line each; they request no change. Confirm from the script's output that every
  requested section was found. The script sees only part of the fixed constraints: a
  rhetorical contrast, a trailing concession, or a fork spread over ordinary words needs
  the read-through of Stage 2.
- Build the document and read the rendered pages: grammar, punctuation, actual sentence
  length, figure and table references, page budget. Source line breaks hide sentence length.

### Stage 5: independent cold read

At the finalization of a full section, arrange one independent cold read if authorized.
Honor preview-first instructions and material restrictions. Reuse that review across
overlapping skills. Verify repairs locally unless the author specifically requests another
round. For a review-only task, perform the assigned review directly.

Follow [cold-read.md](references/cold-read.md). Give the reader the sections the request
covers, with the title. The reader has had no exposure to the draft or its intended
argument: another available agent that has not worked on the text, or else a fresh
subagent. The writer never cold-reads its own text, because it fills in referents
and comparisons from memory. If no independent reader is available, report this stage as
incomplete.

### Stage 6: close

Apply approved changes only. Update the existing style record when the request includes
that artifact. Report consequential changes, evidence gaps and unresolved decisions in
the requested format. Show per-paragraph detail for a sentence audit or wording Q&A.
Preserve passages that already work. Report any missing required review accurately.

## Method and Experiments

When one of these sections is in scope, read its guide, extend the evidence ledger to an
evidence map (claim, method unit, and the support the claim actually has), and run Stages
2, 4 and 6 as relevant. Use Stage 5 at full-section finalization. The front matter
must stay consistent with the result: when the Method or the Experiments cannot carry a
front-matter claim, report it and propose narrower wording for the author's approval.

## Using the corpus

Use exemplars only with an available, authorized [local bank](NOTICE.md#optional-exemplar-bank).
Otherwise use the structural guides and report that overlap was not checked.

- [structure.md](references/structure.md) holds what 55 award papers contain and where; the
  calibration in sentence-audit.md (fourteen award and oral papers) holds how their
  sentences connect. Both describe; neither explains an award.
- The corpus never raises a claim. A suggestion to state something more strongly, to add an
  evaluative word, or to add a stance goes to the author with the evidence level that
  supports it, and is dropped when the ledger does not reach that rung.
- Exemplars (`scripts/find_exemplars.py`) show the order of information and the links
  between sentences for a paragraph function. Read them in Draft mode, or in Revise mode
  when a paragraph's function is clear and its order is the problem. Never copy a sentence
  or a run of six or more words, and never borrow an exemplar's claim.

## Asking the author

- In every mode, ask only unresolved scientific or meaning-changing decisions: the items in
  argument.md, an absent "usual" structure element without a reason, and any rewrite that
  changes claim strength or scope. Settle facts from the materials. Apply ordinary wording
  fixes directly and list them.
- In Wording Q&A mode, also ask when the author named a sentence to settle, or when the
  candidates differ in an emphasis that the materials cannot decide. Explain ordinary wording
  fixes directly. Group at most four questions from one paragraph.
- One decision per question, in the author's language. Quote the span, state the issue in
  one plain line, and offer two or three complete candidate sentences with the recommended
  one first and its reason. Use a question tool with previews when available.
- Apply settled answers within the requested scope. Report affected files outside it.

## Writing constraints

### Fixed constraints

These three hold in every mode. Only an explicit instruction from the author for a specific
sentence sets one aside.

- No contrastive-negation framing ("X, not Y", "not X but Y", "not just X but also Y",
  "X rather than Y", "it is not about X"). State the positive claim; mention an alternative
  in its own sentence only when it carries information.
- No defensive caveats ("we acknowledge", "it should be noted", a trailing concession after
  a supported result). State a condition that changes validity once, where it matters.
- No fork framing ("two routes; we take the second"): it invites "why not the first". State
  the causal chain positively. Prior alternatives appear as background, as a comparison the
  paper runs, or as future work.

What these constraints leave alone: a plain negative fact ("the head receives no gradient
from this loss"), a scientific comparison of two measured things ("the fused model has a
lower error than the single-view model"), a literal operation ("we replace the predictions
and keep the scores"), and a condition that changes the validity of a claim. The constraints target
the rhetorical frame that defines a point by denying another.

### Defaults

Project and user rules take precedence over these.

- Hype words (novel, significant, remarkable, unprecedented, extensive) are signals to
  inspect. "First" needs a verified claim.
- No coined name for an idea or a challenge unless the authors already use it.
- No workflow traces in the paper: words that describe the input ("supplied", "provided
  results"), move labels, internal run names, or revision history.
- No fixed counts of paragraphs, contributions, numbers, words, or pages; they follow the
  work and the venue.

## Scripts

Run them from the skill directory or with its path; they use the standard library only.

- `scripts/check_prose.py FILE [--rules RULES.json] [--sections ...]` finds candidates for
  the sentence audit in a LaTeX manuscript (included files are read), a section file, or a
  Markdown draft, and prints the corpus percentiles of the Abstract and Introduction. It
  scans the title, Abstract, Introduction, Method, Experiments, and main-text captions by
  default. FIX, CHECK, and INFO are explained in its help text. Exit code 2 means that no
  requested section was found. It judges no referent, claim, or source.
- `scripts/find_exemplars.py` retrieves award-paper paragraphs, sentence frames, sentence
  moves, and full Introduction breakdowns by function and paper type. Exit code 3 means no
  match.
- `third_party/bestpaper-writing/scripts/intake_to_brief.py` prints a brief from an exported
  intake form for Draft mode. Its `--out` and `--bib` options overwrite files; see
  drafting.md before using them.

## Boundaries

- Preserve numbers, citations, and claims unless a check shows them wrong.
- A citation added to the text is verified first: the paper exists, its metadata is
  right, and it supports the attributed claim. Never write a reference from memory. If
  verification fails, leave a visible placeholder and report it.
- Propagate a fix for a recurring phrase; leave settled passages elsewhere alone.
- Never send manuscript text or unpublished results to external services.
- The files under `third_party/bestpaper-writing/` and the guides adapted from that project
  keep their own licence and attribution ([NOTICE.md](NOTICE.md)). The quoted exemplars
  belong to their authors.
