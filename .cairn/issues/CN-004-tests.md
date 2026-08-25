---
id: CN-004
title: Add a test suite for the CLI
status: open
priority: 1
type: task
feature: 2026-08-24-v1
blocked_by: [CN-002]
files: [tests/]
acceptance: Round-trip identity, dangling blocked_by, cycle detection, and id derivation each have a test that fails when its implementation is reverted.
assignee: 
created: 2026-08-24
closed: 
---

Deliberately deferred out of v1. The CLI writes to user data, so this is the highest-value follow-up, and round-trip identity is the case that matters most.
