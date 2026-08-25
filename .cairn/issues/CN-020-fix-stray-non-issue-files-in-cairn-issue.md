---
id: CN-020
title: Fix stray non-issue files in .cairn/issues
status: closed
priority: 1
type: bug
feature: 2026-08-24-v1
blocked_by:
files: [cairn]
acceptance: A README or notes file dropped in .cairn/issues is skipped rather than breaking every read command.
assignee:
created: 2026-08-25
closed: 2026-08-25
---

## Notes

- 2026-08-25 Fixed with ISSUE_FILE_RE: load_issues skips any name that is not CN-<digits>. Before this a stray NOTES.md made ls, check, show, ready, blocked, and tree all exit 1.
