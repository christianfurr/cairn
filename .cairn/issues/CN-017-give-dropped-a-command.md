---
id: CN-017
title: Give dropped a command
status: closed
priority: 2
type: bug
feature: 2026-08-24-v1
blocked_by:
files: [cairn]
acceptance: cairn drop ID sets status to dropped, so the status is reachable without hand editing a file.
assignee:
created: 2026-08-25
closed: 2026-08-25
---

DESIGN.md lists dropped and ls, find_cycles, and blocker resolution all honour it, but no command sets it. Found while writing the test suite, which had to edit files directly to reach the state.

## Notes

- 2026-08-25 cairn drop <id> now sets status dropped and stamps the closed date.
