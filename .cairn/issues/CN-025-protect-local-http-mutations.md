---
id: CN-025
title: Protect local HTTP mutations
status: closed
priority: 0
type: bug
feature: 2026-12-04-release-readiness
blocked_by: [CN-024]
files: [cairn, tests/test_http.py]
acceptance: Foreign origins or hosts, missing request tokens, invalid JSON types and oversized mutation requests are rejected without file changes or agent startup.
assignee:
created: 2026-12-05
closed: 2026-12-05
---

Validate Host against the bound local service, check Origin on browser writes, require application/json objects and a per-server random request token header. Embed the token only in the served page and never in a URL. Validate length before reading with bounded timeouts. Apply guards to every mutation route including run, stop and chats. Do not add permissive CORS. Use fake agents in HTTP tests; retain default loopback binding.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: implemented and locally validated. See the feature REVIEW.md for evidence and limitations.
