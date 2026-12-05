---
id: CN-027
title: Share status transitions between CLI and dashboard
status: closed
priority: 1
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-026]
files: [cairn, tests/test_transitions.py, tests/test_http.py]
acceptance: Equivalent CLI and HTTP start, close, drop and reopen operations produce byte-identical issue files including assignment and dates.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Extract a shared transition helper called inside the mutation lock. Define dropped and closed as dated completion states; apply the existing git identity rule to start. Missing identity returns an actionable error without partial changes. Test repeat transitions and reopen behavior while preserving prose and unknown fields.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
