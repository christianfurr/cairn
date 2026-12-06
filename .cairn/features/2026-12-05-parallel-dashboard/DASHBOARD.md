> Implementation update: this document records the original target design. The current code,
> verified flows and deliberate limits are recorded in REVIEW.md and docs/AGENT-INTEGRATION.md.
> Real-provider and external-user evidence is not implied by deterministic test results.

# Dashboard product and interaction plan

Planning only. The existing board is a useful prototype, but it has no task query controls,
creation form or reviewed parallel-agent workflow. The new design must work first as a task and
project-memory tool with no configured agent.

## Product questions every screen should answer

What should I work on? What is running? What needs my input? What changed? Is the result verified?
What happens if I click this action? Put those answers above transient chat/tool chatter.

## Information architecture

```text
Cairn / repository       Connected · last sync       New task   Setup
Tasks | Agents | Review (2) | Project

Tasks
Search ID, title or notes…    Status ▾ Priority ▾ Assignee ▾ Feature ▾
5 of 24 tasks · 2 ready       Clear filters           Sort: priority
┌ Task list ────────────────────┬ Selected task ───────────────────┐
│ Ready / Active / Waiting     │ Title · priority · source path   │
│ ID · title · assignee        │ Acceptance · dependencies        │
│ Why waiting / review needed  │ Context · notes · verification    │
│                              │ Start / assign / handoff actions │
└──────────────────────────────┴───────────────────────────────────┘
```

The repository is explicit; multi-repository management is not implied. Persistent top navigation:

| View | Primary purpose | Primary action |
| --- | --- | --- |
| Tasks | Choose and manage scoped work | New task / inspect task / start or assign |
| Agents | Monitor owned attempts and queued work | Assign selected tasks / inspect / stop |
| Review | Decide whether submitted work is acceptable | Inspect diff and checks / request changes / integrate |
| Project | Read map, decisions, PRDs/reviews and setup health | Open source / copy context / inspect refresh proposal |

Separate a task's issue status, derived dependency eligibility and its run state. A task with a
finished agent awaiting review is not presented as completed or newly ready. A task waiting for
a dependency differs from one waiting for an agent slot, a resource or a review decision.

## Tasks: finding work

- Case-insensitive literal ID/title/body search with visible query and a clear button. Search
  text, status, priority, assignee and feature filters intersect rather than resetting each other.
- Views All, Ready, In progress, Waiting and Done are projections over canonical data. Counts
  distinguish total records, matching records and eligible unclaimed work. Display `5 of 24`;
  do not imply a filtered subset is the whole repository.
- Stable priority then ID sorting by default. Keep the selected task visible through updates.
  If a selection no longer matches, explain that it moved out of view and provide Show task.
- Put view/query/selected ID in a stable local URL so back/forward, reload and deep links work.
  Do not put tokens, model prompts or private context into URL parameters.
- A dependency link opens its task. When it is outside the filter, reveal it with an explicit
  temporary view or clear-filter option. Never show a blocker as missing merely because hidden.
- For a 1,000-task test fixture, input and selection remain responsive and no full ledger reread
  occurs on every keystroke; measure a defined local interaction budget before choosing indexing.

## Task creation, details and editing

Creation asks for title and testable acceptance first; optional priority/type/feature, files and
dependencies stay progressively disclosed. Inline validation uses the same rules as the CLI.
No lost form input after a server error. Clear success selects the new task and updates counts.

Details show acceptance before chat. Include full context, assignee, affected files, blocker chain,
notes, source Markdown path, current run/submission and verification. Actions are named for intent:
Start, Assign agent, Close after verification, Drop, Reopen, Add note, Copy context, Prepare handoff.
Explain disabled actions beside the control; do not hide the reason in a tooltip alone.

CLI/HTTP actions share semantics. Use the record revision read by the form as a precondition.
An intervening external edit returns a conflict and comparison/reload choices; never silently
overwrite new content. An active owned task cannot be manually closed behind an integrating run.
Completion asks for/links existing evidence instead of pretending every closed task was tested.
The product may permit manual completion with an explicit unverified label; it must not manufacture
test output or an agent result.

Add-note and structured task metadata editing are in scope. A general Markdown prose editor,
bulk delete and drag-to-status interaction are deferred until conflict/error behavior is reliable.
All supported edits preserve unmodified fields and prose and remain visible as normal file diffs.

## Agents: assigning and monitoring parallel work

Entry starts from selected ready tasks, not an empty prompt demanding the user invent orchestration.
The assignment sheet shows provider availability, permission mode, concurrency (initially max two),
resource prerequisites, exact tasks, declared scopes and budget behavior. Preview which tasks run
together and which wait. User explicitly starts the batch; a page load or dependency closure does
not authorize paid execution.

