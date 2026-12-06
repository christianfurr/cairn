---
id: CN-050
title: Preview and schedule independent tasks
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-049]
files: [cairn, tests/test_parallel_lifecycle.py]
acceptance: A selected batch starts two independent fake tasks while a dependent, claimed, overlapping-scope or resource-conflicting task waits with a specific explanation.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Start with explicit batches and max two workers, priority then ID ordering and unknown-scope sequential fallback. Normalize paths and shared-resource reservations. Slot availability and a dependency becoming ready do not independently authorize a paid run.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
