> Implementation update: this document records the original target design. The current code,
> verified flows and deliberate limits are recorded in REVIEW.md and docs/AGENT-INTEGRATION.md.
> Real-provider and external-user evidence is not implied by deterministic test results.

# Delivery contracts and acceptance plan

Status: initial implementation present; see REVIEW.md for actual coverage and limits. Do not implement or enable parallel execution as part of creating these
documents. All CN-042–CN-065 implementation issues remain open. The README prompt itself is
available now; demonstrating its real-agent setup flow is separate work under CN-063.

## Build order and file ownership

| Milestone | Issues | What a reviewer can assess |
| --- | --- | --- |
| Useful without an agent | CN-042–CN-045 | Disposable demo, task search/actions and coherent navigation |
| Parallel foundations | CN-046–CN-049 | Repo identity, ownership, isolated code and one canonical ledger |
| Safe orchestration | CN-050–CN-055 | Scheduling, events, stop/recovery, reviewed integration, preservation and gate |
| Human control surface | CN-056–CN-058 | Agent assignment, monitoring, review and tested dashboard usability |
| Lasting context and repair | CN-059–CN-062 | Handoff, map proposals and recoverable repair |
| Onboarding and evidence | CN-063–CN-065 | Setup prompt validation, real provider flow and consenting-user evaluation |

Runtime changes touch the single executable `cairn`, so their implementation issues are chained
to avoid competing edits. Demo fixtures can be prepared independently. CN-063 follows the demo
because both touch README; real-agent verification waits for the relevant task, dashboard and
handoff contracts. CN-065 also retains the earlier release evidence gate CN-041. These are
implementation sequencing edges, not a claim that unrelated tasks in a user's repo cannot run
at once. Keep semantic blockers distinct in the UI from temporary scheduler/file reservations.

CN-022 is the existing aggregate isolation issue. It depends on CN-055 rather than duplicating the
worktree ticket. Its original acceptance must still be demonstrated before it is closed.

## Proposed interfaces

These are design targets, not documented installed commands. Final names can be refined while
preserving a consistent CLI/HTTP contract and backward-compatible existing operations.

| Interface | Contract |
| --- | --- |
| Task queries | Existing issue listing semantics plus literal query/filter/sort projections and accurate counts |
| Task edit | Structured editable fields, record revision precondition, shared validation and conflict response |
| Task/run assignment | Explicit issue IDs, provider, permission mode, initialization recipe, scope and resource choices |
| Run snapshot | Run/issue ID, base/target SHA, state, last event, ownership uncertainty, changed paths and available actions |
| Run events | Ordered IDs, bounded replay and explicit gaps; never secret values or manufactured tool outcomes |
| Stop/retry | Owned-attempt stop-and-preserve; retry is a new fenced attempt with an explicit base |
| Submission/review | Immutable submitted SHA, paths, evidence and feedback tied to that exact revision |
| Integration | Prepared candidate plus expected target SHA; serialized local promotion after approval and successful checks |
| Handoff | Bounded Markdown/JSON with provenance, incomplete work, blockers, verification and next tasks |
| Map proposal | Expected map revision, proposed old/new text, file evidence, uncertainty and selected explicit apply |
| Repair | Read-only exact plan, content preconditions, original-byte preservation and recoverable multi-file application |

Do not overload the existing four task status values with run state. A task read projection may
include run/claim/review summaries, but durable truth must still be derivable from canonical
Markdown and accepted Git/review evidence. A deleted transient manifest never closes a task.

Extend the existing loopback HTTP token/Host/Origin protections to every new mutation. GET
endpoints are read-only. Keep run tokens private and scoped separately from the browser session.
Return an actionable conflict when a record, candidate or target changed; do not retry a mutation
blindly against a different revision. Browser controls render server-advertised capabilities.

## Representative user and agent journeys

**First-use/no-agent:** explain Cairn → choose target repo → explicit user-prefix install → doctor
and ledger setup → verified map or honest template state → create a real task or open an isolated
demo → search/details/dependencies → export context. Missing optional Claude is not a dead end.

