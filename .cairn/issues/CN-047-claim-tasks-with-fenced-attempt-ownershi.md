---
id: CN-047
title: Claim tasks with fenced attempt ownership
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-046]
files: [cairn, tests/test_parallel_lifecycle.py]
acceptance: Two simultaneous assignments create one owner and a report from a cancelled or replaced generation cannot change the task or submission.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Check readiness and claim/submission ownership atomically; bind run IDs, epochs and generations. Retain task ownership through pending review. Heartbeat expiry alone never reassigns a live task; rollback preparation failures and preserve durable evidence.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
