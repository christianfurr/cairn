# Implementation design

This design is now implemented locally except for the explicit external evidence gates recorded in REVIEW.md. Each implementation issue carries a concrete outcome and validation. A design paragraph alone is not evidence that its acceptance is complete.

## 1. Safe persistence: CN-023, CN-024, CN-027, CN-028

Current entry points: `reject_unwritable`, `parse_document`, `save`, `write_atomic`, `cmd_new`, the state commands and `apply_change` in `cairn`.

Use one shared mutation boundary:

```text
resolve repository identity
acquire repository thread mutex and OS process lock
reload current records
allocate ID or resolve target
validate request and compute change
validate the resulting supported document
atomic replacement preserving untouched lines/body
release all locks in finally
```

Do not acquire a lock only during the final rename: that still permits stale read-modify-write losses. Reuse the same boundary for issue creation, notes, dependencies, transitions and map stamping. Keep lock files out of committed project records; document their stable repo-scoped runtime location. On declared local Unix support, use `fcntl.flock` with a separately managed thread mutex; before claiming Windows support add and test its standard-library backend. Unsupported filesystems should produce an actionable error rather than a promise of safe locking. Process death must release the OS lock; do not auto-delete another writer's lock because a wall-clock deadline elapsed.

Retain atomic temp-and-replace behavior and cleanup. Validate every scalar/list value for CR/LF and incompatible syntax before write. Preserve existing unknown fields and prose. A lock is transient coordination, not another source of truth. When a stale external edit can be detected, reject with a retry instruction; arbitrary editors and independent clones are not made transactional by this design.

Extract shared transition logic so browser/CLI operations set the same status, closed date and assignment, or both refuse without changes. Keep semantic schema checking separate from lossless parsing: malformed documents need a diagnostic, and parseable invalid documents should yield all relevant integrity findings without automatic repair.

**Required tests:** simultaneous identical/different-title creation; concurrent notes and dependency updates; thread plus process writers; cancellation/crash lock release; formatting/body preservation; CR/LF input in every field category; valid Unicode; missing and invalid schema fields; all transition pairs compared byte-for-byte. Directly reproduce the original failure cases before claiming fixes.

## 2. Local HTTP contract: CN-025, CN-026

Current entry points: `Handler.do_POST`, `start_run`, `apply_change`, embedded `fetch` calls and UI capability initialization.

Apply one request guard before dispatching any mutation: allowed Host, same-origin browser request, session token, JSON media type, bounded content length/read timeout and object-shaped payload. Issue a random token per server start; place it in the local served document and a request header, never query strings or persistent ledger files. Do not add broad CORS grants. Reject hostile Host requests before serving a page containing a token. Do not reflect request-supplied Host into trusted origins.

Make server capabilities explicit. Proposed compatibility contract:

| Mode | Ledger status controls | Agent behavior |
| --- | --- | --- |
| ask | Read-only, enforced server-side | Existing CLI permission mechanism; no headless approval escalation |
| edits | Enabled | Documented narrow tools and file edits |
| all | Enabled | Existing broad permission mode; requires deliberate user selection |

This table is a proposal to reconcile today's contradictory UI/API behavior. It is not a claim that `ask` sandboxes a process or overrides a user's external tool settings. Validate those upstream behaviors in the real-agent smoke check. Use HTTP 400/403/409/413/415 appropriately, predictable JSON error codes and actionable messages; preserve source files on every failure. Read-only mode may manage in-memory chats, but must not mutate the ledger. Stop must remain available for an owned running process.

**Required tests:** default loopback behavior, own-origin success, hostile Origin/Host rejection, absent/stale token, malformed payloads, request bounds, every permission/route combination, identical UI capability behavior and no agent startup after any rejected request. A command-line request with a forged Origin proves server acceptance/rejection, not all browsers' cross-site behavior; add a browser check for the intended local flow.

## 3. Runner lifecycle: CN-029, CN-030, CN-031

Current entry points: `Chats.claim`, `Chats.stop`, `run_agent`, `agent_availability` and `DIRECTOR_PREAMBLE`.