**Parallel implementation:** user selects ready tasks → scheduler previews independent and waiting
work → user chooses permissions/resources and explicitly starts batch → coordinator claims tasks →
initializes separate worktrees → workers read canonical context and report scoped progress →
submissions enter review → user prepares and approves exact candidates → coordinator rechecks and
integrates serially → records evidence and closes accepted tasks → downstream work becomes eligible.

**Interruption:** stop/reconnect/crash → preserve owned workspace and last known state → reconcile
process identity and claim generation → inspect differences/evidence → explicit retry or review →
no silent reassignments, reset or completion.

**Fresh session:** handoff from durable records → verify map claims and unresolved blockers →
inspect current run/submission state → choose eligible work. Chat history is useful transient
context, not required for basic correctness.

## Acceptance matrix

| Scenario | Required observable outcome |
| --- | --- |
| Two same-file worker edits | Each worktree retains its own bytes; primary user code remains unchanged |
| Simultaneous assignment of one issue | One claim succeeds; the other names the current owner/conflict |
| Worker creates an issue | Proposal is allocated once by canonical coordinator; no branch-local ID wins silently |
| Worker edits local `.cairn` | Canonical ledger is unchanged and submission exposes/rejects the separate ledger edits |
| Two servers for linked worktrees | One coordinator identity, no competing scheduler or claim registry |
| Unknown or overlapping scope | Conservative sequential queue with a user-visible reason |
| Independent filenames, incompatible behavior | Combined integration checks fail and tasks stay unintegrated |
| Another task depends on a submission | It waits until review, integration and ledger finalization complete |
| Stop before spawn | No process starts; claim/workspace state is reconciled |
| Stop during work | Owned group stops, work is recoverable and task is not marked done |
| Stale worker reports after retry | Epoch/generation check rejects the stale mutation |
| Lost connection | Snapshot and ordered replay restore actual state, with log gaps disclosed |
| Coordinator restart/PID reuse | No unrelated process is signalled or task reassigned on a guess |
| Target branch changed during review | Prior approval becomes stale; candidate is rebuilt/rechecked |
| User has uncommitted code | Integration refuses to overwrite it; no automatic stash/reset |
| Git promotion succeeded, ledger finalization failed | Recovery recognizes accepted SHA and never applies it twice |
| Dirty or unowned workspace cleanup | Removal is refused until recoverability/ownership is established |
| Task changed while editing form | Conflict is visible; both current data and unsaved draft are recoverable |
| Search/filter hides a blocker | Dependency navigation reveals it; it is not misreported missing |
| Provider is absent | Tasks/Project/context work and agent setup is explained without fake live controls |
| Read-only or offline mode | Mutating controls are accurately disabled and denied server-side |
| Keyboard and narrow viewport | Main workflows complete with native activation, visible focus and no horizontal page overflow |
| Map proposal is stale | Apply refuses the changed source; verification stamp is not advanced automatically |
| Repair fails between files | Journal and originals allow inspected resume/recovery; later user edits remain intact |
| Real-provider check is unavailable | Report it unrun; fake-process success is not labelled real integration |

## Test strategy and release gates

Use deterministic temporary Git repositories, fake workers and injected failures for ownership,
filesystem, process and integration correctness. Keep existing CLI/HTTP/browser coverage. Verify
new runner processes, retained files and Git refs—not just PIDs, exit codes or screenshots.

Browser tests exercise full Tasks/Agents/Review/Project workflows, not only individual controls.
Test hostile Markdown, browser back/reload, draft preservation, actual disabled capabilities,
reconnect, keyboard-only use, 390px layout and a documented large-list interaction budget.

Parallel mode remains opt-in and off by default until CN-055 passes. User-facing assignment and
review controls must also meet CN-058 before advertising the dashboard parallel workflow.
CN-064 requires actual configured-provider behavior and explicit permission for the bounded run;
CN-065 needs real consenting users and authorized outreach. No tag, push, release or deployment
is implied by any of those local implementation checks.

## Planning validation

For this planning change, validate issue IDs, dependencies, acceptance, predicted file ownership,
links, README command names and `cairn check/cycle`. Runtime code is unchanged, so rerunning a
large application suite would not establish that these future behaviors already exist. A later
implementation review must record actual test output and distinguish passed, failed, skipped and
unrun evidence.
