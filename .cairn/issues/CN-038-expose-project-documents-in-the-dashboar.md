---
id: CN-038
title: Expose project documents in the dashboard
status: closed
priority: 2
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-037]
files: [cairn, tests/test_http.py, tests/test_dashboard.py]
acceptance: A user can open MAP, decisions and a task linked PRD or review with readable keyboard navigation and cannot read outside the repository ledger.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Add read-only known-document routes and navigation, clear missing/stale/error states and a feature-to-issue link. Resolve paths under .cairn and reject traversal or escaping symlinks. Use existing text-safe rendering for untrusted Markdown, no raw HTML. Verify focus, narrow viewport, empty repo and agent-unavailable flows with browser tests. Do not add a prose editor in this milestone.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
