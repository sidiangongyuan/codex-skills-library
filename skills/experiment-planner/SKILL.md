---
name: experiment-planner
description: Plan or interpret a research experiment, define a pilot, continue approved work, or compare results to a frozen protocol. Use for research design and execution decisions.
license: MIT
---

# Experiment Planner

## Overview

Use this skill when the user needs to explore a research idea, continue an
authorized experiment workflow, or accept and interpret results. It turns
claims into a testable story and experiment plan. It is an adapter over existing
research-agent ideas, not a replacement for the user's writing, review,
rebuttal, figure, evidence, or GitHub release skills.

## Core Boundaries

- Default domain: general deep learning and computer science research. Adapt to
  collaborative perception, 3D perception, or autonomous driving only when the
  task context calls for it.
- Keep discussion in chat unless the user requests a saved artifact. For execution, use
  the existing contract and update only authorized records. Create a plan file only on
  request. Edit manuscript tables only when the task includes them.
- Do not launch long experiments, deploy GPU jobs, modify code, or retry failed
  runs unless the user explicitly asks for execution or a still-valid approval
  covers the ordinary continuation. A bounded same-config recovery stays
  within that approval; do not silently expand its scope.
- Do not replace `paper-core-sections`,
  `paper-review-panel`, `rebuttal-response-skills`, `paper-visual-craft`, or
  `github-project-release`; hand off to them only after the research plan or
  results are ready.
- Treat external projects as references, not installed dependencies. Read
  `references/source-map.md` before discussing provenance or upgrading this
  skill from upstream sources.

## Entry Modes

Choose the mode that matches the current request:

- **Exploration**: turn a new research direction into a falsifiable claim. Use
  applicable matrix fields for a substantial new study; a small pilot can use the
  minimal question/comparison/protocol-plus-budget/endpoint/decision contract.
- **Approved execution**: continue within the frozen contract and the scope of
  a still-valid user authorization. Do not silently expand the experiment
  family, dataset, seed policy, or resource budget.
- **Acceptance**: compare observed artifacts with the frozen contract and record
  the measured results and the status of any agreed acceptance criteria.

For a continuation, consult the relevant plan, results and receipt when available.
Reuse still-valid decisions about the claim, baseline, metrics, budget, seed,
and protocol. Do not restart the initial grill, literature pass, or full matrix
unless a material change or unresolved blocker makes it necessary; ask only
questions that affect the next decision.

## Decisions by task

- For an idea, explain the hypothesis, plausible alternatives and what would distinguish them.
  Keep exploration open until a method or protocol is needed. Use `grill-me` for a requested
  interview. Resolve material unknowns from authorized records first.
- For a new design, choose the smallest informative comparison. Check novelty against
  permitted primary sources when needed. Reuse existing tools and prior evidence.
  Specify the baseline, data, metric units, direction, aggregation, budget, checkpoint
  policy and intended interpretation before looking at results. Distinguish a scientific
  endpoint from a technical check. Adopt only thresholds the approved study requires.
- Default to a single fixed seed. Propose, queue or run additional seeds, repeated seeds,
  new datasets or auxiliary experiments only on explicit request for that scope.
  Keep unrequested work out of the matrix and queue, even when capacity is idle.
- For approved execution, reuse applicable checks. For a new or changed execution path,
  verify the affected boundary with a targeted check when useful and allowed. Respect a
  direct formal-run instruction. A separate smoke run is optional unless the contract
  requires it. Inspect the launch and the earliest meaningful evidence of progress.
- Respect the assigned operator, GPU and budget. Check existing queues and peak headroom.
  Prefer resumable work and bounded recovery. New long runners should emit machine-readable
  stage, completed/total, elapsed time, throughput, ETA and recovery location. Use ETA and
  progress to choose monitoring intervals. Respect requests to stop monitoring.
- For acceptance, reconcile coverage, evaluator, primary metrics and logs with the contract.
  A new checkpoint alone needs completion and anomaly checks on a validated path. Investigate
  changed semantics or discrepancies. Record compact evidence in the existing task record.
  Keep partial, complete, evaluated and accepted states distinct.
- Delegate only when the workflow or a user request calls for it. Keep ownership and write
  boundaries explicit, preserve concurrent work and leave model selection to the runtime
  unless the user specifies it. The lead integrates results.

## Validation and Failure Taxonomy

Classify the evidence before changing course.

- **Engineering failure**: the command, data path, configuration, checkpoint,
  or artifact contract is broken. Repair the implementation or protocol before
  interpreting scientific results.
- **Optimization failure**: the intended method does not train, converge, or
  improve the fixed target under a fair protocol. Report it as a method or
  tuning failure, not automatically as a failure of the underlying idea.
- **Prototype failure**: a sound, deployable pilot misses its predeclared
  mechanism endpoint, including a negative endpoint despite a plausible
  mechanism. Report that measured benchmark endpoint, but do not infer
  impossibility or falsification of the broader mechanism.
- **Core-construct failure**: the predeclared construct-level test contradicts
  the central hypothesis under the frozen protocol. Close or narrow that claim
  unless new evidence justifies a separately approved design.
- **Inconclusive/blocked**: noisy or confounded evidence, missing support, an
  invalid protocol, or an unresolvable engineering issue prevents a gate from
  being interpreted. Do not relabel this status as a scientific failure.

Diagnostic gates can localize a failure or block a particular interpretation,
but passing one does not establish the entire scientific story. Keep the gate,
evidence, and remaining uncertainty explicit.

## Output Contract

For a substantial study, select relevant fields from [the experiment matrix](references/experiment-matrix.md).
For a small pilot, state the question, comparison, protocol, budget, endpoint and next decision.
For a continuation, report only the change, evidence and next decision. Use the user's format.

Use the in-scope project's explicit missing-value schema. If none is defined,
use `TBD (pending)`, `N/A (inapplicable)`, or `unknown (needs user input)` as
appropriate; do not force `--` or invent project facts. Keep recommendations
executable, but do not perform execution inside this skill unless the user asks
for implementation or running commands, or a still-valid prior authorization
already covers the ordinary continuation.

## Related skills

Use `research-evidence` for a needed literature audit and `search-first` for a genuinely
new tool or integration when available. Keep a local fix local.

## Failure Modes To Catch

- The idea is interesting but not falsifiable with available data or compute.
- The proposed contribution is only a presentation change, not a testable method
  or analysis difference.
- The baseline/control is missing, unfair, or weaker than the claim requires.
- The pilot experiment cannot distinguish mechanism from implementation noise.
- A run bypasses a check that the approved protocol requires.
- The story changes after seeing results without recording a clear reason.
- A continuation reopens settled decisions or asks for the entire initial
  matrix without a material change.
- Engineering, optimization, prototype, and core-construct failures are
  conflated.
- A diagnostic gate is treated as the complete scientific verdict.
- An acceptance threshold is weakened, or the primary metric/baseline is
  changed, after the outcome is visible.
- Validation expands into hash checks or endless low-impact CPU gates instead
  of reaching a feasible downstream pilot.
- A new experiment family, dataset, seed policy, or paper-only TODO is smuggled
  into an existing authorization or budget.
- Subagents receive vague tasks, overlapping write scopes, or authority to run
  long jobs without main-session acceptance.
