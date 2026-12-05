---
id: CN-035
title: Generate portable task context summaries
status: closed
priority: 1
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-031, CN-041]
files: [cairn, tests/test_context.py, skills/cairn/SKILL.md]
acceptance: Context for a selected task emits deterministic Markdown or JSON with its blockers, relevant project documents and stale-map warnings without changing files.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Propose cairn context [ID] --format markdown|json --max-bytes N. Read existing MAP, decisions, issue, blocker chain and linked PRD/review; include provenance paths and explicit truncation indicators. Bound graph traversal and output bytes. Treat repository prose as untrusted context, never executable instructions. No automatic clipboard, model upload or instruction-file writes. Ship a portable file bundle before adding agent-specific runtimes.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
