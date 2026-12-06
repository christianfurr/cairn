# Cairn storage format

The specification. The CLI and the skill are both implementations of this document, and where they
disagree with it, they are wrong.

## Principle

**Markdown is the source of truth. Nothing else is.**

Delete the CLI, delete the skill, and every issue, plan, and review is still readable in any editor
and greppable from any shell. This is the property beads gave up when it put issues in an embedded
Dolt database and disclaimed its own JSONL export as "not the source of truth or a backup." A
project's history should never be hostage to a binary's schema version.

Two rules follow from it, and they constrain everything below.

**Never store what you can derive.** Two copies of one fact will disagree eventually, and then an
agent trusts the wrong one.

**Every write must be one a human could have made by hand.** No packed fields, no generated ids
that need a lookup table, no ordering that matters.

## Layout

```
.cairn/
  MAP.md                              how to navigate this repo
  DECISIONS.md                        dated one-liners, why things are the way they are
  issues/
    CN-001-parse-frontmatter.md
    CN-002-ready-computation.md
  features/
    2026-08-24-cli-v1/
      PRD.md                          goal, acceptance, scope boundary
      REVIEW.md                       findings, waivers, verification evidence
```

Ids appear in filenames so that `CN-014` is clickable in an editor and greppable in a shell. The
slug after the id is for humans and carries no meaning; renaming it breaks nothing, because
resolution is by id prefix.

## Issue

````markdown
---
id: CN-014
title: Refresh FCM token on app foreground
status: open
priority: 1
type: feature
feature: 2026-08-24-cli-v1
blocked_by: [CN-013]
files: [src/lib/push.ts, src/app/layout.tsx]
acceptance: Token refreshes within 2s of foreground, visible in the network tab.
assignee: Christian Furr
created: 2026-08-24
closed:
---

Context, approach, and anything the next agent needs that the title does not carry.

## Notes

- 2026-08-24 Found the existing listener in `src/app/layout.tsx:41`. Reused it.
````

| Field | Values | Required | Notes |
|---|---|---|---|
| `id` | `CN-<n>`, zero-padded to 3 | yes | Must match the filename prefix |
| `title` | one line | yes | Imperative, at most 80 characters |
| `status` | `open`, `in_progress`, `closed`, `dropped` | yes | See below on why `blocked` is absent |
| `priority` | `0` to `4`, 0 highest | yes | Borrowed from `tk`. Numeric so sorting is obvious |
| `type` | `bug`, `feature`, `task`, `epic`, `chore` | yes | |
| `feature` | a directory name under `features/` | no | Links the issue to its PRD and review |
| `blocked_by` | list of ids | no | The only edge stored. See below |
| `files` | list of repo-relative paths | no | Drives the conflict graph that decides what runs in parallel |
| `acceptance` | one testable sentence | yes for `open` | An issue nobody can verify is not an issue |
| `assignee` | free text | no | Defaults to `git config user.name` on `start` |
| `created` | `YYYY-MM-DD` | yes | |
| `closed` | `YYYY-MM-DD` | on close | |

### Why `blocked` is not a status

It is computed. An issue is blocked when its `status` is `open` and any id in `blocked_by` resolves
to an issue whose status is not `closed` or `dropped`.

Storing it would create a second copy of a fact the graph already holds, and the two would drift the
first time someone closed a blocker without re-scanning its dependents. A stored `blocked` that
contradicts the dependency graph is worse than no field at all, because an agent reads the field and
stops.

### Why `blocks` is not a field

Same reasoning, one level up. Only `blocked_by` is stored; the reverse edge is derived by scanning.
One edge, one place to edit, no possibility of disagreement. `cairn tree` and `cairn check` build
the reverse index in memory when they need it.

### Resolution and dangling references

An id in `blocked_by` that matches no file is a **dangling reference**. Write time and read time
treat it differently, on purpose.

**At write time, `cairn dep` rejects an unknown id** and names the fix. Almost every dangling
reference typed at a keyboard is a typo, and rejecting it immediately removes that entire class of
problem. A planner emitting a batch of issues creates them all first, then wires the edges, which
costs one extra pass and is worth it.

**At read time, resolution is permissive.** A `blocked_by` entry pointing at nothing does **not**
block, because dangling references still arise from deleting an issue or hand-editing a file, and a
typo must never freeze work permanently. `cairn check` reports every one it finds.

## MAP.md

The anti-relearning file, and the reason a second handoff on a repo costs less than the first.

