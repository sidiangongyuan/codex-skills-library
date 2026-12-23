---
name: search-first
description: Choose between local reuse, a maintained dependency and a small custom implementation for a new capability. Skip routine fixes with an established solution.
license: MIT
---

# Reuse and implementation choices

Start with the concrete missing behavior. Inspect the closest working code, tests,
dependency constraints and available tools. Reuse the existing implementation when
it meets the need. For a known defect, repair the affected path directly.

## When outside evidence changes the choice

- For unfamiliar APIs or version-sensitive behavior, check the matching official
  documentation and the version actually installed. For a new dependency, check
  maintenance, license, compatibility, privacy, operating cost and the size of
  the integration. Use primary sources and describe any gap in coverage.
- For research novelty, paper comparisons or a citation audit, use
  `research-evidence`. Keep unpublished names, inputs and results out of external
  queries. Respect closed-material and offline requests.
- Prefer direct reuse or a small adaptation when it fits. Choose a local solution
  when a new dependency would add more cost or complexity than it saves.
  Explain the decisive tradeoff only when it matters to the user.

## Scope

An advisory request ends with the recommendation. In approved implementation work,
make only necessary project-scoped changes within budget. Obtain authorization for
new external side effects, system-wide changes or a material expansion. Verify the
affected behavior with the smallest informative check. Delegate only within the
active assignment and permitted inputs.
