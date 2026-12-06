---
id: CN-053
title: Review and integrate submissions serially
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-052]
files: [cairn, tests/test_parallel.py, tests/test_parallel_lifecycle.py]
acceptance: Two submissions are integrated one at a time only after combined checks and exact-candidate approval, with changed targets or conflicts preserving both sides and leaving tasks unfinished.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Prepare candidates in an integration worktree. Bind approval to submitted and target SHAs, reject ledger patches and unrelated dirty target code, preserve canonical ledger bytes, and never force-update. Recover Git-success/ledger-failure without applying twice; close only finalized accepted tasks.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
