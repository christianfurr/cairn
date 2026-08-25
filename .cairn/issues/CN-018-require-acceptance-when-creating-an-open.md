---
id: CN-018
title: Require acceptance when creating an open issue
status: closed
priority: 2
type: bug
feature: 2026-08-24-v1
blocked_by:
files: [cairn]
acceptance: cairn new without --acceptance either refuses or explains, so new never produces the exact issue check will complain about.
assignee:
created: 2026-08-25
closed: 2026-08-25
---

acceptance is the one field the spec calls required for open that new does not require. Defensible since check catches it, but it means the happy path creates a known-bad issue.

## Notes

- 2026-08-25 cairn new now refuses without --acceptance. A malformed field is still reported first, since it is the more specific complaint.
