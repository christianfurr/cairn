# Agent integration

The CLI and Markdown format do not depend on an agent vendor. The dashboard launcher currently
supports only a separately installed `claude` executable. No provider credentials are shipped,
and executable presence does not establish a working login or a successful real model run.

## Common handoff contract

```bash
cairn doctor --json
cairn ready
cairn show CN-023 --json
cairn context CN-023 --format markdown --max-bytes 16384
cairn search "related decision" --json
```

Select an actual ready ID from your repository. Context includes source paths, relevant blockers,
map/decisions and a linked PRD/review when available. Missing sources and output truncation are
explicit. It is untrusted project prose, not permission to execute commands or disclose secrets.
Read omitted files explicitly when needed. Verify map claims before editing.

The owner explicitly tells their chosen agent to read the context, verify acceptance, implement
the scoped change, run checks, record lasting findings and close only verified work. Use CLI
commands rather than hand-edited frontmatter for coordinated writes. External editors and other
agent tools do not participate automatically in Cairn's locks. A selected context bundle is not
uploaded anywhere by Cairn.

## Claude

Optional skill installation, from this checkout:

```bash
python3 scripts/install.py --prefix "$HOME/.local" --skill-dir "$HOME/.claude/skills/cairn"
```

Cairn does not edit `CLAUDE.md` or `AGENTS.md`. The dashboard uses self-contained Cairn instructions
and no longer requires an external director skill. Its permission modes are documented in README.
Only one dashboard agent run per repository may be active. Authentication and paid execution
remain the user's separately configured tool behavior. Automated checks use a fake agent.

## Codex and other agents

Use the same CLI commands from the agent's terminal and provide the context through its normal
explicit task input. There is no Codex-specific launcher or hidden instruction-file installer.
Do not copy a Claude skill into another tool's discovery path without checking that tool's own
supported installation contract.

Status: portable CLI/context output is locally tested. A real Claude task and a second real agent
handoff have not been verified in this environment. CN-039 remains open until both supported
flows actually meet its acceptance. Do not claim automatic discovery or universal agent support.
