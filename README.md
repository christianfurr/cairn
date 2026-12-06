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

## Why use it?

A fresh coding session often lacks the reasons, constraints and verification behind earlier
changes. Cairn keeps that handoff beside the code so the next person or agent can inspect it.

- **Pick the right task:** `ready` derives available work from actual dependencies.
- **Carry useful context:** `context` and `handoff` export bounded source-backed memory for your
  existing agent, including unfinished work and missing evidence.
- **Keep parallel changes separate:** managed workers use separate Git worktrees and one canonical
  ledger. The coordinator queues overlapping scopes and reviews results before local integration.
- **Review the result:** inspect the exact diff, run an explicit combined check and approve the
  checked commit. A worker exit code zero never closes its task automatically.

This is useful for work spanning sessions, agent tools or reviewers. A small one-off script may
need only a TODO. Cairn does not automatically synchronize GitHub Issues or replace code review.
The local CLI/dashboard need no model account; provider launches use your separately configured
account and may incur charges.

![Cairn task workspace using disposable demo records](assets/workspace.png)

### Fit it into your existing workflow

| Your workflow | Use Cairn for |
| --- | --- |
| Codex CLI or Claude Code | Explicit optional skill installation, task context and managed isolated workers |
| Cursor / VS Code / Copilot Chat | Open the selected worker directory and give your existing agent the task/context; no native editor plugin is claimed |
| GitHub coding-agent / PR review | Include committed Markdown or a handoff in your normal issue/PR workflow; local coordinator state is not a remote orchestration service |
| Human-led coding | Task dependencies, notes, context export and review without launching any model |

See [integration details and verified boundaries](docs/AGENT-INTEGRATION.md).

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

## Set up with your coding agent

Open your agent in the project you want Cairn to track, then paste this prompt. It asks the agent
to explain, install and verify Cairn using current capabilities. No paid agent run is needed for
setup. You can also use the manual installation steps below.

```text
Help me understand and set up Cairn for this project:
https://github.com/christianfurr/cairn

First inspect this project's existing instructions and the Cairn README, storage
specification and installer. Explain briefly what Cairn stores, how its CLI and
local dashboard work, and whether it fits this project. Distinguish verified
current features from planned features; verify the installed version supports
isolated workers before promising a parallel workflow.

Use the current project as the target. If I am in Cairn's own source checkout or
the target is ambiguous, ask which project to configure before changing files.
Check Python, Git, OS/filesystem support and any existing Cairn installation.
Reuse an appropriate source checkout or clone the repo into a separate tools
directory. Install with the documented user-prefix installer without sudo.
Preserve conflicting executables and skills; ask before replacing anything.
Make the command available in this session and show how I can persist PATH myself.

Initialize .cairn only as needed and preserve existing records. Inspect the actual
project to prepare or propose a concise, useful map with real paths and commands.
Explain any uncertain claims. Never mark a template or unverified map as verified.
Do not invent tasks, decisions, test results or a project architecture.

Run doctor, check and ready as appropriate. Investigate setup problems and report
required versus optional missing capabilities. Claude is optional for the CLI and
ledger dashboard. Explain optional skill installation for my particular agent;
never edit CLAUDE.md, AGENTS.md or other always-loaded instruction files.

Show me how to create a task with acceptance criteria, link a dependency, record a
note, inspect context and finish verified work. If a demonstration is useful, use
a disposable example rather than fake tasks in my real project. Explain how to
start and stop the local dashboard, and verify its page/API if you start it.
Do not start paid model runs, change remote repository settings or push code as a
setup check. Do not ask for secret values in chat.

Finish with what you installed or changed, what actually passed, anything still
blocked, and the exact commands for my next session. Ask only for missing
information that prevents useful progress; continue independent setup work.
```

## Install

The CLI uses Python 3.12+ and Git with no Python packages. CI verified Linux and macOS with
Python 3.12 and 3.13, both browser suites and the website build. Windows and network-filesystem
locking are not supported. See the linked implementation review for exact evidence and limits.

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
cairn demo /tmp/cairn-demo      create a new disposable example, never reset existing files
cairn handoff [ID]             unfinished work and next-session context
cairn work list                inspect managed worker attempts as JSON
cairn work start ID --parallel  create an isolated manual worker (two-worker opt-in)
cairn work submit RUN          submit scoped code from a finished manual worker
cairn work check RUN --check 'python3 -m unittest discover'
cairn work integrate RUN --sha CHECKED_SHA
cairn repair                   preview conservative repairs without changing files
cairn serve --parallel         task dashboard with up to two isolated workers
```

Python 3.12+, standard library only. One file, no dependencies, no database, no daemon, no cache.

Planning is not a command. It is an agent workflow, described in `skills/cairn/references/planner.md`,
whose output is written with `cairn new` and `cairn dep`.

The [next-release specification](docs/NEXT-RELEASE.md) tracks implemented scope and remaining
validation. Worktrees separate working copies, not OS privileges. Runtime metadata lives under
the Git common directory; durable task facts stay in canonical Markdown.

## The dashboard

```bash
cairn serve --parallel --open
```

**Tasks:** create, search, filter, inspect blockers, edit with revision checks, add notes and
export context/handoffs. **Agents:** preview scope conflicts, assign a manual worker or explicitly
launch an available Codex/Claude executable, inspect attempts and preserve interrupted work.
**Review:** inspect submitted code, prepare a combined candidate, run your explicit check command
and approve that exact local commit. **Project:** read source documents and inspect map/repair
proposals. No paid agent is needed to use Tasks, Project or a manual worktree.

A manual worker gives you a directory to open in your existing editor/agent. Stop that external
tool yourself before submitting or reassigning its work. Cairn only terminates provider processes
it launched and still owns. After a coordinator restart, unknown process ownership requires
inspection rather than signalling a guessed PID.

Parallelism is opt-in: without `--parallel`, the coordinator permits one isolated worker. With
it, at most two independent scopes can work at once. Declare affected files/directories before
assignment; there is no assumption that an unknown scope is safe. Queued tasks from an explicitly
assigned batch may start when a slot/dependency becomes available. Paid queued work never resumes
automatically after a restart.

The original chat board remains at `/legacy`. `--allow ask` makes the task ledger read-only;
`edits` enables supported writes; `all` also retains the original board's broad legacy agent mode.
Managed provider workers keep their fixed workspace-editing policy and never silently escalate
permissions. Worktree isolation is not a security sandbox, and provider permission behavior
still requires a real-provider smoke test.

Server mutations retain local Host/Origin/session-token checks; worker notes use scoped
attempt credentials. Canonical task ownership, acceptance and scope are rechecked before code
submission and promotion. Outside editors and independent clones are not magically coordinated.
No model transcript or arbitrary environment values are copied into Git records.

Stop the foreground server with Ctrl-C; closing a browser tab does not stop it. Failed, interrupted
or rejected work stays recoverable. Cleanup refuses dirty/ignored files and retains the branch.
No user code is automatically stashed, reset, pushed or deployed. Costs for model runs depend on
your configured provider; Cairn does not enforce a spending cap.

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
