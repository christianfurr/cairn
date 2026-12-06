import type { ReactNode } from "react";

import { CodeBlock } from "../components/code-block";
import { SectionHead } from "../components/section-head";

/** A command or a flag named inside prose. Same weight as the hero uses. */
function Cmd({ children }: { children: ReactNode }) {
  return (
    <code className="font-mono text-[0.92em] text-blaze-deep">{children}</code>
  );
}

const ALLOW_MODES: { mode: string; can: string }[] = [
  {
    mode: "ask",
    can: "Nothing that needs approval. A headless session has nobody to ask, so any edit is denied rather than left hanging.",
  },
  {
    mode: "edits (default)",
    can: "Edit ledger records. Explicitly assigned managed workers use the configured workspace-editing policy; provider prerequisites and costs remain visible.",
  },
  {
    mode: "all",
    can: "Enable ledger edits and retain the legacy board’s broad mode. Isolated workers do not silently escalate their permissions.",
  },
];

export function TheDashboard() {
  return (
    <section
      aria-labelledby="dashboard-title"
      id="the-dashboard"
      className="pb-band"
    >
      <SectionHead
        index="06 / Dashboard"
        title="The dashboard"
        stones={6}
        id="dashboard-title"
      />

      <p className="mt-step max-w-[58ch] text-lede leading-lede text-granite-800">
        One command opens one page on loopback, served by the same single file
        as the rest of the CLI, standard library only. There is nothing to
        install for it and nothing to log into.
      </p>

      <div className="mt-step max-w-[52rem]">
        <CodeBlock label="shell" caption="Opening the dashboard in a browser">
          {"cairn serve --parallel --open\n"}
        </CodeBlock>
      </div>

      <p className="mt-step max-w-[58ch] text-granite-700">
        The board reads <Cmd>.cairn</Cmd> directly, so nothing is duplicated
        and nothing can drift. Clicking a status writes through the same path
        the CLI uses, and the resulting file is byte for byte what{" "}
        <Cmd>cairn close</Cmd> would have written. That is the whole reason the
        page is safe to use on a repository you care about: it has no store of
        its own to disagree with.
      </p>

      <p className="mt-8 max-w-[58ch] text-granite-700">
        Tasks, Agents, Review and Project give the work a clear path: choose a
        ready task, inspect its context, assign an isolated worker, then review
        the exact code and run a combined check before local integration. Manual
        workers use your existing terminal agent; Codex and Claude launches are
        explicit and require your separately configured account.
      </p>

      <figure className="mt-step">
        <div className="overflow-x-auto border border-granite-300 bg-paper-deep">
          {/* Unoptimised on purpose: one static asset, and next/image would
              pull a runtime into a page that ships no JavaScript at all. */}
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src="/dashboard.png"
            alt="Cairn task workspace with search and filters, a task list, acceptance criteria, dependency navigation and source-backed context. Screenshot uses disposable demo records."
            width={1280}
            height={1248}
            className="block h-auto w-full min-w-[52rem] max-w-none"
          />
        </div>
        <figcaption className="mt-4 max-w-[58ch] text-note text-granite-600">
          A disposable example showing the task workspace after a checked local
          integration. Task records remain Markdown; the dashboard makes scope,
          acceptance and review decisions visible.
        </figcaption>
      </figure>

      <div className="mt-step border-t border-granite-300 pt-8">
        <h3 className="text-balance font-display text-title leading-title tracking-headline text-granite-950">
          What a run may do without you
        </h3>
        <p className="mt-4 max-w-[58ch] text-granite-700">
          <Cmd>--allow</Cmd> controls ledger editing. Parallel workers are opt-in with <Cmd>--parallel</Cmd>; no agent starts just because the page loads.
        </p>
        <dl className="mt-5 space-y-4">
          {ALLOW_MODES.map((entry) => (
            <div key={entry.mode} className="max-w-[58ch]">
              <dt className="font-mono text-note font-medium text-blaze-deep">
                {entry.mode}
              </dt>
              <dd className="mt-1 text-granite-700">{entry.can}</dd>
            </div>
          ))}
        </dl>
      </div>

      <p className="mt-step max-w-[58ch] border-l-2 border-blaze pl-6 text-granite-800 sm:pl-8">
        The task dashboard and manual worktrees need no model account. Provider
        runs may incur charges, and Cairn does not enforce a spending cap. A
        provider finishing does not mark a task verified or integrate its changes.
      </p>
    </section>
  );
}
