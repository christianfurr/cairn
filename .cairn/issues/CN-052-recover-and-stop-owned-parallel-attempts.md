---
id: CN-052
title: Recover and stop owned parallel attempts
status: closed
priority: 0
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-051]
files: [cairn, tests/test_parallel_lifecycle.py, tests/test_runner.py]
acceptance: Stopping or restarting the coordinator preserves unfinished work and reconciles owned processes before new scheduling without signalling an unrelated reused PID.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Handle queued, preparing, running and interrupted attempts, coordinator epochs, early cancellation and process-group escalation. Preserve branches, dirty files and evidence. Retry is a new attempt; no auto-reset or unattended paid resume.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