Show a compact attempt row/card: task, agent/provider, queued/running/review/failed state, elapsed
time, last event, known changed files, reported cost or unavailable, and Stop/View controls.
Provider costs can arrive late; show estimate/report provenance, not a guaranteed hard cap when
the adapter cannot enforce it. Do not infer progress percentages from token/tool-event counts.

Each attempt opens details with scope, base commit, worktree, bounded event timeline, actual tool
outcomes, test evidence and next required action. Distinguish a requested tool call from its result.
Collapse repetitive logs; retain errors and user decisions. Link a submission to Review.

Stop says `Stop and preserve work`, shows Stopping until the owned process is confirmed stopped,
then shows Interrupted plus Inspect/Retry choices. Retry creates a new attempt and explains what
context/base it uses. Cancel queued work without creating a process. Do not offer an unsupported
Pause button. Confirmation is reserved for a concrete destructive or materially broader action,
not every routine click.

## Review: the main human decision point

Each pending submission shows task/acceptance, base and submitted SHA, actual changed paths, scope
warnings, proposed ledger edits, check commands/status and the selected integration target.
Raw source diff is readable with whitespace and binary/untracked limitations disclosed. No fake
file preview for an artifact the server cannot safely read.

Actions:

1. **Request changes:** record feedback against the exact submission; retain its branch and evidence.
2. **Reject and preserve:** remove it from the integration queue while retaining recoverable work.
3. **Prepare integration:** apply into an isolated integration candidate and run the required checks.
4. **Approve integration:** approve the exact tested candidate and target tip, then perform the local
   safe promotion. Label the target branch explicitly; this never means push or deploy.

A check failure, changed target tip, dirty user code or content conflict disables promotion and
explains the next action. A conflict lists files and preserves both sides. Provide a separate
resolution task/attempt rather than choosing ours/theirs automatically. After integration, show the
accepted SHA, evidence and which tasks are newly eligible. A worker exit code zero alone cannot
light up a Verified or Done badge.

## Project and first-run setup

Project organizes Map, Decisions, Features/PRDs, Reviews and Health. Render source text safely,
preserve navigation context, show paths and provenance, and connect features back to tasks.
Read-only viewing is useful without an agent. Project health comes from the same doctor/check
contract as the CLI. Show optional versus required capabilities distinctly.

First run offers Open demo, Initialize this repository or Open existing ledger as appropriate.
Initializing preserves existing records and labels the map as a template. Do not silently fill it
with guessed architecture. The agent-assisted README prompt explains, inspects, installs and
verifies existing capabilities before claiming setup complete. It never advertises this plan's
parallel commands as already installed.

Refresh proposals have old/new text, file evidence, confidence limits and selective Apply controls.
Repair preview lists impacted links, originals/backup location and unresolved ambiguities. Project
health errors link directly to the affected record or diagnostic, not an unexplained red badge.

## States and recovery

| State | Screen behavior | Available next action |
| --- | --- | --- |
| No tasks | Explain the first useful task and show a short form | Create task / open demo |
| No search matches | Keep query/filter chips visible | Clear individual filter / clear all |
| Read-only mode | Explain why edit/run actions are disabled | Read, search, copy context; deliberately change mode when supported |
| No provider | Task board and project docs remain usable | Setup instructions / CLI handoff |
| Invalid Markdown | Show source path and useful diagnosis | Inspect record / repair preview; no silent deletion |
| Offline/reconnecting | Show last successful sync and stale state | Retry; disable mutating actions until refreshed |
| Another coordinator owns repo | Name the configured local session without leaking tokens | Attach or inspect; no competing scheduler |
| Unknown worker state | Preserve last known state and uncertainty | Reconcile / stop-and-preserve; no automatic reassignment |
| Conflicting tasks selected | Explain overlapping scope or unmet prerequisites | Queue sequentially / revise scope |
| Submitted but unverified | Awaiting review, no completed badge | Inspect diff and checks |
| Integration succeeded, ledger write failed | Explicit reconciliation state | Verify accepted SHA and finalize; no duplicate integration |

## Accessibility, responsiveness and behavior tests

Use semantic controls, visible focus, labelled inputs, non-color-only states and keyboard-accessible
tabs, filters, dialogs and menus. Enter/Space activate focused controls; global shortcuts do not
steal typing or native activation. Escape closes a dialog and restores focus. Announce save/error
results and significant run transitions without announcing every streamed token.

At 390px use one primary view and a full-width details sheet; do not shrink three desktop columns.
Keep selected task and filter state through rotation/navigation. Provide readable long paths,
large diffs and empty/error states. Respect reduced motion and contrast.

Browser acceptance must cover no-agent setup, empty demo, create/search/filter/edit conflicts,
deep-link/back behavior, task dependency navigation, keyboard-only interaction, read-only denial,
two fake workers plus one queued conflict, stop/retry, reconnect, failed checks, safe integration,
mobile width and safe rendering of hostile Markdown. Prototype the fixture flows before visual
polish; never display fabricated live runs to make a screenshot look populated.
