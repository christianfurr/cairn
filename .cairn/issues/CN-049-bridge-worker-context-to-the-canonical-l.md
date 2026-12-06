---
id: CN-049
title: Bridge worker context to the canonical ledger
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-048]
files: [cairn, tests/test_parallel_lifecycle.py, skills/cairn/SKILL.md]
acceptance: Workers read the canonical task and submit scoped notes or proposals while branch-local ledger edits neither allocate canonical IDs nor silently enter code integration.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Detect managed worktrees from validated registration and use scoped coordinator requests. Do not symlink the writable ledger. Fence task and epoch access; reject worker completion or map stamping and expose proposed ledger edits for review.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
