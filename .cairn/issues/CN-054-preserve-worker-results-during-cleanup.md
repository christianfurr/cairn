---
id: CN-054
title: Preserve worker results during cleanup
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-053]
files: [cairn, tests/test_parallel.py]
acceptance: Cleanup refuses dirty or unrecognized worktrees and removes only explicitly selected owned resources after verifying recoverable commits and uncommitted or ignored work.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Expose inventory and retention choices for failed, cancelled, rejected and accepted attempts. Use Git worktree operations, preserve original paths and evidence, and never equate deleting coordination metadata with deleting project history.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
