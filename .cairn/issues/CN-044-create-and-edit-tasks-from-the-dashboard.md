---
id: CN-044
title: Create and edit tasks from the dashboard
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-043]
files: [cairn, tests/dashboard-workspace.cjs]
acceptance: A user creates a valid task, edits supported fields and adds a note while an intervening file edit produces a recoverable conflict instead of lost work.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Add shared CLI/HTTP metadata mutation semantics with record revision preconditions under the ledger lock. Explain acceptance, preserve drafts on validation errors and unmodified prose on saves. Keep read-only denial server-side; never manufacture verification.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
