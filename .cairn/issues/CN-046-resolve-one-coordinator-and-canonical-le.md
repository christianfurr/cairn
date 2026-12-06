---
id: CN-046
title: Resolve one coordinator and canonical ledger
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-045]
files: [cairn, tests/test_parallel.py, docs/DESIGN.md]
acceptance: Two linked worktrees resolve the same Git common-directory identity and a second server cannot create a competing canonical ledger or scheduler.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Introduce explicit canonical-root registration and common-directory coordination. Separate derived private runtime manifests from Markdown project facts; validate ownership and paths, reject ambiguous roots and document independent-clone limitations.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
