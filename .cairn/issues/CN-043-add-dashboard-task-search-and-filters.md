---
id: CN-043
title: Add dashboard task search and filters
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by:
files: [cairn, tests/dashboard-workspace.cjs]
acceptance: Search and intersecting status, priority, assignee and feature filters produce stable counts, shareable local view state and an explicit no-results view.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Use canonical task data and consistent literal search semantics. Add stable sorting, filtered/total counts, selection preservation and dependencies visible outside the selected filter. Cover a 1000-task fixture with measured interaction behavior.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
