---
id: CN-062
title: Apply explicit recoverable ledger repairs
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-061]
files: [cairn, tests/test_next_workflows.py]
acceptance: An explicitly selected repair preserves originals and either completes verified changes or resumes recovery after an injected interruption without overwriting intervening user edits.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Use a recoverable multi-file journal and expected-content checks under canonical coordination. Record progress and clear recovery guidance; do not claim multi-file atomicity from individual atomic replacements. Refuse automatic rollback over later edits.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
