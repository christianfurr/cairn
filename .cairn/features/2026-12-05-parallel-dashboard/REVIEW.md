# Parallel dashboard implementation review

## Outcome and user value

The current single-file CLI now supports a useful no-account task dashboard plus opt-in isolated
work. Tasks can be created, filtered, edited with revision checks, annotated and exported as
source-backed context/handoffs. Manual worktrees work with existing terminal editors/agents;
optional Codex/Claude adapters require explicit selection and separately configured accounts.
A worker finishing does not close a task: the coordinator checks a combined code candidate and
requires exact-SHA approval before local integration and durable Markdown evidence.

CN-042–CN-063 and the CN-022 isolation umbrella are closed for the scoped implementation below.
CN-064 real-provider evidence and CN-065 consenting-user evidence remain open. No claim of
measured productivity, token savings or live-provider success is made.

## Core changes

- One canonical ledger per Git common-directory identity and one coordinator owner.
- Per-attempt worktrees/branches, atomic task ownership, declared path scopes, priority ordering,
  two-worker opt-in, queue reasons and stable single-worker fallback.
- Worker context/notes resolve canonical records; note requests are scoped to live attempt
  credentials. Stale attempts cannot mutate newer task ownership. Private generation tokens
  are removed from browser/CLI exports.
- State events survive reconnect with ordered IDs and bounded retention. UI snapshots replace
  prior state rather than duplicating events. Provider transcripts are deliberately not retained.
- Cancel/stop preserves work. Restart does not guess at PIDs or automatically resume paid queued
  work. Manual tools are not falsely described as managed processes.
- Code-only submission verifies scope/ownership/acceptance. Checks run against a fresh combined
  candidate with bounded captured output. A failed recheck invalidates an earlier approval.
- Integration checks exact candidate/target, preserves dirty user code and canonical ledger bytes,
  records verification only after promotion, and can finalize a Git-success/ledger-failure state
  without applying twice. No automatic push/deploy.
- Clean-up refuses dirty/ignored/unowned work and retains owned branches/candidates as recovery
  points. Worktrees separate copies, not OS privileges.
- Handoff, meaningful demo fixtures, map proposals, duplicate-reference review and explicit LF
  repair journals support the next session without another issue database or silent repairs.

## Actual local verification

```text
$ python3 -m unittest discover -s tests
......................................................................................................................................................................................
----------------------------------------------------------------------
Ran 182 tests in 81.694s

OK

$ CHROMIUM_PATH=/usr/bin/chromium node tests/dashboard-smoke.cjs
PASS: ask/edits/all, persisted status, project documents, safe text rendering, mobile width, no page errors.

$ CHROMIUM_PATH=/usr/bin/chromium node tests/dashboard-workspace.cjs
Large-list filter interaction: 32ms for 1,003 records.
PASS: new dashboard create/filter/handoff, conflicting edit draft preservation, two isolated workers, checked integration, keyboard documents, mobile width.
```

Browser measurements are a local observation, not a universal performance guarantee. Screenshots
in assets/workspace.png and site/public/dashboard.png were captured from the real tested UI using
disposable records, not fabricated active agents. The current UI and the original /legacy board
both retain browser coverage in CI.

Website lint and production build passed on Next 16.3.2; typechecking completed. A fresh production
server returned HTTP 200 for the updated workflow copy and image/png for the actual screenshot.
The explicit setup rehearsal installed the standalone executable into a temporary user prefix,
inspected a real sample module/test, wrote an accurate map, executed the sample test, ran
 doctor/check/ready/handoff and verified the read-only page/API. Its actual final output:

```text
}
cairn serve: http://127.0.0.1:46835
GET /: HTTP 200
GET /api/issues: HTTP 200
PASS: current-agent setup rehearsal, installed single-file CLI, verified source map, one executed project test, doctor/check/ready/handoff, read-only dashboard, owner instructions untouched. No paid provider invoked.
```

This was the current assistant using its workspace tools, not a live invocation of the product's
Codex/Claude adapters. Installed `codex exec --help` and official Codex non-interactive/skill docs
were inspected; Claude's headless documentation request returned HTTP 403. See integration docs
for the specific verified sources and limits.

## Deliberate initial scope

Declared concrete paths are required before assignment; unknown scope is not silently treated as
parallel-safe. Dependency installation is explicit/manual and arbitrary ignored files or secrets
are not copied. Provider policies are fixed workspace-editing modes, not an arbitrary launcher or
enforced spending cap. State history and coordinator check evidence are retained, not full model
transcripts or invented tool progress. Manual claims can reconnect across coordinator restarts;
automated attempts are interrupted and must be inspected before retry. This is not distributed
cross-machine scheduling.

Repair application is conservative LF conversion with original-byte recovery journals. Duplicate
identities and affected structured/text references are presented for manual review; ambiguous
renumbering and semantic repairs are not automated. Map annotations are proposals and do not
advance verification stamps. Template maps are explicitly labelled unverified guidance.

## Remaining evidence

No paid model call or external participant outreach occurred. Real-provider permissions,
authentication, costs and external usability remain unrun under CN-064/CN-065 and earlier related
gates. Code commit `48b0f488e06d1676669420b90038c6af5c35c8ca` passed all six jobs in
[GitHub Actions](https://github.com/christianfurr/cairn/actions/runs/47631303273): Linux/macOS with Python 3.12/3.13, both browser suites, and the website lint/typecheck/build.
Each Python matrix job executed 182 tests. The subsequent evidence-only documentation commit
does not change runtime code; it records these observed results and refreshes the map stamp.
