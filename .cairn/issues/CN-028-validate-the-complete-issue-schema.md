---
id: CN-028
title: Validate the complete issue schema
status: closed
priority: 1
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-027]
files: [cairn, tests/test_check.py, docs/DESIGN.md]
acceptance: Check exits nonzero with file-specific diagnostics for missing required fields, invalid IDs, enums, priorities or calendar dates and never repairs files silently.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Validate records against the documented storage format, not only CLI flags. Accept documented optional and unknown fields for round-trip compatibility. Check filename identity, required strings, priority range, enum vocabulary and actual dates. Report multiple independent semantic errors when parseable; a malformed file remains a clear diagnostic rather than a traceback. Define title limits explicitly in the spec.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
