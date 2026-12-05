---
id: CN-031
title: Add actionable setup diagnostics
status: closed
priority: 1
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-030]
files: [cairn, tests/test_doctor.py, README.md]
acceptance: Doctor reports Python, Git, ledger health, runner availability and optional skills without printing credentials or starting an agent.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Add read-only cairn doctor with human and --json output, required versus optional checks and concrete next actions. Missing Claude is optional for CLI and board workflows. Replace the unconditional director prerequisite with self-contained instructions; only use director when explicitly selected and available. Never install skills or modify instruction files implicitly.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
