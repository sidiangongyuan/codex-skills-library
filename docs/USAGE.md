# Workflow recipes

This guide shows how to invoke and compose the installed skills. Examples use
explicit `$skill-name` calls so that the requested workflow is clear and
repeatable. Codex may select a skill implicitly when its policy allows and its
description closely matches the task. Workflows that publish externally may
require explicit invocation.

For installation and dependency details, see [Installation](INSTALL.md) and
the generated [Skill catalog](SKILL_CATALOG.md).

## Basic invocation

Name one skill and give it the artifact, goal, constraints, and expected
deliverable:

```text
$experiment-planner Turn the attached research idea into a pilot-first experiment matrix. The pilot must fit on one 24 GB GPU and end with a measurable stop/go decision.
```

Reference files or URLs directly when the task depends on them:

```text
$paper-review-panel Review paper.pdf as a CVPR-style panel. Ground every finding in the submitted text, figures, or tables and report missing evidence separately.
```

When multiple skills are useful, run them in a deliberate sequence. Let each
step produce an artifact or decision that the next step can consume:

```text
$grill-me Stress-test this feature proposal until its success criteria and failure policy are decision-complete.
```

```text
$app-feature-craft Implement the agreed proposal and verify the user-visible workflow, including loading, empty, error, cancellation, and recovery states.
```

## Read recent papers into Feishu

Use `$feishu-paper-reading` when the deliverable is a current, deeply read
literature digest rather than a list of search results:

```text
$feishu-paper-reading Find the strongest five 3D spatial world-model papers from the last 30 days. Favor technical quality over popularity, explain them in Chinese, preserve short original-language evidence with page or figure anchors, compare the papers, and publish the verified report to Feishu.
```

The skill builds and deduplicates a broad candidate pool, verifies status and
metadata, reads full papers and relevant supplements, separates source facts
from author claims and Codex interpretation, then validates the report before
publishing. When Feishu is requested but no verified delivery path exists, it
first offers a guided, least-privilege setup through the official Feishu CLI.
Existing connectors are reused; installation, app creation, and authorization
require one explicit consent, and a connection is considered ready only after
the report is written and read back successfully. If the user declines setup
or verification still fails, it returns the same complete report as Markdown
instead of discarding the research work.

See the [dedicated feature page](FEISHU_PAPER_READING.md) for the full workflow,
anonymized excerpts from an actual Feishu delivery, setup boundaries, and more
invocation examples.

## Explore a research idea

Use this sequence when the idea sounds promising but the claim, prior work,
and smallest useful experiment are unsettled.

Start by resolving product or research intent:

```text
$grill-me Interview me about this idea one decision branch at a time. Lock the problem, audience, claim, constraints, and success gate without drifting into implementation.
```

Check whether an existing method, library, benchmark, or workflow already
solves the problem:

```text
$search-first Search for existing implementations and established approaches before proposing custom code. Compare fit, maintenance, license, and integration cost.
```

For academic claims, verify the literature rather than relying on remembered
citations:

```text
$research-evidence Find the closest peer-reviewed work, verify the bibliographic metadata, and classify the proposed claim as established, weakly supported, contradicted, or still open.
```

Turn the remaining opportunity into experiments:

```text
$experiment-planner Build a claim-driven experiment matrix with a cheap pilot, strong baselines, controls, ablations, diagnostics, expected signals, resource estimates, and explicit stop/go gates.
```

The useful handoff is a bounded claim, an evidence map, and a prioritized
experiment matrix rather than a long list of speculative ideas.

## Build a product feature

Use `$app-feature-craft` when the request spans user experience, application
state, APIs or persistence, tests, and verification:

```text
$app-feature-craft Implement this user-visible feature end to end. Follow the existing architecture and design system, cover all expected states, preserve recoverability, add focused tests, and verify the real workflow.
```

Use `$ui-ux-pro-max` for a dedicated interaction and visual-quality pass:

```text
$ui-ux-pro-max Review this operational dashboard for information hierarchy, density, accessibility, responsive behavior, typography, interaction states, and consistency with the existing product.
```