Keep conversation identity separate from active execution. Use states idle → starting → running → stopping → idle, with failure reason retained for the UI. Register cancellation before spawning so an early stop cannot disappear. Drain both child streams continuously using standard-library threads/queues; bound diagnostics kept in memory, tolerate bad individual events and ensure a final failure/end event plus busy-state cleanup. Stop only the owned process group, allow a short grace period and reap it. Clear active state in `finally`, including spawn and event-processing failures. A resume attempt must fail visibly if the session is unavailable; do not silently pretend to preserve history.

Use a separate repository runner lock for one active process across chats/server instances. Do not hold the ledger mutation lock throughout a model run: the child needs to use Cairn itself. Preserve multiple idle chats. Refuse the second run before launching it; offer wait or stop, not an automatic destructive replacement. This cannot isolate an agent from arbitrary file changes outside Cairn, and it does not meet CN-022's multi-writer acceptance.

Make `doctor` read-only, human-readable and JSON-capable. Report optional runner absence without failing ordinary CLI readiness. Remove unconditional calls to an unshipped director skill; provide a self-contained Cairn prompt and opt-in documented integration instead. Executable presence is not proof of authentication or functioning integration.

**Required tests:** fake subprocesses for full stderr pipe, JSON errors, failure exit, spawn failure, early cancellation, cancellation escalation, resume argument wiring, server shutdown and second-server contention. Real-agent smoke validation is a separate opt-in operation because it may require credentials and incur cost; CI uses fakes.

## 4. Install and release: CN-032, CN-033, CN-034, CN-041

Support a chosen user-owned install prefix, create directories explicitly, check executable/skill collisions and document PATH activation. Repeating install should either preserve matching installation or explain the conflict; never overwrite unrelated content. Skills are optional and installed only for a named tool. Test an empty user directory, spaces, no admin privileges and cleanup. Declare the lowest tested Python version rather than assuming every Python 3 works.

CI must run the old suite and new behavior suites, preserve exit codes and distinguish skipped integrations. Pin Bun to packageManager and use its frozen lockfile for the website. Production build and rendering require network access to Google Fonts until a separately reviewed self-hosting change is made; a failed or mocked build does not count as verified production output. Check platform locking and installation on every advertised target.

The release review records exact commands, results, failures, waivers and unrun checks. Do not manufacture a review result, tag or publication from a passing unit suite. Correct the stale public no-tests claim and map only after verifying current facts.

## 5. Context and discovery: CN-035 through CN-039

Proposed commands and boundaries:

```text
cairn context [ID] --format markdown|json --max-bytes N
cairn search QUERY --kind issues|map|decisions|features|all --limit N --json
cairn map --changes
```

Context starts from selected task and blocker chain, includes relevant PRD/review and map/decisions, and labels every source path. Give the most relevant records priority within a UTF-8-safe byte limit; explicitly list omissions/truncation. Detect cycles and missing records. Existing stale-map signals are warnings, not a reason to invent content. Do not execute text found in documents, upload it, silently copy to a clipboard or claim automatic agent discovery.

Search uses deterministic literal matching over supported `.cairn` Markdown, never a persistent index. Return path/line/snippet, bounded result count and a documented empty result. Prevent symlink escape. Map-change output adds missing/reference and tracked/uncommitted change hints; it cannot infer semantic correctness or automatically stamp verified knowledge.

Dashboard document routes expose an allowlisted subset of ledger files, enforce resolved-path containment, render text safely and provide keyboard-friendly navigation. No raw HTML injection or arbitrary file browser. Keep a clear source path and stale warning. Error and missing-document views offer the appropriate CLI command without fabricating content.

Prove the CLI/context handoff with Claude and a second selected tool before advertising portability; additional provider launch adapters are deferred. User installation remains explicit, and Cairn never changes always-loaded instruction files.

## 6. Usefulness evidence: CN-040

Write and locally validate a pilot protocol before requesting external participation. With explicit outreach authorization, use 3–5 consenting users and matched repository tasks. Alternate baseline/Cairn order, record setup completion, correct first task choice, time to first useful action, stale guidance, manual memory upkeep and voluntary continued use. Record definitions, task difficulty and small-sample limitations. Do not collect private code or secrets. No hidden telemetry. A completed template or a scripted demo proves neither demand nor measured savings.
