---
id: CN-006
title: Write the README with a banner
status: closed
priority: 2
type: task
feature: 2026-08-24-v1
blocked_by: [CN-002, CN-003, CN-005]
files: [README.md, assets/banner.html, assets/banner.png]
acceptance: The README documents commands that actually exist, and the banner renders at 1280x640 without a headless browser at read time.
assignee: 
created: 2026-08-24
closed: 2026-08-24
---

Blocked on the others because a README describing commands that do not exist yet is how documentation starts lying.

## Notes

- 2026-08-24 Banner is rendered from assets/banner.html by headless Chrome, so it has an editable source.
