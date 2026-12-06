---
verified_at_sha: 48b0f48
verified_at: 2026-12-06
---

# What this repo is

Cairn is an issue tracker and project-context store for AI coding agents, where every record is
plain markdown committed to the repo it describes. This repo holds the spec, the CLI, the skill, and
the landing page.

# Entry points

| File | Why you open it |
|---|---|
| `docs/DESIGN.md` | The storage format. The authority. When the CLI and this document disagree, the CLI is wrong. |
| `cairn` | The whole CLI, one executable Python 3 file, stdlib only. |
| `skills/cairn/SKILL.md` | What an agent reads to learn the convention. Installs to `~/.claude/skills/cairn/`. |
| `site/app/page.tsx` | The landing page. |
| `docs/ROADMAP.md` | Release priorities, known defects, proposed features, and validation gates. |
| `docs/NEXT-RELEASE.md` | Parallel-agent/dashboard scope, evidence and remaining provider/pilot checks, CN-042–CN-065. |
| `.cairn/features/2026-12-04-release-readiness/` | PRD, implementation design, and user/agent flows for CN-023 through CN-041. |

# Where things live

| Concern | Location | Closest example |
|---|---|---|
| Storage format decisions | `docs/DESIGN.md` | the Issue section's field table |
| CLI behavior | `cairn` | the `check` subcommand, which touches every other part |
| Agent-facing instructions | `skills/cairn/` | `SKILL.md`, then `references/planner.md` |
| Landing page | `site/` | Next 16, React 19, Tailwind v4, bun |
| This project's own tracking | `.cairn/` | the file you are reading |

# How data moves

There is no data layer. Markdown files on disk are the only state.

The CLI reads a `.cairn/issues/*.md` file, parses YAML frontmatter with a hand-written parser
covering exactly the field types the spec allows, mutates fields in memory, and writes the file back
atomically via a temp file plus `os.replace`. Round-trip byte-identity is the property everything
else depends on: read then write with no changes must produce the same bytes, body and notes
included.

Two facts are never stored, only computed. `blocked` is derived from `status` plus `blocked_by`
resolution. The reverse edge `blocks` is derived by scanning. Storing either would create a second
copy of a fact that can disagree with the first.

# Commands

```
./cairn check                    # integrity: dangling deps, cycles, missing acceptance, stale map
./cairn ready                    # open issues with no unclosed blockers
python3 -m unittest discover -s tests -v  # existing CLI regression suite
cd site && bun run build         # must pass with zero type errors
cd site && bun run lint          # zero warnings
```

The suite covers CLI, HTTP, subprocess, installation, discovery and concurrency regressions.
`doctor`, `context`, `handoff`, `search`, `demo`, `work`, `repair` and map proposals are implemented. Optional headless browser
verification lives in `tests/dashboard-smoke.cjs` (legacy) and `tests/dashboard-workspace.cjs` (current),
and needs development-only Playwright/Chromium.
CI in `.github/workflows/ci.yml` passed Linux/macOS on Python 3.12/3.13, both browser
suites and the website build for code commit `48b0f48`. See the implementation REVIEW.md.

# Gotchas

- **Zero third-party dependencies in `cairn` is a hard constraint, not a preference.** The tool has
  to run anywhere `python3` exists. No PyYAML. The frontmatter parser is deliberately narrow and
  rejects what it cannot round-trip rather than guessing.
- **A blocked_by id pointing at nothing does not block.** It is reported by `check` as dangling. A
  typo must never freeze work permanently, which is why resolution failure is permissive here and
  loud in `check`.
- **Ids come from the highest existing filename, not a counter file.** Nothing to corrupt, but two
  agents creating an issue simultaneously on different branches can claim the same id. Git surfaces
  it as a conflict between two adds. Accepted trade-off, documented in `docs/DESIGN.md`.
- **Supported mutations now use OS locks around reload through save.** These protect CLI and
  HTTP writers on local Unix filesystems, not arbitrary editors or independent branches. Managed workers
  use separate worktrees and a canonical coordinator; legacy chats retain the single-run limit.
- **Never write to `CLAUDE.md` or `AGENTS.md`.** Beads and Backlog.md both inject a managed block
  into an always-loaded instruction file. That behavior is the specific thing this project exists to
  avoid.
- **Dashboard workers support manual mode and explicit Codex/Claude adapters.** No external
  director skill is needed. Real-provider authentication and billing remain unverified. See
  `docs/AGENT-INTEGRATION.md`; manual worktrees work with existing terminal editors/agents.
- **Parallel execution is opt-in with `serve --parallel` or `work start ID --parallel`.**
  It allows two isolated scopes; code integration is always explicit and serialized. Runtime
  metadata lives under the Git common directory; canonical facts stay in Markdown. Unknown
  process ownership, dirty code, changed acceptance and stale candidates stop unsafe actions.
