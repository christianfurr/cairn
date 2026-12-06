---
id: CN-060
title: Preview map refresh suggestions
status: closed
priority: 2
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-059]
files: [cairn, tests/test_next_workflows.py]
acceptance: A user compares a map proposal with its source evidence and applies selected changes only against the inspected revision without automatically stamping unverified claims.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Extend existing path-change hints with deterministic removals/path suggestions and explicit uncertainty. LLM-assisted prose is optional future work. Detect stale proposals and preserve user edits; applying an edit is not verifying the whole map.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
