# Decisions

Append-only, newest last. An entry earns its place only if a future session might otherwise
re-litigate the choice. Git already holds the changelog.

- 2026-08-24 Markdown is the only source of truth, and there is no database. Beads stores issues in
  an embedded Dolt database and disclaims its own JSONL export as "not the source of truth or a
  backup", and its schema version guard means an older binary refuses to open a migrated database.
  That makes project history hostage to a binary version. Cairn's promise is the inverse: delete the
  tool and the data is still readable in any editor.

- 2026-08-24 Status lives in frontmatter, not in a directory name. `mdpm` puts status in the path and
  argues that "a stale `status:` frontmatter field doesn't lie about where a file lives", which is a
  fair point. Rejected anyway, because cairn cross-links issues to PRDs, reviews, and commit
  messages, and a path that changes on every state transition breaks every link pointing at it and
  churns git history with renames. A directory goes stale the same way when an agent forgets to move
  the file.

- 2026-08-24 `blocks` is not a stored field and `blocked` is not a status. Both are derived. Two
  copies of one fact disagree eventually, and a stored `blocked` that contradicts the dependency
  graph is worse than no field, because an agent reads it and stops.

- 2026-08-24 Sequential ids (`CN-014`) over beads-style hash ids (`bd-a1b2`). Hashes exist to prevent
  merge collisions when parallel agents create issues on different branches, which is a real
  problem. Accepted the risk because sequential ids are far easier for a person to say, and because
  the planner creates issues in one serialized pass. If parallel creation becomes common the fix is a
  per-branch id prefix, not hashes.

- 2026-08-24 The CLI writes as well as reads, chosen over a read-only script. The mitigation is
  structural rather than a promise: no cache, no index, no database, atomic writes via temp file plus
  rename, and every field it writes is one a person could have typed by hand.

- 2026-08-24 The CLI is single-file Python 3 with stdlib only. Bash was the alternative, and it is
  what `tk` proved works, but YAML parsing and graph traversal in bash is where subtle bugs live, and
  this tool writes to your data. TypeScript would have matched the house stack but adds an install
  step to a skill that should have none.

- 2026-08-24 Nothing in cairn ever writes to `CLAUDE.md` or `AGENTS.md`. Beads and Backlog.md both
  inject a managed instruction block. That block is what got beads removed from this machine, because
  it contradicted the owner's own workflow while claiming to be guidance rather than override.

- 2026-08-24 Deleted `site/CLAUDE.md` and `site/AGENTS.md`, which `bun create next-app` generated. The
  AGENTS.md carried a managed block whose own text reads "This block is written and re-added by
  `next dev`", which is the exact behavior cairn exists to oppose, shipped by the framework. Worth
  knowing that it returns on the next `next dev` run, so deleting it is a statement rather than a
  fix. Cairn's answer is not to fight the injection but to keep repo knowledge somewhere an agent
  chooses to read.

- 2026-12-04 Supported ledger writers use transient OS locks around read-modify-write, while
  runner locks are separate so one active dashboard agent can invoke the CLI. Neither is
  durable project state or isolation from external editors. Full concurrent code isolation
  stays deferred until canonical-ledger reconciliation is designed.

- 2026-12-05 Managed workers share canonical Markdown through a Git-common-directory coordinator,
  while code is isolated in per-attempt worktrees. Integration is serialized and approved against
  an exact checked candidate. Manual mode supports existing terminal tools without model accounts;
  fixed provider adapters are optional and do not claim an OS sandbox or enforced spending cap.
