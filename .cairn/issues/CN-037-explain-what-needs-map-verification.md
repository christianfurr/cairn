---
id: CN-037
title: Explain what needs map verification
status: closed
priority: 2
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-036]
files: [cairn, tests/test_map.py, skills/cairn/references/map.md]
acceptance: Map inspection lists changed or missing referenced paths since the stamp without changing the stamp or claiming that file changes prove map correctness.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Propose cairn map --changes with tracked changes and referenced-path checks, including uncommitted files and missing or unreachable stamps. Separate structural hints from semantic verification; normal content edits can invalidate a claim too. Keep manual map --stamp explicit and never rewrite map prose automatically.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
