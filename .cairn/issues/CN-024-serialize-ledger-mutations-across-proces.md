---
id: CN-024
title: Serialize ledger mutations across processes
status: closed
priority: 0
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-023]
files: [cairn, tests/test_atomic.py, tests/test_ids.py]
acceptance: Twenty simultaneous creates receive unique IDs and concurrent notes retain every successful write without leaving a lock after failure.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Hold a repository-scoped interprocess lock over reload, ID allocation, validation and atomic replacement for every supported writer; also serialize server threads. Use OS-backed locks on supported local filesystems and release in finally. Preserve atomic writes and avoid committing lock artifacts. A CLI lock does not isolate arbitrary agent edits or different branches. Test same-title creation and killed writers as well as different titles.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
