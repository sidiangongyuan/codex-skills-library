# Notice and attribution

This skill is released under the MIT License (see `LICENSE`), except for the material listed
below, which comes from another project and keeps that project's licence.

## Material from bestpaper-writing

Source: gulucaptain/Best-Paper-Writing-Skill, `skills/bestpaper-writing` (v1.2),
https://github.com/gulucaptain/Best-Paper-Writing-Skill, commit recorded in
`third_party/bestpaper-writing/COMMIT`. Licence: CC BY 4.0
(`third_party/bestpaper-writing/LICENSE`). Parts of that project derive from
Master-cai/Research-Paper-Writing-Skills (MIT, `third_party/bestpaper-writing/LICENSE-base-skill`)
and from the open study notes of Prof. Peng Sida; see
`third_party/bestpaper-writing/UPSTREAM_NOTICE.md`.

### Unmodified copies

The following files under `third_party/bestpaper-writing/` are unmodified.

- `scripts/style_metrics.py`, `scripts/intake_to_brief.py`
- `references/corpus/corpus_stats.json`
- `references/intake-form.md`, `assets/intake_form.html`
- `UPSTREAM_NOTICE.md`, `LICENSE`, `LICENSE-base-skill`, `COMMIT`

### Adapted material (CC BY 4.0, changes made)

- `third_party/bestpaper-writing/PAPER_LIST.md` links to the pinned upstream
  CSV so the link also works after installing this skill on its own.

- `references/structure.md`: paper and motivation types, the Introduction element table,
  route plans, Abstract arcs, title forms, and corpus ranges, condensed from `routing.md`,
  `introduction.md`, `abstract.md`, and `corpus-profile.md`. Changed: tiers are used as a
  check with statuses; style statistics are reported and are no targets; the rules that
  promote the work, coin a name for the idea, or allow contrast aphorisms were removed.
- `references/drafting.md`: the intake, route, skeleton, and exemplar steps of the upstream
  workflow, joined to this skill's audit stages.
- `references/method.md`, `references/experiments.md`: the corpus observations, moves, and
  several rules, merged with this skill's own rules on evidence, attribution, and tables.
- `references/figures.md`: the figure plan, Figure 1 types, and caption rules; the drawing
  toolkit and layout rules were left out.
- `scripts/check_prose.py`: parts of the phrase lists and the corpus comparison of
  `check_draft.py`. Changed: levels (FIX, CHECK, INFO), whole-manuscript section parsing,
  project rule files, this skill's own checks, and corpus values reported without requests.
- `scripts/find_exemplars.py`: the upstream script with a card option and a note on
  exemplars that contain contrast frames.
- `references/argument.md` (wording ladder, number roles) and `references/sentence-audit.md`
  (item 3.5) use ideas and counts from `claim-calibration.md`, `style-rules.md`, and
  `corpus_stats.json`.
- `core-workflow.md`: the structure-check step (tiers of Introduction elements), the use of
  exemplars by paragraph function, the six-word reuse limit, and the Draft entry follow
  the upstream `SKILL.md`. Changed: revision is the main workflow, the evidence ledger caps
  claim strength, and the upstream hard rules on promotion, naming, and punctuation were
  left out.
- `references/cold-read.md` and the remaining parts of `references/argument.md` and
  `references/sentence-audit.md` are this skill's own work. The sentence openings quoted
  under "Moves that work" in `sentence-audit.md` are short excerpts from the named
  published papers.

### Optional exemplar bank

The public package omits the upstream collection of verbatim quotations.
If you have a permitted copy, set `BESTPAPER_EXEMPLARS` to the absolute path of
[the pinned upstream examples](https://github.com/gulucaptain/Best-Paper-Writing-Skill/tree/b9eff99a2130bea960ef1050eacf9f40cb792dd4/skills/bestpaper-writing/references/exemplars) in your local checkout.
The directory should contain `moves.jsonl`, `paragraphs.jsonl`, `phrasebank.csv`
and `cards/`. Run `python3 scripts/find_exemplars.py --para list` from this
skill's directory to check access. Neither script downloads data.
Without a bank, `check_prose.py` still checks prose and reports corpus statistics.
Both adapted scripts now support an external directory and report missing examples.
The manuscript section guides point to the integrated workflow.

### Quoted exemplars

The exemplar sentences and paragraphs are short excerpts from published papers, quoted with
attribution for commentary and education. Their copyright remains with the papers' authors.
They are not covered by the MIT License or by CC BY 4.0 and must not be copied into new
papers.

## Local integration

The `paper-core-sections` entry separates the core workflow from the skill entry and includes the
local paper-writing skill in manuscript.md and references/manuscript/. Its original MIT
license is retained in [references/manuscript/LICENSE](references/manuscript/LICENSE).
The files in third_party keep their original licenses and notices.
