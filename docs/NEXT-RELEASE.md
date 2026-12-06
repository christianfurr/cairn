# Parallel agents and a usable dashboard

Status: implemented locally for the task dashboard, manual/provider worker adapters, canonical
coordination, reviewed integration, context handoffs and conservative maintenance tools.
Real-provider billing/authentication and consenting-user evidence remain unrun. See the feature
REVIEW.md for actual commands/results and deliberate implementation limits. No release tag exists.

The goal is for a person to describe work, assign independent tasks to isolated agents, understand
what is happening, and review a verified combined result. The existing single-run mode remains
usable while parallel execution is developed behind an explicit feature setting.

## Scope and order

| Stage | Deliverable | Exit evidence |
| --- | --- | --- |
| 1 | Starter demo, usable task list, task actions and dashboard navigation | A new user can find, create and inspect tasks without an agent |
| 2 | Canonical ledger, claims, worktree isolation and worker bridge | Two fake workers cannot overwrite code or fork the task ledger |
| 3 | Scheduling, event recovery, cancellation and reviewed integration | Independent workers can finish; conflicts and crashes preserve all work |
| 4 | Agent controls and a review queue in the dashboard | A person can assign, monitor, stop and integrate work with clear consequences |
| 5 | Handoffs, map suggestions and safe recovery | A new session can continue and a user can inspect proposed repairs |
| 6 | Real-agent walkthrough and consenting-user pilot | Actual end-to-end behavior is demonstrated, with unrun cases disclosed |

The runtime is currently one file, so source edits to `cairn` are scheduled serially even while
the product being built will support isolated parallel workers in other repositories. Parallelism
does not eliminate semantic dependencies or integration work.

## Feature coverage

1. **Starter demo:** disposable project with a map, decisions, ready and blocked tasks, a completed
   task and a review. Show the before/after dependency flow in under five minutes. Reset only the
   selected demo directory, never the user's real ledger. No model account required.
2. **Dashboard search and filters:** search task ID/title/body; intersect status, priority, assignee
   and feature filters; explain hidden results and dependencies. Provide useful task creation,
   details, status changes and context export. Full specification: [dashboard](../.cairn/features/2026-12-05-parallel-dashboard/DASHBOARD.md).
3. **Guided handoff:** proposed `cairn handoff [ID] --format markdown|json --max-bytes N` composes
   unfinished work, blockers, existing verification, relevant context and next-ready candidates.
   It is a read-only export by default, not another copy of project state or an automatic upload.
4. **Map suggestions:** turn existing change hints into a reviewable proposal showing old/new text,
   source paths and why a claim needs checking. Missing files are evidence; inferred architecture
   is a suggestion. Apply only selected changes against the inspected map revision. A proposal
   does not stamp the whole map verified. Initial deterministic suggestions do not call an LLM.
5. **Recovery tools:** separate diagnosis/preview from explicit apply. Show affected records and
   links, preserve original bytes, detect intervening edits and stop on ambiguous renumbering.
   Multi-file repairs need a recoverable journal and restart/resume behavior, not a claim that
   several file renames are a single atomic operation. Do not guess repairs to prose references.
6. **Real-agent walkthrough:** run a bounded task through planning, isolated execution, review,
   integration and a fresh-session handoff with explicitly authorized provider use. Compare it
   with fake-worker tests; record actual provider permissions, cancellation and cost behavior.
7. **Parallel agents:** one coordinator, one canonical ledger, separate worker worktrees, atomic
   ownership, conservative scheduling, durable review evidence and serialized integration.
   Full specification: [parallel architecture](../.cairn/features/2026-12-05-parallel-dashboard/PARALLEL-AGENTS.md).

## Deliberately deferred

Distributed coordinators across machines; hosted accounts; automatic pushes, merges to protected
branches or deployments; automatic model purchases; arbitrary third-party provider plugins;
unreviewed repair; background paid runs; and autonomous conflict resolution. Worktrees separate
working copies but are not an operating-system security sandbox.

The README's setup prompt and optional Codex/Claude skill installation are available. Current
implementation requires declared concrete paths before isolated assignment, rather than inferring
an unknown scope. Dependency setup is explicit/manual; no arbitrary ignored files are copied.
Provider permissions use fixed workspace-editing modes, no enforced spending cap, and no retained
provider transcript. State events and coordinator check output are available for review.

Repair application currently covers explicit line-ending conversions with original-byte journals;
duplicate identities and ambiguous references are diagnosed for manual review, never auto-renumbered.
Cleanup removes selected clean worker directories and retains branches/candidates as recovery points.
Automated attempts are interrupted across coordinator restart; manual claims can reconnect to the
same attempt. This is local coordination, not a distributed scheduler or OS sandbox.

See the [PRD](../.cairn/features/2026-12-05-parallel-dashboard/PRD.md) and
[delivery/acceptance plan](../.cairn/features/2026-12-05-parallel-dashboard/DELIVERY.md).
