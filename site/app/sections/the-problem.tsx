import { SectionHead } from "../components/section-head";

const PROBLEMS = [
  {
    numeral: "01",
    title: "Agents wake up with no memory",
    body: "Every session starts cold. The model re-reads the same directories, re-derives the same architecture, and re-learns the same three footguns the last session already found and then forgot. You pay for that discovery again on every single handoff, and none of it accumulates anywhere.",
  },
  {
    numeral: "02",
    title: "Your history is hostage to a binary",
    body: "beads put issues in an embedded Dolt database and disclaimed its own JSONL export as neither the source of truth nor a backup. An old binary cannot open a migrated database, so the project's history is only as durable as the schema version of the tool that wrote it. When the tool moves on, your history moves with it.",
  },
  {
    numeral: "03",
    title: "The tracker fights your workflow",
    body: "Trackers that want an agent to use them inject a managed instruction block into your CLAUDE.md and rewrite it on their own schedule. The file you use to describe how you work becomes a file the tool edits, and two sets of instructions end up arguing inside the same context window.",
  },
];

export function TheProblem() {
  return (
    <section
      aria-labelledby="problem-title"
      id="the-problem"
      className="marks-3 pb-band"
    >
      <SectionHead
        index="02 / Failure modes"
        title="The problem"
        stones={3}
        id="problem-title"
      />

      <ol className="mt-step">
        {PROBLEMS.map((item) => (
          <li
            key={item.numeral}
            className="grid grid-cols-1 gap-x-8 gap-y-4 border-b border-granite-300 py-8 sm:grid-cols-[auto_minmax(0,1fr)] sm:py-10"
          >
            <span
              aria-hidden="true"
              className="font-display text-index leading-none tracking-headline text-granite-300 sm:w-[3.5ch]"
            >
              {item.numeral}
            </span>
            <div className="max-w-[62ch]">
              <h3 className="text-balance font-display text-title leading-title tracking-headline text-granite-950">
                {item.title}
              </h3>
              <p className="mt-4 text-granite-700">{item.body}</p>
            </div>
          </li>
        ))}
      </ol>
    </section>
  );
}
