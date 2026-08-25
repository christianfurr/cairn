---
id: CN-017
title: Give dropped a command
status: open
priority: 2
type: bug
feature: 2026-08-24-v1
blocked_by:
files: [cairn]
acceptance: cairn drop ID sets status to dropped, so the status is reachable without hand editing a file.
assignee:
created: 2026-08-25
closed:
---

DESIGN.md lists dropped and ls, find_cycles, and blocker resolution all honour it, but no command sets it. Found while writing the test suite, which had to edit files directly to reach the state.
