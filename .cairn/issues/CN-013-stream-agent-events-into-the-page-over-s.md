---
id: CN-013
title: Stream agent events into the page over SSE
status: open
priority: 1
type: feature
feature: 2026-08-24-v2-serve
blocked_by: [CN-010]
files: [cairn]
acceptance: POST /run spawns claude -p with stream-json output and each event reaches the page as it arrives, rendered by tool name rather than as raw JSON.
assignee:
created: 2026-08-24
closed:
---

Event taxonomy worth rendering, taken from how claudecord formats its live feed: Bash, Read, Write, Edit, Glob, Grep, WebFetch, WebSearch, Task, TodoWrite. Show the tool and its target, not the payload.
