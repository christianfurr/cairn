---
id: CN-002
title: Build the cairn CLI as one dependency-free Python file
status: closed
priority: 0
type: feature
feature: 2026-08-24-v1
blocked_by: []
files: [cairn]
acceptance: Every command in the spec runs end to end on real files, and reading an issue then writing it back unchanged produces byte-identical output.
assignee: Christian Furr
created: 2026-08-24
closed: 2026-08-24
---

Round-trip byte-identity is the property everything else rests on. A parser that silently reformats a file it did not understand is worse than one that refuses.

## Notes

- 2026-08-24 Round trip verified byte identical across all 8 hand-written issues. Cycle detection, dangling refs, and every mutation command tested by the director.
