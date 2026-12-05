---
id: CN-032
title: Provide a clean user-level installation path
status: closed
priority: 1
type: task
feature: 2026-12-04-release-readiness
blocked_by: [CN-030, CN-031]
files: [README.md, site/app/sections/install.tsx, scripts/install.sh, tests/test_install.py]
acceptance: The documented install succeeds in an empty temporary user directory without sudo and can be repeated without overwriting an unrelated executable or skill.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Provide a noninteractive explicit-prefix install helper or documented equivalent: create parent directories, place a versioned executable under the chosen user prefix and print PATH instructions. Skill installation is opt-in, agent-specific and never overwrites user content blindly. Include init, first task with acceptance, ready and serve. Test spaces in paths and uninstall instructions; do not run installation into the review machine home.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
