![cairn](assets/banner.png)

# cairn

An issue tracker and project context store for AI coding agents. Issues, a repo navigation map,
PRDs, and review records live as plain markdown in a `.cairn/` directory, committed next to the code
they describe.

**Markdown is the only source of truth.** Delete the CLI, delete the skill, and every issue, plan,
and review is still readable in any editor and greppable from any shell.

## What a cairn is

A cairn is a stack of stones left on a trail by whoever passed before, so the next traveler finds
the way when the path is not obvious. Nobody stands beside it explaining what it means. It costs the
next person no effort to read.

That is what this does. Every agent that touches a repo leaves stones. The next one does not start
from nothing.

## Why it exists

Agents wake up with no memory of a repo. They re-read the same directories, re-derive the same
architecture, and re-learn the same footguns every session, and none of it accumulates.

The trackers that address this have two habits worth avoiding. [beads][beads] keeps issues in an
embedded Dolt database and disclaims its own JSONL export as "not the source of truth or a backup",
with a schema version guard that stops an older binary from opening a migrated database. Your
project history becomes only as durable as the version of the tool that wrote it. Separately, beads
and [Backlog.md][backlog] both write a managed instruction block into your `CLAUDE.md`, which then
argues with the instructions you wrote yourself.

Cairn does neither. There is no database, and nothing here ever writes to `CLAUDE.md` or
`AGENTS.md`.

## What it stores

```
.cairn/
  MAP.md                              how to navigate this repo, with a freshness stamp
  DECISIONS.md                        dated one-liners, why things are the way they are
  issues/
    CN-014-refresh-fcm-token.md       one file per issue, id in the filename
  features/
    2026-08-24-push/
      PRD.md                          goal, acceptance, scope boundary
      REVIEW.md                       findings, waivers with reasons, verification evidence
```

An issue is frontmatter plus prose:

```yaml
---
id: CN-014
title: Refresh FCM token on app foreground
status: open
priority: 1
type: feature
blocked_by: [CN-013]
files: [src/lib/push.ts]
acceptance: Token refreshes within 2s of foreground, visible in the network tab.
created: 2026-08-24
---
```

`blocked` is not a status and `blocks` is not a field. Both are computed. Two copies of one fact
disagree eventually, and a stored `blocked` that contradicts the dependency graph is worse than no
field at all, because an agent reads it and stops.

`MAP.md` is the file that pays for itself. It carries `verified_at_sha`, so staleness is visible
rather than invisible. An agent orients from the map, verifies a specific claim before relying on
it, and re-stamps what it refreshed. **A stale map is worse than no map, because agents trust it.**

## Install

There is no package and no install script, because neither exists yet. There are two files.

```bash
git clone https://github.com/christianfurr/cairn.git
cp -r cairn/skills/cairn ~/.claude/skills/cairn     # teach the agent the convention
ln -s "$PWD/cairn/cairn" /usr/local/bin/cairn       # optional, puts the CLI on PATH
```

Then, in any repo:

```bash
cairn init
```

## Commands

```
cairn init                     scaffold .cairn with MAP.md and DECISIONS.md
cairn new "title"              create an issue, id derived from the highest existing file
cairn ls [--status|--type]     list issues
cairn show CN-014 [--json]     one issue plus its derived edges
cairn start|close|reopen ID    change state, stamp dates, claim from git user.name
cairn dep ID --on ID [--remove]  add or remove a blocked_by edge
cairn tree                     the dependency forest, reverse edges derived in memory
cairn cycle                    cycles among work that is not done
cairn note ID "text"           append a dated bullet under ## Notes
cairn ready                    open issues with no unfinished blocker
cairn blocked                  open issues waiting on something
cairn map [--stamp]            print the map, or re-stamp its freshness fields
cairn check                    dangling ids, cycles, missing acceptance, map staleness
cairn serve                    open the ledger in a browser and run work from it
```

Python 3, standard library only. One file, no dependencies, no database, no daemon, no cache.

Planning is not a command. It is an agent workflow, described in `skills/cairn/references/planner.md`,
whose output is written with `cairn new` and `cairn dep`.

## The dashboard

```bash
cairn serve --open
```

One page on localhost, served by the same file. The board reads `.cairn/` directly, so nothing is
duplicated and nothing can drift. Clicking a status writes through the same path the CLI uses, and
the resulting file is byte for byte what `cairn close` would have written.

The prompt box hands work to the `claude` binary you already have, streams its tool calls as they
happen, and updates the board as issues move. There is no server process left running afterward, no
account, and no new dependency: it binds to loopback and stops when you close it.

`--allow` decides what a run may do without you.

| Mode | What a run can do |
|---|---|
| `ask` | Nothing that needs approval. A headless session cannot prompt, so edits are denied. |
| `edits` (default) | Write files. Shell commands still need approval and are denied. |
| `all` | Everything, no gates. |

Worth knowing before you use the prompt box: a run costs real money, roughly thirty cents for
something trivial, and the page shows the cost when it finishes. With `claude` absent the board
still reads and writes, and the prompt box says why it is disabled.

## Cairn tracks itself

This repo's own `.cairn/` directory is real. `cairn ready` here tells you what is actually next, and
the issues were written by hand before the CLI existed, which is the point: if the tool could not
parse markdown a person typed, the promise would be false.

## Status

Early, and one person's tool. `docs/DESIGN.md` is the specification, and where the CLI or the skill
disagrees with it, they are wrong. There is no test suite yet, tracked as `CN-004`, and since the
CLI writes to your data that is the highest-value thing to add next.

## Prior art

[`tk`][tk] established that a beads replacement needs no database and no daemon: markdown with YAML
frontmatter in a directory, a dependency graph, `ready` and `blocked` as computed views, and ids as
filenames so an editor can navigate them. The priority scale and the type vocabulary here are its.

[`beads`][beads] framed the problem, and its `ready` computation is the idea worth keeping. Its
storage choice is what cairn exists to avoid.

What cairn adds to both: the repo map, the PRD and review records, `check` for integrity, and a
planner that turns one line of handoff into a dependency-ordered issue graph.

## License

MIT.

[tk]: https://github.com/wedow/ticket
[beads]: https://github.com/gastownhall/beads
[backlog]: https://github.com/MrLesk/Backlog.md
