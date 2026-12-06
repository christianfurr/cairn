# Integrate Cairn into the workflow you already use

Cairn handles the steps around a coding session: choose eligible work, supply relevant memory,
isolate edits, inspect verification and leave a useful handoff. Your existing model/editor still
writes the code. The CLI remains Python standard library only; no model account is required for
tracking, context exports, the local dashboard or manual worktrees.

## A useful starting loop

```bash
cairn doctor
cairn ready
cairn show CN-001 --json
cairn context CN-001 --format markdown --max-bytes 16384
cairn handoff CN-001 --format markdown
```

Use an actual task ID. Context includes source paths and relevant blockers/project records.
Handoff adds unfinished work, next-ready candidates and active/unreviewed attempt summaries.
Both disclose truncation and missing evidence. Neither uploads context, executes repository prose,
changes instruction files or pretends a map is guaranteed current.

## Codex CLI

Official documentation confirms `codex exec` for non-interactive tasks, workspace-edit sandbox
selection, and user skills under `$HOME/.agents/skills`. The installed CLI help was checked too.
Optional explicit skill installation:

```bash
python3 scripts/install.py --prefix "$HOME/.local" --agent codex
```

You may provide a handoff directly to a normal Codex session. For isolated coordinated work, start
Cairn's dashboard, select a ready task with declared paths, and choose Codex. The adapter uses
`codex exec --sandbox workspace-write` and a task/map/decision snapshot. Presence on PATH is not
proof of a working login. We did not make a real paid provider call during implementation.

Codex sandbox/network policy can restrict localhost note forwarding or environment initialization.
Do not broaden permissions silently to get around that. Preserve the finding in the workspace
and use the owning coordinator or manual handoff if the configured policy blocks it.

Sources inspected: [non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode),
[skills](https://learn.chatgpt.com/docs/build-skills), and local `codex exec --help`.

## Claude Code

```bash
python3 scripts/install.py --prefix "$HOME/.local" --agent claude
```

Choose Claude explicitly in Agents after installing/configuring Claude Code yourself. The adapter
uses print mode, acceptEdits, self-contained task context and a narrow allowed tool set. It does
not require an external director skill. If a shell check is unavailable under the provider's
permissions, preserve that limitation; the review coordinator runs the user's explicit check.

Claude's real authentication, permission and billing behavior is unverified here. The official
headless page returned HTTP 403 from this environment. Automated tests use a fake provider process,
not a claim that a live Claude task passed. The original `/legacy` chat UI remains available.

## Cursor, VS Code and Copilot Chat

Use the manual-worker path with the editor/agent you already have:

```bash
cairn work start CN-001 --parallel
# Open the returned workspace path in your editor.
# Inside that directory, supported Cairn reads resolve the canonical task ledger:
cairn context CN-001
# Back in the canonical project, after stopping external edits:
cairn work submit RUN_ID
cairn work diff RUN_ID
cairn work check RUN_ID --check 'python3 -m unittest discover'
cairn work integrate RUN_ID --sha EXACT_CHECKED_CANDIDATE_SHA
```

Replace placeholders with IDs/hashes returned by the commands. Stop the external agent before
submission; Cairn cannot terminate a manual editor process it did not launch. Structured worker
mutations are limited to notes on the owned live task; stale/foreign attempts cannot update it.
Worker-local `.cairn` edits are not canonical and cannot silently enter code integration.

This is a terminal/context integration, not a native Cursor/Copilot plugin or an assertion that
every editor discovers Cairn skills automatically. Never inject blocks into owner instructions.

## GitHub coding agent and PR workflows

GitHub's official coding-agent documentation describes issue-to-pull-request work and review.
You can commit Cairn records and include a selected task/handoff in that workflow yourself.
The local coordinator does not control GitHub's remote execution or synchronize two trackers.
No issues, comments, paid jobs or PRs are created automatically by Cairn.

Source inspected: [GitHub cloud agent](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent).

## Review and recovery

The dashboard's Review view tests a code-only candidate from the current target and binds approval
to its exact SHA. It rechecks ownership, acceptance, scope, candidate cleanliness and the target tip.
Dirty user code and conflicts stop promotion. Evidence is recorded in Markdown only after local
integration succeeds; nothing pushes or deploys automatically. If promotion succeeds but ledger
finalization fails, `cairn work finalize RUN_ID` reconciles the accepted ancestry without applying
changes twice.

One canonical ledger is registered per Git common-directory identity. Separate clones are separate
coordination domains. Runtime manifests are private recovery metadata, not another source of task
truth. Deleting them requires inspected recovery; it does not declare unfinished work complete.

## Evidence limits

Manual/coordinator/HTTP/browser workflows are locally tested, including fake Codex launch and
cancellation. A live Claude run, a live Codex run and an external consenting-user pilot remain
unrun. Claims of time, token or cost savings are not established by the automated tests.
