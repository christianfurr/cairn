> Implementation update: this document records the original target design. The current code,
> verified flows and deliberate limits are recorded in REVIEW.md and docs/AGENT-INTEGRATION.md.
> Real-provider and external-user evidence is not implied by deterministic test results.

# Parallel agent architecture

Proposed design. Current runtime remains single-run. No worktrees or agent processes are created
as part of planning. Read this together with DASHBOARD.md for the human control surface.

## Ownership and data model

```mermaid
flowchart TD
    U[User: scope, assign, review] --> C[One local coordinator]
    C <--> L[Canonical .cairn Markdown ledger]
    C --> S[Atomic claims and conservative scheduler]
    S --> A[Worker A: worktree and branch]
    S --> B[Worker B: worktree and branch]
    A --> R[Submitted changes and verification]
    B --> R
    R --> Q[Human review queue]
    Q --> I[One integration at a time]
    I --> T[Recheck combined code and target tip]
    T --> L
```

**Repository identity:** canonicalize `git rev-parse --git-common-dir` to identify all linked
worktrees belonging to the same repository. Store an explicit canonical ledger root chosen when
the coordinator starts. A second server for that identity attaches read-only or reports the owning
coordinator; it cannot silently become a competing scheduler. A separate clone is a separate
coordination domain and is not automatically reconciled.

**Durable project facts:** issues, dependencies, acceptance, decisions, handoff findings and
review evidence stay in `.cairn` Markdown in the canonical checkout. IDs are allocated there
under the existing mutation boundary. Workers propose new tasks or decisions; only the coordinator
allocates IDs and applies validated changes. Do not sync branch-local counters or invent per-worker
copies of the dependency graph.

**Runtime state:** use a private `<git-common-dir>/cairn/runtime/` directory for versioned run
manifests, coordinator epoch, ownership, worktree paths, base/target SHAs, process identity,
sequence numbers, scoped worker tokens and bounded event logs. Keep it out of commits and UI
exports. It may survive a restart for recovery, but deleting it cannot change issue truth or mark
work done. Missing runtime metadata means recovery is needed, not that a task is automatically
available. Reconstruct candidates from ledger status, review evidence and Git worktree/ref inventory.

**Run versus task:** keep the existing issue status vocabulary. A run may be queued, preparing,
running, stopping, interrupted, failed, awaiting review, integrating or integrated. Display those
as run states, not new stored issue statuses. A task stays in progress while its result awaits
review. Worker success or a passing isolated test is not task completion.

## Claims and stale workers

Claim atomically under canonical repository coordination: verify task exists, dependencies are
done, no active/submitted attempt owns it, and a slot is available; allocate run ID and ownership
generation; then prepare the workspace. Roll back a failed preparation without losing existing
progress. Two requests for one task must return one owner and one useful refusal.

Bind each worker request to repository identity, run ID, issue ID, coordinator epoch and claim
generation. A late result from a cancelled/replaced attempt cannot mutate the ledger or replace
a newer submission. Tokens are scoped and private, never URLs or chat-visible prompt text.

Heartbeat loss changes the display to connection lost/needs inspection. Do not give a live
worker's task to someone else based only on wall-clock age. Reassignment requires confirming the
owned process stopped and preserving its result. On coordinator restart, invalidate old sessions,
reconcile registered process groups using more than PID alone, and ask the user to recover or
stop uncertain runs. Never signal a process merely because a PID was reused.

## Worker workspaces

Create each managed worktree from an explicit recorded base commit on an owned branch such as
`cairn/run/<run-id>`, outside the primary checkout and outside the canonical ledger. Record the
real path and Git ownership; reject symlinks escaping the managed root. Use Git's worktree
commands and inspect their exit status. Existing dirty checkouts remain untouched.

Do not copy `.env`, credentials, arbitrary ignored files, node_modules, virtual environments or
large build caches from the user checkout. Use a reviewed per-project initialization recipe and
an explicit environment-variable allowlist. Report prerequisites rather than treating a fresh
worktree as ready because a directory exists. Distinct test-server ports and generated-output
directories prevent workers from fighting over services. Do not stop unrelated services.

A worktree separates tracked code changes, not filesystem privileges. Processes run under the
same user unless a separately implemented sandbox exists. The UI and documentation must not claim
that an agent cannot read or modify other accessible paths. Strong OS containment is outside this
first parallel milestone.

## Canonical ledger access from workers

Do not symlink the writable canonical `.cairn` into worker worktrees. Their tracked `.cairn`
copies are snapshots and must never become authoritative.

Register managed workers in common-directory metadata. Inside a managed worker, supported Cairn
commands resolve task/context reads through the coordinator and use scoped mutation requests
for notes, progress and proposals. Supplying an environment override alone is not a security
boundary: validate registration, epoch and token on the coordinator. A copied token for another
task cannot claim arbitrary issues or close work.

