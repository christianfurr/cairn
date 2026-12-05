---
id: CN-036
title: Search project memory from the CLI
status: closed
priority: 2
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-035]
files: [cairn, tests/test_search.py, README.md]
acceptance: Search returns deterministic path and line matches across supported Cairn records with limits and JSON output while skipping paths outside the ledger.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Propose cairn search QUERY --kind issues|map|decisions|features|all --limit N --json. Use a stdlib scan, literal matching initially and stable ordering; no persistent search index. Follow no escaping symlinks and do not search .env or arbitrary repository content. Empty/no-match output has documented machine-readable semantics.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
