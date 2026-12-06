---
id: CN-039
title: Make agent setup explicit and portable
status: open
priority: 3
type: feature
feature: 2026-12-04-release-readiness
blocked_by: [CN-038]
files: [skills/cairn/SKILL.md, README.md, docs/AGENT-INTEGRATION.md]
acceptance: Claude and one additional supported agent each complete the documented context-to-task handoff without Cairn modifying their instruction files.
assignee:
created: 2026-12-05
closed:
---

Begin with CLI plus portable context rather than a general subprocess adapter framework. Document explicit user installation per agent and executable provenance. Verify against installed tools before making support claims; mark unavailable integrations unverified. Defer additional dashboard launch providers until pilot demand, authentication, permissions and cancellation contracts are defined.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: partially implemented; outstanding evidence is listed in Notes.

## Notes

- 2026-12-05 Portable CLI context and agent integration documentation are implemented. No real Claude or second-provider handoff was run; the acceptance is not yet met.
- 2026-12-06 Codex and Claude adapters plus explicit user-skill installation are now implemented. Native live-provider handoffs remain unrun; current-assistant setup rehearsal is distinct from those external adapters.
