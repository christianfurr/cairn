---
id: CN-056
title: Assign and monitor agents in the dashboard
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-055]
files: [cairn, tests/dashboard-workspace.cjs]
acceptance: A user previews and explicitly starts an eligible batch, sees each actual attempt and queue reason, and can stop-and-preserve or retry without fabricated progress or hidden paid runs.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Build the Agents view and assignment sheet: tasks, scope, provider availability, permissions, concurrency, budget behavior and environment readiness. Use current state and bounded events; explain unavailable costs and connection uncertainty. Do not expose unsupported Pause controls.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
