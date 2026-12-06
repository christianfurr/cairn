---
id: CN-059
title: Export a guided next-session handoff
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-058]
files: [cairn, tests/test_next_workflows.py, skills/cairn/SKILL.md]
acceptance: A bounded Markdown or JSON handoff identifies unfinished work, blockers, existing verification and next eligible tasks with source paths while leaving source files unchanged.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Compose existing context and task state rather than creating a second durable issue store. Disclose missing or truncated evidence and active/unreviewed attempts. Default to read-only output; no automatic clipboard or model upload.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
