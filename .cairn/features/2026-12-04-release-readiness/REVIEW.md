# Release-readiness implementation review

## Confirmed fixes

The input, concurrent-write, local HTTP, permission, transition, schema and subprocess findings
from the initial release review now have implementation and regression coverage. Supported
writers hold a repo lock from reload to save; arbitrary external editors and separate branches
are outside that coordination. Runner locks are separate and limit the dashboard to one active
repo runner. Raw child stderr is drained continuously with bounded retained diagnostics.

Implemented features: doctor, portable bounded task context, literal memory search, map-change
hints, read-only dashboard document navigation and an explicit user-prefix installer. Updated
README, site copy, skill, spec and map describe these actual behaviors.

Closed after local validation: CN-023 through CN-032 and CN-034 through CN-038 (15 issues).
CN-022 remains open: single-run mitigation is not parallel working-tree isolation.

## Verification

Actual local command and output; no paid agent or external user was invoked.

```text
$ python3 -m unittest discover -s tests
..........................................................................................................................................................
----------------------------------------------------------------------
Ran 154 tests in 48.330s

OK

$ CHROMIUM_PATH=/usr/bin/chromium node tests/dashboard-smoke.cjs
PASS: ask/edits/all, persisted status, project documents, safe text rendering, mobile width, no page errors.
```

The 154 tests include the original 126 plus behavior regressions for CR/LF input, leading-space
syntax bypass, concurrent same-title IDs, retained concurrent notes, crash lock release, schema
and calendar-date diagnostics, HTTP Host/Origin/token/media-type/size/JSON guards, transition
byte parity, cross-registry runner refusal, early cancellation, failed spawn, full stderr pipes,
malformed stream events, context truncation/provenance, external-symlink exclusion, map hints,
optional-runner diagnostics and clean repeatable installation with conflict preservation.

Website checks on the actual checkout:

```text
$ bun run lint
$ eslint

$ NEXT_TELEMETRY_DISABLED=1 bun run build
▲ Next.js 16.3.2 (Turbopack)
✓ Compiled successfully in 532ms
  Finished TypeScript in 2.0s
Route (app)
┌ ○ /
├ ○ /_not-found
└ ○ /icon.svg

Production smoke: PASS: rebuilt production website root HTTP 200; updated install instructions rendered.
```

The production smoke started a fresh Next server on port 3001, asserted current install content,
and stopped only its own process group. The browser smoke used a disposable repository and
verified persisted edits, ask/edits/all UI/API agreement, keyboard navigation, text rendering,
390px viewport containment and no page errors.

## Outstanding evidence and limitations

- CN-033: workflow files exist, but remote GitHub runs were not executed here. Only Linux with
  Python 3.12 is locally verified; macOS and Python 3.13 matrix results remain unobserved.
- CN-039: Claude is absent, and a real second-agent integration is not available. Fake subprocess
  tests verify the launcher mechanics, not actual provider authentication or permission behavior.
- CN-040: docs/PILOT.md is a protocol, not completed user research. No outreach or user data was
  collected. Claims of time, token or cost savings remain unproven.
- CN-041 remains open pending external evidence. No alpha/stable tag, push, GitHub release,
  deployment or environment publication was performed by this implementation.
- Unix flock/local-filesystem support only; no guarantee for external editors, independent
  branches or network filesystems. Changes remain in the existing checkout for review.

## Waived for this iteration

Multi-writer code isolation remains CN-022, mitigated only by a single dashboard runner.
Automatic repair, general provider launchers, browser prose editing and hosted services remain
out of scope. The user can use the CLI and board without Claude while external gates are pending.
