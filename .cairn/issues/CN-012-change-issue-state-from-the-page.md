---
id: CN-012
title: Change issue state from the page
status: closed
priority: 1
type: feature
feature: 2026-08-24-v2-serve
blocked_by: [CN-011]
files: [cairn]
acceptance: Clicking a status control writes the file through the same save path the CLI uses, and the resulting file is byte-identical to what the CLI would have written.
assignee:
created: 2026-08-24
closed: 2026-08-25
---

## Notes

- 2026-08-25 Verified byte identical: a POST from the page and cairn close produce the same file. First attempt silently wrote nothing because it assigned doc.values instead of calling doc.set, and render prefers the original raw source line.
