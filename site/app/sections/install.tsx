import { CodeBlock } from "../components/code-block";
import { SectionHead } from "../components/section-head";

const STEPS = [
  {
    numeral: "01",
    title: "Clone it",
    label: "shell",
    code: "git clone https://github.com/christianfurr/cairn.git\n",
    body: "The format specification lives in docs/DESIGN.md. Where the CLI or the skill disagrees with that document, the document wins.",
  },
  {
    numeral: "02",
    title: "Give the agent the convention",
    label: "shell",
    code: "cp -r cairn/skills/cairn ~/.claude/skills/cairn\n",
    body: "The skill teaches the agent to read .cairn/MAP.md before touching code, and to leave the next one a trail on the way out. Nothing is written into your CLAUDE.md, and nothing rewrites it later.",
  },
];

export function Install() {
  return (
    <section aria-labelledby="install-title" id="install" className="marks-6 pb-band">
      <SectionHead
        index="05 / Setup"
        title="Install"
        stones={6}
        id="install-title"
      />

      <p className="mt-step max-w-[58ch] text-lede leading-lede text-granite-800">
        This is early. There is no package to publish yet and no install script
        to run, so there are two steps and both of them are files.
      </p>

      <ol className="mt-step space-y-10 sm:space-y-12">
        {STEPS.map((step) => (
          <li
            key={step.numeral}
            className="grid grid-cols-1 gap-x-8 gap-y-5 border-t border-granite-300 pt-8 sm:grid-cols-[auto_minmax(0,1fr)]"
          >
            <span
              aria-hidden="true"
              className="font-display text-index leading-none tracking-headline text-granite-300 sm:w-[3.5ch]"
            >
              {step.numeral}
            </span>
            <div className="min-w-0">
              <h3 className="text-balance font-display text-title leading-title tracking-headline text-granite-950">
                {step.title}
              </h3>
              <div className="mt-5 max-w-[52rem]">
                <CodeBlock label={step.label} caption={`Step ${step.numeral}: ${step.title}`}>
                  {step.code}
                </CodeBlock>
              </div>
              <p className="mt-5 max-w-[58ch] text-granite-700">{step.body}</p>
            </div>
          </li>
        ))}
      </ol>

      <p className="mt-step max-w-[58ch] border-l-2 border-blaze pl-6 text-granite-800 sm:pl-8">
        That is the whole install. Point an agent at a repository and the first
        thing it writes is the map, so the second session on that repo costs
        less than the first.
      </p>
    </section>
  );
}
