---
id: CN-055
title: Gate parallel mode on isolation and recovery
status: closed
priority: 0
type: task
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-054]
files: [tests/test_parallel.py, tests/test_parallel_lifecycle.py, docs/RELEASING.md]
acceptance: A deterministic two-worker and one-waiting-task scenario passes isolation, canonical IDs, stale reports, reconnect, cancellation, crash and integration-failure checks before parallel mode can be enabled.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Keep the old single-run path as fallback. Record genuine check output and failures; include different-file semantic conflict, target movement and post-promotion ledger failure. This gate verifies application isolation, not an OS sandbox or real-provider behavior.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
