# Parallel agents, human review and usable project handoffs

**Goal:** let a person coordinate independent coding tasks through a useful local dashboard while
keeping each worker's code isolated and all project memory in one authoritative Markdown ledger.

**Acceptance:** in a disposable repository, two workers implement independent tasks in separate
worktrees, a third conflicting task waits with an explanation, the user reviews and integrates
results one at a time, and a new session receives the correct remaining work without lost files,
duplicate claims, forked issue IDs or falsely closed tasks.

## Current and proposed behavior

Baseline: single active runner, ledger write locks, issue CLI, read-only context/search/map hints,
basic task board and project document viewer. Development baseline was `b59733f`; subsequent code is validated in REVIEW.md.

Proposed: richer dashboard, atomic task ownership, managed worker worktrees, canonical-ledger
bridge, scheduler, run lifecycle, review/integration queue, handoff export, map proposals and
recoverable repairs. These commands and endpoints are now implemented within the explicit scope/limits in REVIEW.md.

## Scope boundary

In: the seven feature areas in [the release overview](../../../docs/NEXT-RELEASE.md), local
coordinator and local Unix Git worktrees, two-worker initial parallel mode, manual task assignment,
explicit run permission/budget settings, review before integration, and deterministic fake-worker
tests before real paid execution. Keep the existing one-worker workflow as the default fallback.

Out: background spending, cross-machine scheduling, automatic main-branch publication, arbitrary
provider adapters, multi-user authorization, a hosted service, guaranteed sandbox containment,
automatic conflict resolution and unreviewed ledger repair.

## Constraints

- Preserve Markdown as the only durable source of project facts. Derive status projections from
  it; runtime manifests are coordination/recovery metadata, not a second issue database.
- Keep the installed Python CLI standard library only and the dashboard usable without a model.
- Never write to `CLAUDE.md`, `AGENTS.md` or other always-loaded instruction files.
- One coordinator owns a Git common-directory identity and one configured canonical ledger.
- Never silently reuse a dirty worktree, copy arbitrary secrets, discard user changes, expire a
  live worker's claim, force-reset a branch or mark an unintegrated result complete.
- The current single-run limit is lifted only for explicitly managed isolated workers after
  integration/cancellation/recovery checks pass. Raising a concurrency constant is insufficient.

## Linked specifications

- [Parallel architecture and failure handling](PARALLEL-AGENTS.md)
- [Dashboard UX, actions and accessibility](DASHBOARD.md)
- [Delivery sequence and acceptance scenarios](DELIVERY.md)

## Issue order

CN-042 demo; CN-043 task queries; CN-044 task actions; CN-045 dashboard navigation;
CN-046 canonical identity; CN-047 claims; CN-048 worktrees; CN-049 ledger bridge;
CN-050 scheduling; CN-051 events; CN-052 cancellation/recovery; CN-053 integration;
CN-054 preservation/cleanup; CN-055 parallel gate; CN-056 agent controls;
CN-057 review queue; CN-058 dashboard usability gate; CN-059 handoff;
CN-060 map proposals; CN-061 repair preview; CN-062 repair application;
CN-063 agent onboarding; CN-064 real-agent walkthrough; CN-065 final demo/pilot evidence.

CN-022 remains the existing umbrella rather than a duplicate implementation ticket. Its completion
depends on the parallel gate, CN-055. Do not close any issue merely because this plan exists.