Raw worker edits to branch-local `.cairn` do not affect canonical facts. Flag them explicitly on
submission and exclude/reject them from normal code integration; show proposed ledger changes
separately for validation. A task specifically changing Cairn's ledger format uses a dedicated
review path. Do not silently drop edits while reporting the entire branch accepted.

The worker cannot close its canonical task, stamp the canonical map, allocate IDs, change
dependencies or integrate its own branch. It submits evidence/proposals. This is an application
contract, not protection against a same-user process bypassing the application.

## Scheduling policy

Start with explicit user selection, max parallelism two, and single-run fallback. The scheduler
does not start paid jobs merely because a task becomes ready. An opt-in batch contains selected
tasks, permitted provider/mode, concurrency and clearly presented budget behavior.

Eligibility requires all prerequisites complete, no active/submitted claim, a ready worker
environment, a free resource slot and no declared conflict with active work. Normalize path
scopes; detect equal files, overlapping directories and broad/shared-interface scopes. Unknown
scope defaults to sequential execution until inspected. A task may reserve an interface or test
resource even when filenames differ. File separation is a hint, not proof of semantic independence.

Show a scheduling preview: which tasks start together, which wait, why, and what must change.
Use priority then stable ID ordering, with a visible manual override that cannot bypass dependency
or ownership checks. New scope discovered during a run is reported; changes remain isolated and
must pass review even if no warning was emitted in advance.

No automatic promotion of independent-branch tasks into the canonical graph. If task B consumes
A's new API, B waits for A's reviewed integration and starts from that resulting target SHA.

## Events, cancellation and restart

Assign ordered event IDs and expose snapshot-plus-replay semantics. A reconnect fetches the
current coordinator snapshot and resumes after its last sequence. If logs were truncated or
lost, say so and render actual current state; do not invent a complete transcript. Bound memory
and disk retention. Never log environment values, tokens or credential files.

Stop a queued task without spawning it. Stop a running task through its registered owned process
group, allow a grace period, then escalate only within that group. Preserve the branch, dirty files,
verification artifacts and result status. Stopping a run never marks its task complete. A retry
creates a new attempt linked to the preserved one; it does not reset the old workspace silently.

Coordinator shutdown stops launching jobs and exposes the chosen stop/detach policy explicitly.
Initial release supports stop-and-preserve, not unattended paid execution. Restart reconciles
interrupted manifests, ownership and Git inventory before scheduling anything new.

## Submission and integration

A submission names issue/run ID, base commit, branch/head SHA, actual changed paths, proposed
ledger edits, commands with exit codes and available output/artifacts. Warn about changes outside
declared scope. Model-authored claims of success are not independently verified test results.

The review queue compares the exact submitted commit against its base. The user can request
changes, reject while preserving work, or approve integration. Approval is tied to that commit
and a proposed target tip; newer changes invalidate prior approval. It never implies a push or
deployment. Only one integration may be active for a repo identity.

Prepare the candidate in a dedicated integration worktree from the latest selected target.
Apply the worker's code-only change without altering the canonical working copy. A conflict
pauses the queue with affected files; no automatic ours/theirs policy or silent reset. A separate
explicit resolution attempt gets its own review. Two branches touching different files can still
fail combined tests; re-run relevant checks after each combined integration.

Promotion is local and explicit. Check the target tip again under an integration lock. If it
moved, rebuild/retest the candidate and obtain approval for the changed result. Refuse unrelated
dirty user code in the checked-out target and never auto-stash it. Canonical ledger-only changes
may be preserved only when the candidate does not touch those paths; snapshot their bytes and
verify they survived. If preservation cannot be established, stop and explain the conflict.

Use a fast-forward-safe promotion into the explicitly selected target; no force update. Integrate
and then write the accepted commit and verification evidence to the task/feature's existing
Markdown review or notes. Close the canonical task only after acceptance and integration succeed.
If Git promotion succeeds but ledger finalization fails, enter reconciliation with the exact
accepted SHA. Recovery checks ancestry/evidence and offers finalization; it must not apply the same
change twice or close a different attempt. Downstream tasks become eligible only after finalization.

## Cleanup

Retain failed, cancelled, rejected and unreviewed worktrees by default. List size, dirty state,
branch/head, submission links and retention choices. Before removal, verify all commits and
uncommitted/ignored user work are preserved in a recoverable location; dirty or unrecognized
work is a refusal, not a force flag. Remove only registered owned worktrees with Git's normal
operations, and handle stale metadata separately. Cleanup never removes the canonical ledger,
user branches or unowned directories. Deleting runtime metadata is not deleting project history.

## Enablement gate

Keep parallel mode disabled until fake-worker scenarios demonstrate isolation, atomic claims,
single canonical IDs, scoped/fenced reports, conflict scheduling, two-server contention, event
reconnect, cancellation, crash recovery, dirty-work preservation, target-tip races, combined-test
failure and post-promotion ledger failure. The demonstration must show a useful sequential
fallback and no lost changes. Real-provider behavior is a later explicit walkthrough, not a
substitute for these deterministic checks.
