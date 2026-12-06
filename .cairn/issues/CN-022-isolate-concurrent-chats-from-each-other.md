---
id: CN-022
title: Isolate concurrent chats from each other
status: closed
priority: 1
type: task
feature: 2026-08-24-v2-serve
blocked_by: [CN-055]
files: [cairn]
acceptance: Two chats writing the same file cannot lose each other's work.
assignee:
created: 2026-08-25
closed: 2026-12-06
---

Every chat shares one working tree, so two runs touching one file will clobber each other. The page now warns with a collision event, which makes the hazard visible but does not remove it. A git worktree per chat is the principled fix and it is not free: each worktree gets its own .cairn, which fragments the ledger the whole tool is built around. Decide that tradeoff before building it.

## Notes

- 2026-12-06 Parallel isolation is now planned in .cairn/features/2026-12-05-parallel-dashboard/PARALLEL-AGENTS.md. CN-046 through CN-055 implement its foundations and deterministic gate. The current single-run mode remains unchanged; this umbrella stays open until the gate meets its acceptance.
- 2026-12-06 This remains an umbrella acceptance/evidence task. Implement CN-046 through CN-055 instead of starting a competing independent change to cairn under this ticket.
- 2026-12-06 Isolation gate implemented: managed workers have separate worktrees; overlapping scopes queue; code-only submissions require exact checked-candidate approval. Deterministic tests cover preservation, stale reports, combined results, changed targets and post-promotion ledger reconciliation. Legacy chats remain single-run; worktrees are not an OS sandbox.
