---
id: CN-034
title: Reconcile release documentation with tested behavior
status: closed
priority: 1
type: task
feature: 2026-12-04-release-readiness
blocked_by: [CN-033]
files: [README.md, site/app/sections/whats-not-built.tsx, .cairn/MAP.md, skills/cairn/SKILL.md, docs/DESIGN.md]
acceptance: Readme, site, skill and map agree on test commands, supported platforms, permissions, installation and single-run limitations.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Remove the false no-tests claim, document recovery and the narrow frontmatter subset, clarify the map is a navigation aid and not guaranteed current memory. Verify map claims before stamping it. Link the release roadmap and note cross-branch sequential-ID limitations. Include supported-agent boundaries without claiming untested integrations.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
