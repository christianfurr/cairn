---
id: CN-033
title: Run release checks in CI
status: closed
priority: 1
type: task
feature: 2026-12-04-release-readiness
blocked_by: [CN-031, CN-032]
files: [.github/workflows/ci.yml, tests/, site/package.json]
acceptance: CI executes the meaningful Python suites and website frozen install, lint, typecheck and production build with failures preserved.
assignee:
created: 2026-12-05
closed: 2026-12-06
---

Pin Python support after testing rather than saying any Python 3. Test local-filesystem locking on declared supported platforms. Keep CLI stdlib-only; pin Bun from packageManager. Add fake-runner, HTTP, install and handoff tests. Give website build the required Google Fonts access or separately approve self-hosting; never mock fonts and report a real production build passed. Do not publish automatically.

Implementation design and user/agent flows: .cairn/features/2026-12-04-release-readiness/IMPLEMENTATION.md and FLOWS.md.

Status: partially implemented; outstanding evidence is listed in Notes.

## Notes

- 2026-12-05 CI workflow is implemented for Linux/macOS, Python 3.12/3.13, browser smoke and website checks. Local inputs pass; remote GitHub workflow execution has not been observed, so this issue remains open.
- 2026-12-06 Verified code commit 48b0f488e06d1676669420b90038c6af5c35c8ca in GitHub Actions run 47631303273: all six jobs passed, including Linux/macOS Python 3.12/3.13, 182 tests per matrix job, both browser suites and website checks.
