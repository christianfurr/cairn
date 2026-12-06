# Cairn release and usefulness roadmap

Planning date: December 4, 2026. Baseline: `d7d6d3043091d1831a7351aba65154a259e1059a`.

**Status: implemented locally, with outstanding external validation.** Safety fixes, diagnostics,
installation, context/search/map hints and dashboard documents now have code and local regression
checks. CI is configured but its remote matrix is unverified; real-agent integration and the
consented-user pilot remain outstanding. Issue state and the feature REVIEW.md record evidence.

Cairn should help the next person or agent start useful work from a repository without reconstructing the previous session. Ship that promise with reliable files and a small tool, then measure whether people actually keep using it.

The next planning iteration is [parallel agents and a usable dashboard](NEXT-RELEASE.md),
with CN-042–CN-065 and existing CN-022. It promotes worktree/canonical-ledger design from a
deferred question into a concrete proposed architecture. Current runtime behavior is unchanged.

## Already working

The release review verified 126 existing Python tests; a fresh-repository flow through initialization, dependencies, claiming, notes, completion and downstream unblocking; dashboard HTML and issue retrieval; and website lint/typechecking. These are the baseline to preserve. They do not prove concurrency safety, reliable agent execution, production website readiness or user demand.

## Fix before alpha

| Order | Issue | Outcome | Size |
| --- | --- | --- | --- |
| 1 | CN-023 | Reject input that would make the ledger unreadable | S |
| 2 | CN-024 | Coordinate CLI and HTTP read-modify-write operations | L |
| 3 | CN-025 | Protect local mutation routes and validate requests | M |
| 4 | CN-026 | Make server permissions and UI controls agree | M |
| 5 | CN-027 | Give CLI and dashboard identical status transitions | M |
| 6 | CN-028 | Diagnose violations of required issue fields | M |
| 7 | CN-029 | Prevent runner pipe deadlocks and clean up failed runs | L |
| 8 | CN-030 | Permit only one active runner per repository for alpha | M |
| 9 | CN-031 | Explain setup failures and remove implicit director dependency | M |
| 10 | CN-032 | Make user-level installation repeatable on a clean machine | M |
| 11 | CN-033 | Run meaningful release checks in CI | M |
| 12 | CN-034 | Reconcile README, website, skill, spec and map | S |
| Gate | CN-041 | Record actual alpha evidence and unresolved limitations | M |

S/M/L describe relative scope, not delivery dates. A large issue should be split if implementation discovers independently reviewable outcomes. The dependency graph is authoritative; order above is a reading order. Most runtime work touches the same `cairn` file and should be implemented serially. Installation documentation may proceed once the runner contract is settled.

## New features after the alpha gate

| Priority | Issue | Feature | User value | Agent value |
| --- | --- | --- | --- | --- |
| P1 | CN-035 | Portable task context summaries | Review exactly what a fresh session receives | Bounded relevant context with provenance, blockers and stale warnings |
| P2 | CN-036 | Search issues and project memory | Find decisions and prior work without another service | Literal deterministic results with paths, lines and JSON |
| P2 | CN-037 | Map verification guidance | Know which map claims need checking | Changed and missing paths as hints, without false verification stamps |
| P2 | CN-038 | Read project documents in the dashboard | Navigate map, decisions, PRDs and reviews beside tasks | Follow the same files and relationships available through the CLI |
| P3 | CN-039 | Explicit multi-agent-tool setup | Choose a supported tool without hidden installation | Use a common CLI/context contract before adding launch providers |
| Evidence | CN-040 | Real handoff pilot | Demonstrate value beyond a demo | Compare correctness and orientation effort across fresh sessions |

Context and search are implemented commands with local tests. The graph preserves the original
release-gate dependencies; feature code was validated in this same change before any alpha
publication. CN-041 remains open for external CI/provider evidence; no release gate is waived.

## Deferred decisions

- **Concurrent code-writing agents:** retain existing CN-022. Its design is now specified in
  [the next iteration](NEXT-RELEASE.md); execution remains deferred until those isolation and
  integration gates are implemented and verified. The present runner remains single-run.
- **Automatic repair or issue renumbering:** first offer precise diagnostics. Any later repair must preview affected references, preserve originals and require explicit execution.
- **General agent-provider launcher:** add only after the portable context flow works and real users request it. Each provider needs tested authentication, argument, permission, cancellation and cost behavior.
- **Browser prose editing:** defer until safe conflict detection exists. Reading existing project documents provides value sooner.
- **Hosted accounts, cloud sync, MCP, semantic search and telemetry:** outside this release. They add operational scope before the plain-file handoff promise is proven.

## Delivery and validation

1. Deliver safety fixes in small changes with a regression test reproducing each defect before it is fixed.
2. Run the CLI, HTTP, subprocess and clean-install suites. Preserve existing formatting and user files.
3. Finish the website production build and a representative root-page request after Google Fonts access is available. The prior network 403 is still a blocker to that evidence.
4. Publish an alpha only after CN-041 is complete and a release action is explicitly requested. Planning does not create a tag or publish anything.
5. Build the useful handoff features and run the opt-in pilot. Record baseline versus Cairn task accuracy, time to first useful action, stale guidance, maintenance effort and continued use. No savings claim without measurements.

The [feature PRD](../.cairn/features/2026-12-04-release-readiness/PRD.md), [implementation design](../.cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md) and [user/agent flows](../.cairn/features/2026-12-04-release-readiness/FLOWS.md) define the preceding iteration. CN-023–CN-032 and CN-034–CN-038 were closed with local evidence; CN-033 and CN-039–CN-041 retain their outstanding evidence requirements.
