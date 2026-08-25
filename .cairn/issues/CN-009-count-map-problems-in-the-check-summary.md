---
id: CN-009
title: Count map problems in the check summary
status: closed
priority: 3
type: bug
feature: 2026-08-24-v1
blocked_by:
files:
acceptance: cairn check reports a total that includes map problems, so the count never says 0 while the exit code says 1.
assignee: Christian Furr
created: 2026-08-24
closed: 2026-08-24
---

On a fresh init, check prints 'map: no verified_at_sha' then 'check: 0 problems in 0 issues' and exits 1. The map line is a real problem and belongs in the count.

## Notes

- 2026-08-24 A stale map now enters the problem list, so the printed count and the exit code cannot disagree.
