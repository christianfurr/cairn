---
id: CN-051
title: Replay run events after reconnect
status: closed
priority: 1
type: feature
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-050]
files: [cairn, tests/test_parallel_lifecycle.py]
acceptance: A disconnected client reloads an authoritative run snapshot and ordered retained events without duplicate terminal states or claiming that truncated logs are complete.
assignee:
created: 2026-12-06
closed: 2026-12-06
---

Assign event sequence IDs, bounded retention and snapshot/replay contracts. Separate requested tools, results and coordinator-verified checks. Never log secrets or treat transient chat as durable project truth.

Status: implemented for the documented initial scope and locally validated; see REVIEW.md for evidence and deliberate limits. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.
