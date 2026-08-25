---
id: CN-015
title: Degrade honestly when claude is not on PATH
status: closed
priority: 2
type: task
feature: 2026-08-24-v2-serve
blocked_by: [CN-013]
files: [cairn]
acceptance: With claude absent the board still reads and writes, and the prompt box explains why it is disabled instead of failing silently.
assignee:
created: 2026-08-24
closed: 2026-08-25
---

## Notes

- 2026-08-25 Verified with claude removed from PATH: the API reports it unavailable, POST /run returns 409 with the reason, and writes still work.
