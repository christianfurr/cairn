---
id: CN-023
title: Reject input that cannot be read back
status: closed
priority: 0
type: bug
feature: 2026-12-04-release-readiness
blocked_by:
files: [cairn, tests/test_write_rejection.py]
acceptance: CR or LF in every scalar or list entry is rejected before writing and the ledger remains byte identical.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Update reject_unwritable for scalar and list controls; validate generated frontmatter before save. Preserve accepted hand formatting and Unicode. Cover title, acceptance, assignee, paths and unknown fields. Test both direct CLI entry and save paths; do not silently sanitize data.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
