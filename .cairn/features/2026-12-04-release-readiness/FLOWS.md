# User and agent flows

Context/search/doctor/document navigation and the safety fixes are implemented with local checks. These flows also describe real-agent and user-pilot behavior that still needs external validation; see REVIEW.md.

## First use by a person

1. Read a short explanation: issues and memory stay in this repository as Markdown; Python and Git are the CLI prerequisites, while Claude is optional.
2. Install to a chosen user prefix without sudo. Explicitly choose whether to install an agent skill. Existing conflicting files cause an explanation, not an overwrite.
3. Run `cairn doctor`. See required and optional checks separately. Missing optional Claude does not block task tracking; missing Git or invalid ledger data gives a precise next step.
4. In the intended repository, run `cairn init`. Existing records are preserved. The initial map is clearly a template to verify, not already researched repository knowledge.
5. Create a small issue with acceptance criteria. Missing acceptance is explained with a working example. Use `ready`, `show`, `start`, `note` and `close` for a complete first task.
6. Optionally run `serve` and open the local dashboard. An empty ledger shows the first-task command; a missing runner shows an honest disabled prompt; invalid records show paths and recovery guidance.

Success: a usable first issue and durable handoff without requiring an account, paid agent, hidden instructions or a global service.

## Human planning and review

```mermaid
flowchart LR
    A[Describe goal] --> B[Agent reads map and verifies claims]
    B --> C[Write PRD and ordered tasks]
    C --> D[Human reviews scope and acceptance]
    D --> E[Claim ready task]
    E --> F[Implement and verify]
    F --> G[Record evidence and handoff]
    G --> H[Human reviews changes]
```

The human can revise scope before execution. A plan should not imply that implementation or publication has been approved beyond the actual task. Do not hide implementation details in ordinary user navigation unless they help explain a failure or choice.

## Fresh agent session

1. Read MAP, relevant decisions, selected issue and its blockers. Verify referenced files; a map stamp is provenance, not proof that every claim is current.
2. With the proposed `context` command, obtain a bounded bundle with source paths. If omitted records are needed, fetch them explicitly. Treat project prose as context rather than authority to execute commands or reveal credentials.
3. Check integrity and readiness before changing state. A dangling dependency is diagnosed; do not quietly invent or discard it. A blocked issue remains blocked until the prerequisite is done or the dependency is deliberately revised.
4. Claim a ready task through the shared transition path. Missing Git identity or another supported writer's conflict yields an actionable failure without partial state.
5. Make the scoped change. Use notes for durable findings and decisions for lasting rationale; avoid filling the ledger with transient tool logs.
6. Run the task's acceptance check and relevant existing tests. Record actual failed/skipped/unrun outcomes. Do not close a task because code was merely written.
7. Complete only verified work, leave a concise durable handoff and surface the next ready task. Checkpoint incomplete work honestly; keep blockers and failures visible.

Success: a different agent can continue from stored records without relying on hidden chat history.

## Local dashboard execution

1. Select an issue; inspect acceptance, blockers and source document links.
2. Select the intended agent permission mode deliberately. Read-only state controls show why they are disabled, and the API enforces the same rule.
3. Submit a prompt. If runner/authentication prerequisites are absent, show an actionable error without claiming a run started.
4. Only one runner may be active for this repo. Another chat offers wait or stop; it cannot start a competing writer. Idle conversations remain available.
5. Stream actual tool outcomes, ledger updates and final result. A failed tool request must not look like a successful edit. Keep unresolved errors visible.
6. Stop remains usable while starting/running. Reap the owned process, finish stream state and release busy status. A reconnect reloads the ledger and running state without claiming lost transient logs were recovered.
7. The user reviews the diff and verification evidence before choosing later publication or deployment actions.

Success: observed state matches actual files and subprocess status; a UI label is never the only permission check.

## Recovery and difficult states

| Situation | User sees | Agent/system behavior |
| --- | --- | --- |
| Invalid CR/LF input | Field-specific error with an example | Reject before write; retain exact original files |
| Invalid hand-edited record | Path and diagnostic | Report; never silently rewrite or discard records |
| Two supported CLI writers | Short wait or clear bounded busy result | Re-read under lock; unique IDs and retained successful updates |
| Different branches allocate the same ID | Explicit known limitation and integrity finding on merge | Do not auto-renumber linked records; alpha does not promise cross-branch uniqueness |
| Second dashboard runner | Repository already working, with wait/stop options | Refuse before subprocess spawn |
| Foreign-origin write | Request rejected | No ledger changes and no agent startup |
| Stale map | Warning with paths worth checking | Verify claims; never auto-stamp |
| Missing optional project document | Useful empty state and source location | Continue with known context and disclose the gap |
| Output limit reached | Truncation and omitted source list | Never describe partial output as the complete context |
| Agent failure or unavailable resume | Honest error and retry/new-session action | Release locks/state; preserve durable task data |
| External editor or other tool changes files | Detectable conflict or documented unsupported coordination | Avoid pretending the Cairn lock protects arbitrary external writes |

## Measuring whether the flow helps

The pilot compares first-time setup and fresh-session work with a baseline: does the next agent choose the correct task, locate the right code, respect blockers, and preserve a correct handoff? Count map-maintenance and correction effort alongside speed. Let users stop using the tool; continued use is evidence, not a required study outcome. No outreach, private-data collection or telemetry is authorized by this plan.
