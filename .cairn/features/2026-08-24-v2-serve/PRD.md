# Cairn v2: `cairn serve`

**Goal:** a local page, opened with one command, where you can read the whole ledger, change issue
state by clicking, hand work to an agent from a prompt box, and watch the PRD get written and the
issues close as it happens.

**Acceptance:** run `cairn serve` in any repo with a `.cairn/`, open the printed URL, type a
feature request, and watch a PRD appear and issues move from open to closed on the board without
touching a terminal.

## Scope boundary

**In.** A read and write view of `.cairn/`. The issue graph with dependencies. `MAP.md`,
`DECISIONS.md`, PRDs, and reviews rendered. Status changes by click. A prompt box that runs an agent
and streams its work into the page. Live board updates while the agent works.

**Out, and why.**

- **Any new dependency, in either language.** The driver spawns the `claude` binary the user already
  has rather than importing the Agent SDK. If v2 cannot be built without an npm install, the design
  is wrong and the answer is to cut features, not to add the dependency.
- **Auth, accounts, multi-user.** It binds to localhost. Your issues are files on your disk.
- **A hosted version.** There is nothing to host.
- **Editing prose in the browser.** Issue fields are editable; `MAP.md`, PRDs, and reviews are
  read-only in v2. A markdown editor is a project of its own and the files are already open in your
  editor.
- **Framework UI.** The page is one self-contained HTML document served by the CLI. The landing
  page's granite palette carries over, hand-written rather than imported, because the CLI cannot
  depend on a build step.

## Constraints

- Python 3 standard library only. `http.server`, `json`, `subprocess`, `mimetypes`.
- Markdown stays the only source of truth. Every write the page makes goes through the same parse
  and save path the CLI uses, so a browser edit and a hand edit produce identical files.
- Binds to `127.0.0.1` and never to `0.0.0.0`. It runs while you use it and stops when you close it,
  because a background daemon is the thing cairn exists to avoid.
- The page works with the agent half disabled. If `claude` is not on `PATH`, the board still reads
  and writes, and the prompt box says why it is unavailable rather than failing silently.
- No em-dashes.

## The agent bridge

```
POST /run  {"prompt": "..."}   spawns: claude -p <prompt> --output-format stream-json --verbose
                               relays each JSON event to the page over SSE
GET  /events                   SSE: agent events plus ledger change notifications
GET  /api/issues               the parsed ledger
POST /api/issues/<id>          a field change, written through the CLI's own save path
```

Verified available: `claude 2.1.245`, and `--output-format stream-json` with `--print` streams
realtime events.

Ledger changes are detected by polling `.cairn/` modification times on the server side, so a file
the agent writes, a file you write in your editor, and a change made in the page all reach the board
the same way. There is one detection path, not three.

## Risks

- **The prompt box runs an agent with real permissions on your repo.** That is the point, and it is
  also the sharpest edge in the whole project. v2 shows the agent's tool calls as they stream, so
  the page is a window rather than a black box. Anything stronger, like an approval gate per tool
  call, is a v3 question.
- **SSE plus subprocess plus a stdlib HTTP server is the least boring part of this.** `http.server`
  is single-threaded by default, so a streaming response would block every other request. The
  threading variant is required, and that is a real place to get it wrong.

## Issues

Written once the v1 test suite lands and the branch is merged.
