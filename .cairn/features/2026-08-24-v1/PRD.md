# Cairn v1

**Goal:** a working issue tracker and project-context store for AI coding agents, where every
record is plain markdown committed to the repo it describes, plus a landing page that explains it.

**Acceptance:** in any repo, an agent can run `cairn init`, write issues with real dependencies, ask
`cairn ready` what to work on next, and leave a `MAP.md` that makes the following session cheaper.
Deleting the CLI loses nothing.

## Scope boundary

**In.** The storage format spec. The CLI. The installable skill including the planner. Director
integration. A README with a banner. A stone-themed landing page, deployed.

**Out, and why.**

- **A test suite.** Deferred to `CN-004`. The CLI writes to user data, so this is the highest-value
  follow-up rather than a nice-to-have, and it was cut for v1 speed with that understood.
- **An MCP server.** Nothing needs it. The CLI plus the skill covers every path an agent takes, and
  an MCP server would be a second interface to keep in sync with the first.
- **A web UI or kanban board.** Backlog.md and mdpm both ship one. Not the differentiator, and a
  read-only view over markdown is cheap to add later if it is ever missed.
- **Cross-repo rollup.** Cairn is per-repo on purpose. A tool that reaches across repos needs a
  registry, and a registry is state outside the repo, which contradicts the whole premise.
- **Hash ids.** Sequential ids collide when parallel agents create issues on different branches.
  Accepted, reasoning in `docs/DESIGN.md`.

## Constraints

- Zero third-party dependencies in the CLI. It runs anywhere `python3` exists.
- Markdown is the only source of truth. No cache, no index, no database.
- Nothing writes to `CLAUDE.md` or `AGENTS.md`, ever.
- No em-dashes in any shipped prose or output string.
- The repo is private for now, and the landing page deploy is public anyway.

## Prior art this owes a debt to

`tk` established that a beads replacement needs no database and no daemon. The priority scale, the
type vocabulary, and ids-as-filenames for editor navigation are its ideas. `beads` framed the
problem and contributed the `ready` computation. Its storage choice is what cairn exists to avoid.

What cairn adds: the repo map, PRD and review records, `check` for integrity, and a planner that
turns one line of handoff into a dependency-ordered issue graph.

## Issues

In dependency order.

| Id | Goal | State |
|---|---|---|
| CN-001 | Storage format spec | closed |
| CN-002 | The CLI | in progress |
| CN-003 | The skill | in progress |
| CN-005 | Landing page | in progress |
| CN-007 | Director integration | closed |
| CN-004 | Test suite | blocked by CN-002 |
| CN-006 | README and banner | blocked by CN-002, CN-003, CN-005 |
| CN-008 | Deploy | blocked by CN-005 |
