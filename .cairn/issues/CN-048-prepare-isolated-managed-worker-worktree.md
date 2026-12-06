---
id: CN-048
title: Prepare isolated managed worker worktrees
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-047]
files: [cairn, tests/test_parallel.py]
acceptance: Two fake workers edit the same tracked path in different managed worktrees without altering each other or dirty user code in the primary checkout.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Record base SHA, branch and real path; refuse unsafe reuse. Initialize dependencies through an explicit recipe without copying arbitrary ignored files or credentials. Allocate separate test ports/output paths and clean failed partial preparation safely.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
