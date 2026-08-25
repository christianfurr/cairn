---
id: CN-019
title: Confirm an agent can move issues under edits permission
status: open
priority: 1
type: task
feature: 2026-08-24-v2-serve
blocked_by:
files: [cairn]
acceptance: A run started from the page with --allow edits closes an issue by editing its markdown, with no shell access.
assignee:
created: 2026-08-25
closed:
---

Untested. Under --allow edits the agent can Write files but Bash needs approval and is denied, so it cannot use the CLI. Because issues are markdown it should be able to edit state directly, which would be a real advantage of the storage choice. The one attempt failed on a bad prompt: shell was forbidden and the session had no Glob or LS tool, so it never located the file. Retry with the filename supplied.
