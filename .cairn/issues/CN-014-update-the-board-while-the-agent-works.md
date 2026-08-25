---
id: CN-014
title: Update the board while the agent works
status: closed
priority: 1
type: feature
feature: 2026-08-24-v2-serve
blocked_by: [CN-013]
files: [cairn]
acceptance: An issue closed by the agent, by the CLI, or by a hand edit all reach the open page the same way within a second.
assignee:
created: 2026-08-24
closed: 2026-08-25
---

One detection path: poll .cairn modification times server side and push a change event. Three separate paths would drift.