These skills can be used before implementation to define behavior or after
implementation to audit the result. A UI review should produce actionable
changes tied to the actual interface, not a generic style checklist.

## Diagnose an application bug

Use `$app-bug-forensics` when a screenshot, intermittent error, stale request,
provider failure, background task, storage issue, or desktop lifecycle problem
needs root-cause analysis:

```text
$app-bug-forensics Diagnose this intermittent timeout from the screenshot, logs, and reproduction notes. Trace the UI state, request lifecycle, provider response, persistence, and retry path; fix the root cause and add focused regression coverage.
```

A good result distinguishes among:

- a locally reproduced failure;
- a diagnosis supported by code, logs, and tests; and
- a hypothesis that still requires a minimal real-provider or device probe.

Do not report success merely because an error was hidden or a fallback path
returned plausible-looking output.

## Prepare an application release

Use `$app-release-readiness` after the implementation and regression work are
complete:

```text
$app-release-readiness Prepare this update for release. Audit the worktree, run the relevant tests and builds, package the installer, compute hashes, push the intended source commit, upload release assets, and download them back for hash verification.
```

The release report should identify the source commit, branch, tests, artifact
paths, hashes, release URL, upload/download verification, and any remaining
manual checks. Deleting old releases, publishing broadly, or changing repository
visibility still requires explicit authorization.

## Draft and refine a paper

When the requested writing depends on uncertain sources, verify those sources:

```text
$research-evidence Verify the papers and claims needed for this Introduction and Related Work. Separate confirmed evidence, uncertain candidates, and unsupported statements.
```

Use one writing entrypoint, choosing the scope that matches the task. For section
drafting or restructuring:

```text
$paper-writing Revise this benchmark Introduction so the data contribution, its use, and its evaluation form a coherent argument. Preserve verified evidence and the benchmark-first focus.
```

For a local clarity fix, keep the established argument:

```text
$paper-writing Tighten this paragraph and its transition without changing the results or restructuring unrelated sections.
```

For a manuscript-wide consistency check:

```text
$paper-writing Check terminology, claim support, tables, captions, and appendix consistency throughout this manuscript. Report concrete issues; do not edit files yet.
```

These are alternative modes, not a mandatory sequence. A review request does not
authorize edits, and missing evidence does not authorize new experiments.

The two retired writing entrypoints, `paper-section-playbook` and
`paper-refinement-skills`, are replaced by `paper-writing` without compatibility
aliases. Install the new skill and move the old installed folders outside your
skill-discovery directories to avoid duplicate guidance. Their original versions
remain recoverable from Git history.

## Review a paper before submission

Use `$paper-review-panel` for independent reviewer-style scrutiny:

```text
$paper-review-panel Run a top-conference-style panel review of this draft. Assess novelty, technical soundness, evidence, clarity, reproducibility, and likely score risk; prioritize findings that could change the decision.
```

This skill ends with the independent review and revision priorities. After
official reviews arrive, hand ownership to `$rebuttal-response-skills`.

Plan a source-grounded method overview before drawing it:

```text
$paper-framework-figure-studio-pro Read the paper sources and plan a method overview figure. Identify the visual story, modules, data flow, training/inference distinction, labels, and unresolved assumptions; do not generate an image yet.
```

Use `$paper-visual-craft` for final figures, plots, and tables:

```text
$paper-visual-craft Redesign and validate these figures and tables for hierarchy, typography, color accessibility, caption alignment, evidence clarity, and rendered PDF legibility.
```

Use `$paper-writing` in local-refinement mode only for the text that changed during
the evidence and visual review.

## Prepare a rebuttal

Once official reviews arrive, use `$rebuttal-response-skills` as the workflow
owner. It archives the exact reviews, maps every concern, maintains the evidence
and decision ledger, and keeps reviewer-specific issues isolated:

```text
$rebuttal-response-skills Map these exact reviews against the submitted paper and supplement. Build the concern/evidence ledger before drafting, and stop for author decisions on conflicting or negative evidence.
```

Use `$research-evidence` only when a response depends on external literature,
dataset facts, novelty positioning, or citation authenticity.

