# From one line of handoff to an ordered issue graph

The planner's job is to turn a sentence a person can say out loud into a set of issues an agent can
execute without asking a follow-up question. Everything below happens in one serialized pass, and
it produces exactly two kinds of artifact: one `PRD.md` under `.cairn/features/<date>-<slug>/`, and
one file per issue under `.cairn/issues/`.

## The flow

1. **Read the handoff line.** One sentence, from the user. "Add push notifications." "Make the
   admin list filterable." That is the whole input.
2. **Read the map.** `.cairn/MAP.md` tells you which directories the work lands in, and
   `.cairn/DECISIONS.md` tells you which approaches are already ruled out. Verify the claims you
   are about to plan against, because a plan built on a stale map produces issues that name files
   that no longer exist.
3. **Resolve the ambiguity that changes the plan, and only that.** A question is worth asking when
   two answers produce different issue sets. Anything you can decide and reverse cheaply, decide.
4. **Write `PRD.md`.** Goal, acceptance, scope boundary, constraints. The scope boundary is the
   section that prevents the issue set from growing during execution.
5. **Decompose into issues.** One outcome each, sized so a single session can finish one.
6. **Add `files` to every issue**, repo-relative, as accurately as you can predict.
7. **Derive `blocked_by`** from the two sources below.
8. **Write the ids back into the PRD**, in dependency order, under its Issues section.
9. **Run `cairn check`.** It catches cycles, dangling ids, and issues missing acceptance. A plan
   that does not pass check is not a plan yet.

## The PRD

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

The Out half of the scope boundary is the load-bearing half. "No web push, only iOS, because the
web client has no service worker yet" saves an argument during execution and a wasted issue during
planning.

## Decomposing

One issue is one outcome that one session can finish and a reviewer can check. Signals you have cut
them wrong:

- An issue whose title needs the word "and". Two outcomes, two issues.
- An issue whose `files` list covers most of the repo. Too coarse to schedule, and it will collide
  with everything.
- An issue that cannot be verified without a second issue also being done. That is not an issue,
  that is half of one. Merge it, or move the boundary so each half is verifiable alone.
- A scaffolding issue that produces no observable change. Fold it into the first issue that needs
  the scaffold.

Set `priority` from the goal, not from difficulty. `type` follows the spec vocabulary: `bug`,
`feature`, `task`, `epic`, `chore`.

## Deriving blocked_by

`blocked_by` is the only edge stored. The reverse edge is derived by scanning, so never add a
`blocks` field. Two sources produce edges, and they mean different things.

**Genuine sequencing.** Issue B cannot be done, or cannot be verified, until A exists. B parses a
schema A defines. B renders a route A adds. B's acceptance sentence mentions something A produces.
These edges are facts about the work and they are not negotiable.

**File overlap.** Two issues write the same path in `files`. Nothing about the work forces an order,
but two agents editing one file in parallel produce a merge conflict rather than a feature. Pick an
order and store it as `blocked_by` on the later issue. When choosing which goes first, take the one
that unblocks more work, or the one that establishes the shape the other will follow.

The `files` field is what makes the second kind of edge derivable at all, so keep it honest. An
issue that omits a file it will edit looks parallel-safe and is not. An issue that lists files it
will not touch serializes work for no reason.

Two rules to keep the graph usable:

- **No cycles.** If A blocks B and B blocks A, the boundary between them is wrong. Re-cut them.
- **A blocked_by id that does not exist yet is fine to write.** During planning you will reference
  ids you are about to create. A dangling reference is treated as not blocking, so a typo can never
  freeze work, and `cairn check` reports it so it does not stay a typo.

## Acceptance sentences

Every issue needs one testable sentence. An issue nobody can verify is not an issue, and the spec
requires the field while status is `open`.

Testable means someone other than the author can run something, look at something, or observe
something and say yes or no without asking what was meant.

- Bad: `Push notifications work correctly.` No observer, no observation.
- Bad: `Refactor the token logic to be cleaner.` Nothing to check.
- Bad: `Improve list performance.` No baseline, no threshold.
- Good: `Token refreshes within 2s of foreground, visible in the network tab.`
- Good: `cairn ready omits an issue whose blocked_by names an open issue, and lists it once that
  blocker closes.`
- Good: `Filtering the admin list by status=open returns only open rows, and the count in the header
  matches the row count.`

If you cannot write the sentence, you do not yet understand the issue well enough to file it. That
is a finding about the plan, not a reason to file it anyway with a vague sentence.

## Creating the files

Write each issue with `cairn new`, which derives the next id from the highest existing issue file
rather than from a counter, so there is no state to corrupt. Add the edges with
`cairn dep <id> --on <blocker>`, or pass `--blocked-by` to `cairn new` when the blocker already
exists. Editing the files by hand does the same thing and is equally valid.

Create them in one pass, in dependency order, so the ids read in roughly the order the work
happens. Two agents planning concurrently on different branches can claim the same id, which git
surfaces as a conflict between two adds; the planner runs serialized precisely so that stays rare.

## Handing off

When the pass is done, the next session should need nothing from you except the feature directory.
That means: the PRD names the ids, each issue carries its own context in its body, and `cairn ready`
returns the issues that can start now. If a reader would have to reconstruct your reasoning to know
what to do first, the graph is missing an edge.
