---
id: CN-057
title: Review candidate changes in the dashboard
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-056]
files: [cairn, tests/dashboard-workspace.cjs, tests/test_parallel_lifecycle.py]
acceptance: A user inspects acceptance, exact diff and check evidence, requests changes or approves a tested local integration, and sees why failures or target changes block promotion.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Build a review queue around the backend submission contract. Tie decisions to hashes, distinguish unverified from passed, show scope/ledger proposals separately and preserve rejected work. Approval never means push, deployment or provider purchase.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