For separate OpenReview threads:

```text
$rebuttal-response-skills Using the supplied exact review text and submitted paper, preserve each reviewer's concern order and draft separate OpenReview Markdown responses under the official character limit.
```

For a shared PDF response, state the venue template and official page limit:

```text
$rebuttal-response-skills Using the supplied exact reviews and submitted paper, draft the shared PDF author response in reviewer order, then compile and inspect the final page count and rendering.
```

Stress-test the result:

```text
$rebuttal-response-skills Run the two-stage blind reviewer and AC audit on these final responses, then perform the venue-format verification.
```

The final response should remain faithful to work that actually exists. New
experiments or paper changes must not be presented as complete until verified.

## Share a paper with an audience

Use `$paper-share-html` to turn a paper into a browser-based presentation for a
lab meeting, journal club, or cross-disciplinary report:

```text
$paper-share-html Create a source-grounded 15-minute HTML presentation from this paper. Build a fluent live-talk argument, preserve complete quotations and citations, keep PDF-extracted tables readable before zoom, use paced reveals only for genuine explanatory sequences, and verify desktop, mobile, print, and fallback behavior in a real browser.
```

Use `$paper-ppt` when the talk must be an editable PowerPoint deck:

```text
$paper-ppt Make a 15-minute conference talk from this paper's LaTeX source: English slides with a Chinese line under each title and Chinese takeaways, the paper's own figures with every panel explained, step pages for reveals, and timed speaker notes.
```

It states the logic of the talk before laying out pages, keeps an inventory of
the figure panels it shows, gives each page one short takeaway, and checks its
crops and marks against the rendered figures before an independent review.

Use `$research-evidence` first if the presentation depends on uncertain
external claims. Use `$paper-visual-craft` when a figure or table needs a
substantial redesign instead of faithful extraction.

The skill treats a tightly cropped 1600-2200-pixel table image as the normal
full-slide target and warns below 1400 pixels. When Pillow is available, its
audit also detects broad empty margins. Visual variety is semantic rather than
decorative: timelines, matrices, evidence maps, spectra, vertical causal
structures, and annotated source figures are selected only when they match the
relationship being explained.

Optional `data-fragment` groups let the presenter reveal a causal chain,
timeline, equation, or method flow one step at a time. Primary result tables
and comparison figures remain fully visible, while mobile, print, and
no-JavaScript modes expose every fragment automatically.

## Publish a clean GitHub project

Use `$github-project-release` when a local project needs a publication audit,
clean repository boundary, and intentional GitHub release:

```text
$github-project-release Prepare this project as a clean private GitHub repository. Exclude datasets, checkpoints, logs, generated artifacts, credentials, and unpublished paper material; audit the final file set before any push.
```

Repository creation, visibility, pushes, releases, and deletion are external
state changes. State the intended visibility and authorization explicitly. The
handoff should report the repository URL, visibility, branch, commit SHA, audit
result, and anything intentionally excluded.

## Restore Codex Desktop sessions

Use `$codex-session-restore` when non-archived tasks disappear from the sidebar,
show provider-related errors, or cannot continue after a provider switch:

```text
$codex-session-restore Diagnose missing active Codex Desktop sessions after this provider change. Preserve archived sessions, authentication, and provider configuration; back up affected local state before any repair.
```

The skill is intentionally conservative. It should identify the active provider
and local state, explain the mismatch, preserve unrelated sessions, and report
the exact backup and repair performed.

## Composition guidelines

- Use one skill as the owner of each step; invoke the next skill on a concrete
  artifact or decision rather than combining many names into one vague prompt.
- Put evidence gathering before claim writing, review before polish, diagnosis
  before patching, and verification before publishing.
- State resource limits, venue rules, target platform, repository visibility,
  and destructive-action permissions when they affect the workflow.
- Treat skill output as work to inspect, not as an authority override. Repository
  instructions, user intent, licenses, and tool safety boundaries still apply.
- Require confirmation for destructive, publishing, credential, or externally
  visible actions even when a skill can technically perform them.
