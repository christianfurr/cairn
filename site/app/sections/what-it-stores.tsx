import { CodeBlock, Key, Note } from "../components/code-block";
import { SectionHead } from "../components/section-head";

const TREE = `.cairn/
  MAP.md
  DECISIONS.md
  issues/
    CN-013-resolve-by-prefix.md
    CN-014-refresh-fcm-token.md
  features/
    2026-08-24-cli-v1/
      PRD.md
      REVIEW.md
`;

const FRONTMATTER: [string, string][] = [
  ["id", "CN-014"],
  ["title", "Refresh FCM token on app foreground"],
  ["status", "open"],
  ["priority", "1"],
  ["type", "feature"],
  ["feature", "2026-08-24-cli-v1"],
  ["blocked_by", "[CN-013]"],
  ["files", "[src/lib/push.ts, src/app/layout.tsx]"],
  [
    "acceptance",
    "Token refreshes within 2s of foreground, visible in the network tab.",
  ],
  ["assignee", "Christian Furr"],
  ["created", "2026-08-24"],
  ["closed", ""],
];

const FILES = [
  {
    path: "MAP.md",
    body: "How to navigate this repo. Entry points, where things live, how data moves, the real build and test commands, and the gotchas found the hard way. It carries a verified_at_sha stamp, because a stale map is worse than no map when agents trust it.",
  },
  {
    path: "DECISIONS.md",
    body: "Append only, one dated line per architectural decision. An entry earns its place only if a future session might otherwise re-litigate it. Git already holds the changelog.",
  },
  {
    path: "issues/",
    body: "One file per issue. The id lives in the filename, so CN-014 is clickable in an editor and greppable in a shell, and the slug after it carries no meaning at all.",
  },
  {
    path: "features/",
    body: "A directory per feature holding the PRD that produced the issues and the REVIEW that recorded what was found, what was fixed, and what was waived and why.",
  },
];

export function WhatItStores() {
  return (
    <section
      aria-labelledby="stores-title"
      id="what-it-stores"
      className="marks-4 pb-band"
    >
      <SectionHead
        index="03 / Storage"
        title="What it stores"
        stones={4}
        id="stores-title"
      />

      <p className="mt-step max-w-[58ch] text-lede leading-lede text-granite-800">
        One directory, committed with the code. Every file in it is a file a
        person could have written by hand, and nothing in it is derived twice.
      </p>

      <div className="mt-step grid gap-8 lg:grid-cols-[minmax(0,0.78fr)_minmax(0,1fr)] lg:items-start lg:gap-12">
        <div className="space-y-step">
          <CodeBlock label=".cairn/" caption="The .cairn directory layout">
            {TREE}
          </CodeBlock>

          <dl className="grid gap-x-8 gap-y-7 sm:grid-cols-2 lg:grid-cols-1">
            {FILES.map((file) => (
              <div key={file.path}>
                <dt className="font-mono text-note font-medium text-blaze-deep">
                  {file.path}
                </dt>
                <dd className="mt-2 max-w-[46ch] text-granite-700">
                  {file.body}
                </dd>
              </div>
            ))}
          </dl>
        </div>

        <CodeBlock
          label="issues/CN-014-refresh-fcm-token.md"
          caption="A complete issue file, frontmatter and body"
        >
          {"---\n"}
          {FRONTMATTER.map(([key, value]) => (
            <span key={key}>
              <Key>{key}</Key>
              {value ? `: ${value}\n` : ":\n"}
            </span>
          ))}
          {"---\n\n"}
          <Note>
            {
              "Context, approach, and anything the next agent needs\nthat the title does not carry.\n\n## Notes\n\n- 2026-08-24 Found the existing listener in\n  `src/app/layout.tsx:41`. Reused it.\n"
            }
          </Note>
        </CodeBlock>
      </div>

      <p className="mt-step max-w-[58ch] border-l-2 border-blaze pl-6 text-granite-800 sm:pl-8">
        <strong className="font-medium text-granite-950">
          blocked is not a status.
        </strong>{" "}
        It is computed from blocked_by, so a stored flag can never drift out of
        agreement with the dependency graph. Nothing is stored that can be
        derived, because two copies of one fact will disagree eventually, and
        then an agent trusts the wrong one.
      </p>
    </section>
  );
}
