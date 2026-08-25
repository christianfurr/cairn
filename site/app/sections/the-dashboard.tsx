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
    can: "Write files. Shell commands still need approval, which means they are still denied.",
  },
  {
    mode: "all",
    can: "Everything. Every gate is removed, so the run does not stop to check with you.",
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
          {"cairn serve --open\n"}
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
        A prompt box hands work to the <Cmd>claude</Cmd> binary you already
        have, streams its tool calls as they happen, and the board updates as
        issues move. There is one detection path rather than two: the server
        watches file modification times, so a change from the agent, from the
        CLI in another terminal, or from your editor all arrive the same way.
      </p>

      <figure className="mt-step">
        <div className="overflow-x-auto border border-granite-300 bg-paper-deep">
          {/* Unoptimised on purpose: one static asset, and next/image would
              pull a runtime into a page that ships no JavaScript at all. */}
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src="/dashboard.png"
            alt="The cairn dashboard, dark. A ribbon across the top counts one ready issue, none in progress, none blocked and twenty closed. Below it the single ready issue sits in a raised card while the twenty finished ones stay collapsed behind their count. A rail down the right side lists two chats, then a timeline of one agent run: a Read that ran, a cairn close that ran, a git push that failed with the reason it needed approval, a table of the resulting issue record, and an edit still pending."
            width={1440}
            height={920}
            className="block h-auto w-full min-w-[52rem] max-w-none"
          />
        </div>
        <figcaption className="mt-4 max-w-[58ch] text-note text-granite-600">
          Cairn showing its own ledger, with one agent run in the rail. Every
          tool call carries what happened to it: green ran, red refused with the
          reason, hollow still pending. The run asked to push and was told no,
          and the page says so instead of implying the work is done.
        </figcaption>
      </figure>

      <div className="mt-step border-t border-granite-300 pt-8">
        <h3 className="text-balance font-display text-title leading-title tracking-headline text-granite-950">
          What a run may do without you
        </h3>
        <p className="mt-4 max-w-[58ch] text-granite-700">
          <Cmd>--allow</Cmd> decides that, and it is the only knob.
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
        A run costs real money. Roughly thirty cents for something trivial, and
        more than that for work worth handing over, so the page prints the cost
        when the run finishes rather than leaving you to find it on a bill
        later.
      </p>
    </section>
  );
}
