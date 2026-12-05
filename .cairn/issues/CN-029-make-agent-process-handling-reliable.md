---
id: CN-029
title: Make agent process handling reliable
status: closed
priority: 1
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-028]
files: [cairn, tests/test_runner.py]
acceptance: A fake agent emitting one MiB on stderr completes and stopping or failing a run always releases its busy state and child resources.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Drain stdout and stderr concurrently with bounded retained diagnostics, parse stream records defensively and clear process state in finally. Stop the owned process group with a grace period then escalation; handle stop-before-registration races. Test errors, malformed events, first turn, resume and server shutdown. No real paid model calls in automated tests.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
