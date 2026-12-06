---
id: CN-058
title: Verify usable dashboard flows
status: closed
priority: 1
type: task
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-057, CN-063]
files: [tests/dashboard-smoke.cjs, tests/dashboard-workspace.cjs, README.md]
acceptance: Keyboard-only and 390px browser tests complete no-agent setup, task creation, filtering, conflicting edit recovery, assignment, reconnect and reviewed integration with accurate empty and error states.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Exercise semantic controls, focus restoration, deep links/back behavior, non-color states, reduced motion, stale/offline data and hostile Markdown. Record a small task-based usability rehearsal before visual polish; do not count screenshots alone as flow validation.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
