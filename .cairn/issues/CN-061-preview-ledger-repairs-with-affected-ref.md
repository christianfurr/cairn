---
id: CN-061
title: Preview ledger repairs with affected references
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-060]
files: [cairn, tests/test_next_workflows.py]
acceptance: Repair preview lists exact proposed changes, affected records, preserved originals and unresolved ambiguities without modifying files.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Cover parser-safe fixes and duplicate IDs with dependency references; distinguish structured references from ambiguous prose. Never guess a renumbering or report an incomplete reference scan as complete. Include a current-content precondition for later apply.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
