---
name: paper-review-panel
description: Independently review a research draft, assess submission readiness or recheck a revision. Use for 模拟审稿 and 录用风险. Keep author responses separate.
license: MIT
---

# Paper Review Panel

## Core Rule

This skill owns pre-submission paper review and readiness assessment. Review by
default. Do not edit the paper, mutate LaTeX, change figures, rerun experiments,
or patch files unless the user separately asks for implementation. For a full mock review,
synthesize the findings and rank the revisions.

Use the user's review brief first. For a blind or file-limited review, use only the allowed
inputs. Skip memory, other reviews, source files, tools and external searches outside that
set. Treat any assessment of novelty as limited to that evidence. A revision check covers
the changed claims and affected conclusions. Use separate readers only when requested or
required by the applicable workflow. Keep independent submissions separate.

Official responses belong to the rebuttal workflow when available.

## Workflow

1. Ground the review in artifacts.
   - Prefer the compiled PDF first when available; inspect layout, figures,
     tables, appendix, and references as a reviewer would see them.
   - When allowed, read the source text, bibliography, figure/table sources, logs or
     results only as needed to verify claims and locate concrete anchors.
   - Where permitted, verify novelty, readiness or citation claims against recent primary
     sources. Use `research-evidence` if available. Use general public search terms for
     unpublished work. State any limits on coverage. Skip a literature pass for local prose
     or a scoped revision unless it could affect the requested judgment.
   - If only a section is provided, label the result as a partial review and do
     not score the full paper as if all sections were available.

2. Apply the three-reviewer lens in the main review.
   - Reviewer 1: contribution, novelty, positioning, motivation, venue fit.
   - Reviewer 2: method, technical correctness, experiments, metrics, evidence.
   - Reviewer 3: writing, figures, tables, consistency, reproducibility,
     appendix, reviewer readability.
   - Read `references/reviewer-roles.md` for detailed role prompts.

3. Synthesize rather than concatenate.
   - Do not list reviewer lenses separately unless that helps diagnose the
     paper's risks.
   - Judge each concern independently: valid issue, clarity-induced
     misunderstanding, unsupported or incorrect reviewer claim, or optional
     polish.
   - Preserve concrete anchors such as section, page, table, figure, equation,
     appendix item, or source location whenever available.

4. Run a complexity and readability audit.
   - Check whether a reviewer can identify the central claim and its main table
     before encountering secondary ablations or diagnostics.
   - Require every non-standard metric and delta to define its measured
     quantity, aggregation population, unit, direction, and reference.
   - Treat duplicate terminology, opaque metric names, and diagnostic overload
     as acceptance risks when they make the evidence harder to verify.

5. Respect the requested language, length, output path and format. Use English and the
   venue's scale for a full mock conference report by default. For a targeted check, give
   the finding, location, evidence and correction. Reserve scores for a full review or an
   explicit scoring request.

## Review Standards

- Prioritize unsupported claims, weak baselines, protocol leakage, ambiguous metrics
  and inconsistent numbers. Explain precisely which inference lacks support.
- Use one fixed-seed matched run per setting as the default. Check comparability of
  budget, data, evaluator and checkpoint selection. For a small delta, explain what it
  supports and narrow any overclaim. Only request extra seeds, intervals, significance
  tests or auxiliary experiments when explicitly in scope. Flag any documented venue
  requirement separately without adding work to the plan.
- In work-in-progress reviews, treat `--` cells as structure only and do not
  credit them as evidence. In submission-readiness reviews, report unresolved
  placeholders as incomplete evidence and verify that no result claim depends
  on them.
- For dataset and benchmark papers, separate dataset contribution, protocol
  validity, reference baseline strength, and evidence that the benchmark tests
  the claimed capability.
- For method papers, separate novelty, technical correctness, implementation
  plausibility, ablation quality, and comparison fairness.
- Do not fabricate citations or assume experiments exist. If evidence is
  missing, mark the concern as a risk or requested evidence.
- Separate suspected issues from established errors. Link each material risk to
  evidence and explain what would resolve it within the review scope.

## Reference Routing

- Read `references/reviewer-roles.md` for role-specific prompts and review
  lenses.
- Use `references/output-format.md` for full reports without a supplied format.
- Read `references/review-checklist.md` for deep or high-stakes readiness
  audits.
