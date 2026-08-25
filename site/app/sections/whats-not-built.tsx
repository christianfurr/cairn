/**
 * A coda, not a numbered section. The cairn is complete at Install, so this
 * carries no stone and no index numeral. It exists because the honest answer
 * to "is this finished" is more useful to a reader than a feature list.
 */

type Item = {
  title: string;
  body: string;
  tag: string;
};

const ITEMS: Item[] = [
  {
    title: "A local dashboard",
    tag: "planned",
    body: "A page you run on your own machine that reads .cairn directly: the issue graph, the map, every PRD and review, and a prompt box that hands work to an agent so you can watch the PRD get written and the issues close as it goes. Nothing here needs a server or an account, because the data is already files on disk. This is the next real piece of work.",
  },
  {
    title: "A test suite for the CLI",
    tag: "CN-004",
    body: "The CLI writes to your data, so this is the highest-value follow-up rather than a nicety. Round-trip byte identity is the case that matters most, because a parser that silently reformats a file it misread is worse than one that refuses to open it.",
  },
  {
    title: "Dark mode",
    tag: "not started",
    body: "This page commits to granite in daylight. A half-tuned dark variant would read worse than a committed light one, so there is not one yet.",
  },
];

const NOT_PLANNED = [
  ["An MCP server", "The CLI and the skill already cover every path an agent takes, and a second interface is a second thing to keep honest."],
  ["A hosted service", "Your issues are files in your repository. There is nothing to host and nobody to trust."],
  ["Cross-repo rollup", "A registry of repositories is state living outside any repository, which is the premise this is built against."],
];

export function WhatsNotBuilt() {
  return (
    <section
      aria-labelledby="roadmap-title"
      id="roadmap"
      className="border-t border-granite-300 pt-band pb-band"
    >
      <p className="font-mono text-eyebrow uppercase tracking-eyebrow text-blaze-deep">
        Beyond the trailhead
      </p>

      <h2
        id="roadmap-title"
        className="mt-5 text-balance font-display text-headline leading-headline tracking-headline text-granite-950"
      >
        What is not built yet
      </h2>

      <p className="mt-step max-w-[58ch] text-lede leading-lede text-granite-800">
        Cairn is early and it is one person&rsquo;s tool so far. Everything below is
        absent today. It is listed here rather than implied, because a project
        page that describes plans in the present tense is how software starts
        lying about itself.
      </p>

      <ul className="mt-step space-y-10 sm:space-y-12">
        {ITEMS.map((item) => (
          <li
            key={item.title}
            className="grid grid-cols-1 gap-x-8 gap-y-4 border-t border-granite-300 pt-8 sm:grid-cols-[minmax(0,1fr)_auto]"
          >
            <div className="min-w-0 sm:order-1">
              <h3 className="text-balance font-display text-title leading-title tracking-headline text-granite-950">
                {item.title}
              </h3>
              <p className="mt-4 max-w-[58ch] text-granite-700">{item.body}</p>
            </div>
            <span className="font-mono text-note uppercase tracking-eyebrow text-granite-500 sm:order-2 sm:pt-2">
              {item.tag}
            </span>
          </li>
        ))}
      </ul>

      <div className="mt-step border-l-2 border-blaze pl-6 sm:pl-8">
        <h3 className="font-display text-title leading-title tracking-headline text-granite-950">
          And what will not be built
        </h3>
        <dl className="mt-5 space-y-4">
          {NOT_PLANNED.map(([title, why]) => (
            <div key={title} className="max-w-[58ch]">
              <dt className="font-mono text-note text-granite-950">{title}</dt>
              <dd className="mt-1 text-granite-700">{why}</dd>
            </div>
          ))}
        </dl>
      </div>
    </section>
  );
}
