---
id: CN-021
title: Show tool outcomes, not just attempts, in the feed
status: closed
priority: 1
type: bug
feature: 2026-08-24-v2-serve
blocked_by:
files: [cairn]
acceptance: A denied tool call renders differently from a successful one, so the feed cannot imply work happened that did not.
assignee:
created: 2026-08-25
closed: 2026-08-25
---

render_event only reads assistant tool_use blocks, which are requests. The matching tool_result arrives in a later user message carrying is_error, and that is what says whether the call ran. During the site update run 14 Bash calls rendered identically whether or not the permission layer allowed them, which made the feed unable to answer the one question it existed to answer.

## Notes

- 2026-08-25 Each tool row now carries its id and a matching outcome event says whether it ran, with the reason on failure. Verified in the browser: ran renders green, failed renders brick with the server's reason, and a call with no outcome yet renders pending.
