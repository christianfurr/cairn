---
id: CN-064
title: Demonstrate a real reviewed agent handoff
status: open
priority: 1
type: task
feature: 2026-12-05-parallel-dashboard
blocked_by: [CN-058, CN-059, CN-063]
files: [docs/AGENT-INTEGRATION.md, docs/RELEASING.md, .cairn/features/2026-12-05-parallel-dashboard/REVIEW.md]
acceptance: An explicitly authorized real-provider run records isolated execution, actual checks, review, integration, cancellation behavior and a fresh-session handoff with unrun cases disclosed.
assignee:
created: 2026-12-06
closed:
---

Use a bounded disposable example and supported provider configuration; never request secret values in chat. Record cost as reported and distinguish fake-worker coverage from actual authentication/permission behavior. No external publication or spending beyond the run authorization.

Status: planned, not implemented. See the feature PRD, PARALLEL-AGENTS.md, DASHBOARD.md and DELIVERY.md.

## Notes

- 2026-12-06 Adapter code, fake-provider cancellation and the current assistant setup rehearsal passed. A real Codex/Claude model call was not made; billing/authentication/provider sandbox behavior remain unrun. See REVIEW.md and docs/AGENT-INTEGRATION.md.
