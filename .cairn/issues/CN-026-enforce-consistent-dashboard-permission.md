---
id: CN-026
title: Enforce consistent dashboard permission modes
status: closed
priority: 0
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-025]
files: [cairn, tests/test_http.py]
acceptance: Ask mode rejects status writes on the server while edits and all enable the same supported board controls in both API and UI.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Publish explicit server capabilities for ledger writes and agent permissions. Keep --allow compatible: ask is a read-only board with an agent that cannot approve edits; edits allows ledger edits and the documented narrow agent tool set; all also enables ledger edits. UI uses capabilities rather than comparing mode strings. Check all mutation routes separately and explain disabled actions. Do not claim ask is a subprocess sandbox.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
