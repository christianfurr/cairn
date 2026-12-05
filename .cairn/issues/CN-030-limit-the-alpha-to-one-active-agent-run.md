---
id: CN-030
title: Limit the alpha to one active agent run
status: closed
priority: 0
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-029]
files: [cairn, tests/test_runner.py, README.md]
acceptance: A second run targeting the same repository is refused with a useful busy message until the active runner releases its repository lock.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Preserve multiple conversations but permit one active repo runner, including across server instances. Use a runner lock distinct from short-lived ledger mutation locks so the active agent can invoke the CLI. Refuse before starting a subprocess. This mitigates CN-022 for alpha but does not close its separate-worktree isolation acceptance or protect against external editors.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
