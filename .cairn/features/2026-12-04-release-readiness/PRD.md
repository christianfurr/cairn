# Reliable release and useful handoffs

**Goal:** make Cairn a trustworthy local repository handoff tool with a measured path from single-run alpha to wider use.

**Acceptance:** a new user can install Cairn without administrator access, create and complete dependent work, hand its context to a fresh agent, and use the local dashboard without corrupting files or bypassing declared write permissions; release claims are backed by recorded checks.

## Status

Implementation is now present and locally validated for CN-023–CN-032 and CN-034–CN-038.
Those 15 issues are closed with evidence in REVIEW.md. CN-033 CI is configured but remote
execution is unverified. CN-039 real-agent portability, CN-040 consenting-user evidence and
CN-041 the external release gate remain open. No release has shipped or been tagged.

## Scope boundary

**Alpha:** preserve the storage convention; fix accepted-input safety, concurrent supported mutations, HTTP protections, permission consistency, transitions, validation and runner lifecycle; limit active repo runners to one; provide diagnostics, clean installation, CI and accurate documentation.

**After alpha:** portable task context, literal search, map verification hints, read-only dashboard project documents, explicit agent-tool integration and a usefulness pilot.

**Out:** hosted storage, telemetry, database/search index, automatic prose generation or repair, guaranteed multi-branch ID uniqueness, parallel code editing, arbitrary provider launchers and browser Markdown editing. CN-022 remains the existing parallel-isolation issue and is not duplicated or claimed solved.

## Constraints

- Markdown remains the only durable project record. Keep the Python CLI standard library only.
- Never edit or inject `CLAUDE.md`, `AGENTS.md` or other always-loaded instructions.
- Retain existing checkouts and user changes. No worktrees are created by this plan.
- No silent data cleanup, migrations, uploads, paid model runs or release publishing.
- Locking must cover server threads and separate CLI processes; it cannot coordinate unsupported external editors or independent clones.
- Keep the HTTP default on loopback. Exposing a server beyond loopback needs its own supported access contract.
- Test actual supported platforms before advertising them. Website Bun dependencies are separate from CLI runtime dependencies.

## Delivery gates

**Alpha gate, CN-041:** all safety tasks complete; new and existing tests pass; clean-user install demonstrated; a real website production build and representative request succeed; optional integrations and unsupported platforms are stated honestly. No unexplained required failures or disguised zero-test runs.

**Beta evidence:** the selected post-alpha flows work end to end; documentation matches the shipped commands; the pilot records actual anonymized findings and maintenance costs. An empty study template does not satisfy this gate. Decide stable-release scope from those findings rather than from a feature count.

## Issues

Topological implementation order; graph edges also serialize overlapping edits to the single CLI file:

1. CN-023 reject unsafe field input.
2. CN-024 serialize ledger mutations.
3. CN-025 protect HTTP writes.
4. CN-026 enforce permission modes.
5. CN-027 share transitions.
6. CN-028 validate the issue schema.
7. CN-029 fix runner lifecycle.
8. CN-030 single active runner.
9. CN-031 diagnostics and director dependency.
10. CN-032 clean-user installation; follows CN-031 because both edit setup documentation.
11. CN-033 release CI.
12. CN-034 documentation parity.
13. CN-041 alpha evidence gate.
14. CN-035 portable context.
15. CN-036 memory search.
16. CN-037 map verification hints.
17. CN-038 dashboard project documents.
18. CN-039 portable agent setup; optional for the pilot if the chosen supported flow is sufficient.
19. CN-040 usefulness pilot; requires the context/search/map/document flows, not every future provider.

See [implementation design](IMPLEMENTATION.md), [human and agent flows](FLOWS.md), and [roadmap](../../../docs/ROADMAP.md) for execution details.