```markdown
---
verified_at_sha: a316e35
verified_at: 2026-08-24
---

# What this repo is
Two sentences.

# Entry points
The files a newcomer opens first, with one line each on why.

# Where things live
A short table. Concern, directory, the closest example file to copy.

# How data moves
Fetching, mutation, state, validation, error handling. Name real files.

# Commands
build / typecheck / lint / test / dev, exactly as this repo defines them.

# Gotchas
Footguns found the hard way. Each one names a file or a command.
```

Budget: 120 lines. It is an index, not a book. When it grows past that, the excess belongs in
`docs/`, and the map links to it.

### Freshness

`verified_at_sha` is the commit the map was last checked against. The contract for any agent reading
it:

1. Use the map to orient. It tells you where to look.
2. Before relying on a specific claim, verify that claim against the code.
3. If `HEAD` has moved past `verified_at_sha`, refresh what you touched and re-stamp.

**A stale map is worse than no map, because agents trust it.** The stamp exists so staleness is
visible rather than invisible. `cairn check` reports the distance between `verified_at_sha` and
`HEAD`.

## DECISIONS.md

Append-only. One entry per architectural decision, newest last.

```markdown
- 2026-08-24 Markdown is the only source of truth, no database. Beads put issues in embedded Dolt
  and its schema guard means an old binary cannot open a migrated database, so project history
  becomes hostage to a binary version.
```

A decision entry earns its place only if a future session might otherwise re-litigate it. Not a
changelog. Not a commit log. Git already has both.

## PRD.md

```markdown
# <Feature>

**Goal:** one sentence, what exists at the end that does not exist now.
**Acceptance:** one sentence, what a person can do when it works.

## Scope boundary
In. Out. Say why for anything a reasonable person would expect and will not get.

## Constraints
Anything that rules out an approach.

## Issues
The ids this PRD produced, in dependency order.
```

## REVIEW.md

```markdown
# <Feature> review

## Confirmed findings
Each with file:line, the failure scenario, and what was changed.

## Waived
Each with file:line and why it was not fixed. A waiver with no reason is a bug.

## Verification
Pasted command output. Not a summary of it.
```

The waiver section is the part that matters in six months. A review that records only what got
fixed loses the reasoning behind everything that did not.

## Concurrency

Supported CLI and dashboard mutations acquire a repository-scoped OS lock before reloading,
allocating IDs or changing records, then replace the affected document atomically. Locks are
transient coordination under the user's temporary directory, not committed ledger records.
The current backend requires flock on a local Unix filesystem. Process termination releases the
OS lock; lock paths must not be unlinked while another writer might hold their inode.

Legacy chat runners use a separate one-run lock. Managed workers use one coordinator per resolved
Git common directory, an explicit canonical ledger root and isolated Git worktrees. Parallel mode
is opt-in and permits at most two independent declared scopes. Queue/claim/run records under the
Git metadata directory are recovery/provenance data; issue facts and accepted verification remain
Markdown. Workers cannot silently allocate canonical IDs or close their own tasks.

The coordinator validates ownership, scope and acceptance, prepares a code-only candidate against
the current target, runs the user's explicit check, and promotes only the approved unchanged SHA.
It preserves dirty user code and rejected/interrupted work. Successful Git promotion followed by
a ledger failure has an explicit ancestry-checked finalize path. No automatic push/deploy occurs.

Worktrees do not isolate OS permissions. External editors and independent clones are outside
coordination. Runtime corruption or uncertain process identity requires inspected recovery, not
an automatic reset, guessed PID signal or task reassignment. See docs/AGENT-INTEGRATION.md.

Ids are sequential, derived from the highest existing file rather than from a counter file, so there
is no state to corrupt. Two agents creating an issue at the same instant on different branches can
claim the same id, which git surfaces as a conflict between two adds.

Beads solved this with hash ids like `bd-a1b2`. Cairn accepts the collision risk deliberately,
because sequential ids are far easier for a person to say and remember, and because the planner
creates issues in one serialized pass rather than concurrently. If parallel creation becomes common,
the fix is a per-branch id prefix, not hashes.

## Prior art

Cairn's data model descends directly from two projects, and the debt is worth stating plainly.

[`tk`](https://github.com/wedow/ticket) established that a beads replacement needs no database and
no daemon: markdown with YAML frontmatter in a directory, a dependency graph, `ready` and `blocked`
as computed views, and ids as filenames for editor navigation. The priority scale and the type
vocabulary here are its.

[`beads`](https://github.com/gastownhall/beads) framed the problem, and its `ready` computation is
the idea worth keeping from it. Its storage choice is the thing cairn exists to avoid.

What cairn adds to both: the repo map, the PRD and review records, `check` for integrity, and a
planner that turns one line of handoff into a dependency-ordered issue graph.
