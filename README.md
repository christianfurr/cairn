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

The CLI uses Python 3.12+ and Git with no Python packages. This release was tested on Linux
with a local filesystem; Windows and network-filesystem locking are not supported. CI also
checks macOS and Python 3.13, but those results must pass before they are advertised as verified.

```bash
git clone https://github.com/christianfurr/cairn.git
cd cairn
python3 scripts/install.py --prefix "$HOME/.local"
# Optional Claude skill; never changes CLAUDE.md or AGENTS.md:
python3 scripts/install.py --prefix "$HOME/.local" --skill-dir "$HOME/.claude/skills/cairn"
export PATH="$HOME/.local/bin:$PATH"
```

The installer creates parents, supports a user-owned prefix without sudo, and refuses to overwrite
unrelated or modified files. Repeat installs with identical contents are safe. Before upgrading,
preserve your installed copy and explicitly move it aside. To uninstall, remove only the installed
`bin/cairn` and optional Cairn skill directory you selected; your project's `.cairn` stays intact.

Then in the project you want to track:

```bash
cairn init
cairn doctor
cairn new "Try a handoff" --acceptance "A fresh session can find this issue."
cairn ready
cairn serve
```

`init` preserves existing files. Its initial map is a template, not researched knowledge. Fill it
with verified paths before relying on it. Claude is optional: the CLI and ledger dashboard work
without it. Installing an executable does not configure Claude login or prove agent integration.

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
cairn check                    integrity and schema diagnostics
cairn doctor [--json]           required and optional setup diagnostics
cairn context [ID]             bounded task context with source paths
cairn search "query" [--json]   literal search through ledger documents
cairn map --changes             verification hints without re-stamping
cairn serve                    open the ledger in a browser and run work from it
```

Python 3.12+, standard library only. One file, no dependencies, no database, no daemon, no cache.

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
happen, and updates the board as issues move. It binds to loopback by default. Stop the foreground
server with Ctrl-C; closing a browser tab does not stop it. There is one active runner per repo,
across chats and server instances, so competing agents cannot be launched from the board. This does
not isolate external editors, independent branches or agents started by other tools.

`--allow` decides what a run may do without you.

| Mode | What a run can do |
|---|---|
| `ask` | Read-only ledger controls; agent requests needing headless approval are denied by its permission system. This is not a sandbox. |
| `edits` (default) | Ledger edits and agent file writes, plus the Cairn CLI and read-only Git commands. Other shell commands need approval. |
| `all` | Ledger edits and broad agent permissions. Select deliberately. |

Agent runs may incur charges through your configured provider; costs vary. The page shows the cost reported by the agent when it finishes. With `claude` absent the board
still reads and writes, and the prompt box says why it is disabled.

## Cairn tracks itself

This repo's own `.cairn/` directory is real. `cairn ready` here tells you what is actually next, and
the issues were written by hand before the CLI existed, which is the point: if the tool could not
parse markdown a person typed, the promise would be false.

## Status

Early, and one person's tool. `docs/DESIGN.md` is the specification, and where the CLI or the skill
disagrees with it, they are wrong. Run `python3 -m unittest discover -s tests -v` for CLI,
HTTP, runner, discovery and installation regressions. The optional Playwright browser check is
`node tests/dashboard-smoke.cjs` after installing Playwright and Chromium as development tools.
No browser or package manager is needed to use the CLI.

Supported concurrent CLI/server writes use repository locks and atomic replacement. Arbitrary
external editors and separate branches do not share that coordination. Invalid records are
reported, never repaired silently. The frontmatter format is intentionally narrow: plain scalar
lines and bare lists, LF line endings, no nested YAML. Preserve originals before manual recovery.

See [the roadmap](docs/ROADMAP.md), [agent integration](docs/AGENT-INTEGRATION.md), and
[release verification](docs/RELEASING.md). No stable release or cross-platform claim follows from
one successful machine run.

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
