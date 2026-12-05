---
id: CN-041
title: Verify the single-run alpha release gate
status: open
priority: 1
type: task
feature: 2026-12-04-release-readiness
blocked_by: [CN-031, CN-033, CN-034]
files: [.cairn/features/2026-12-04-release-readiness/REVIEW.md, docs/RELEASING.md]
acceptance: A review records current passing safety, installation, runner and website checks plus explicit untested limitations before any alpha tag is proposed.
assignee:
created: 2026-12-05
closed:
---

Rerun the original failure reproductions as regression tests, record commands and actual results, verify clean-machine quickstart and inspect diff scope. Require original CLI suite plus new behavior suites, no unexplained failed checks and no silent skips. Confirm website production rendering after network configuration is applied. Publishing a tag or release is a later explicit action, not part of this planning task.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: partially implemented; outstanding evidence is listed in Notes.

## Notes

- 2026-12-05 Local review evidence is recorded in REVIEW.md: 154 Python tests, headless browser flows and production website checks pass. Remote CI matrix and real-provider evidence are unrun; no tag or release was published.
