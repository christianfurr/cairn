---
id: CN-016
title: Make map staleness mean something
status: closed
priority: 1
type: bug
feature: 2026-08-24-v1
blocked_by:
files: [cairn]
acceptance: cairn check reports the map as a problem when files have been added or removed since verified_at_sha, and stays quiet when only file contents changed.
assignee: Christian Furr
created: 2026-08-24
closed: 2026-08-25
---

map_freshness returns stale only when verified_at_sha is missing or unresolvable, so any distance from HEAD is informational and the staleness check almost never fires. A raw distance threshold would cry wolf, since a map can stay accurate across many commits that changed no structure. Added or deleted files are the signal that actually invalidates a navigation map, so use git diff --name-status and look for A and D entries.

## Notes

- 2026-08-25 Staleness is now driven by files appearing or disappearing since the stamp, via git diff --diff-filter=AD, rather than by raw commit distance. Distance alone would fire on every commit and train people to ignore it.
