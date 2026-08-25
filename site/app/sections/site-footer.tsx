const PRIOR_ART = [
  {
    name: "tk",
    href: "https://github.com/wedow/ticket",
    body: "Established that a beads replacement needs no database and no daemon: markdown with YAML frontmatter in a directory, a dependency graph, ready and blocked as computed views, and ids as filenames so an editor can navigate them. The priority scale and the type vocabulary here are its.",
  },
  {
    name: "beads",
    href: "https://github.com/gastownhall/beads",
    body: "Framed the problem, and its ready computation is the idea worth keeping from it. Its storage choice is the thing cairn exists to avoid, and saying so is not a criticism of the work that made the problem legible in the first place.",
  },
];

const LINK =
  "font-display text-title leading-title tracking-headline text-granite-950 underline decoration-blaze decoration-[3px] underline-offset-[6px] transition-colors hover:text-blaze-deep focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-blaze-deep";

export function SiteFooter() {
  return (
    <footer className="border-t-2 border-granite-950">
      <div className="mx-auto w-full max-w-[110rem] px-gutter py-band">
        <h2 className="font-mono text-eyebrow tracking-eyebrow text-blaze-deep uppercase">
          Prior art
        </h2>

        <p className="mt-6 max-w-[58ch] text-granite-700">
          The data model descends directly from two projects, and the debt is
          worth stating plainly rather than quietly.
        </p>

        <dl className="mt-step grid gap-x-12 gap-y-10 sm:grid-cols-2">
          {PRIOR_ART.map((item) => (
            <div key={item.name}>
              <dt>
                <a
                  href={item.href}
                  className={LINK}
                  rel="noreferrer noopener"
                  target="_blank"
                >
                  {item.name}
                </a>
              </dt>
              <dd className="mt-5 max-w-[46ch] text-granite-700">
                {item.body}
              </dd>
            </div>
          ))}
        </dl>

        <div className="mt-16 flex flex-wrap sm:mt-24 items-center justify-between gap-x-8 gap-y-4 border-t border-granite-300 pt-6 font-mono text-eyebrow tracking-eyebrow text-granite-600 uppercase">
          <p>MIT licensed</p>
          <p>Copyright 2026 Christian Furr</p>
          <a
            href="#top"
            className="text-granite-950 transition-colors hover:text-blaze-deep focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-blaze-deep"
          >
            Back to the trailhead
          </a>
        </div>
      </div>
    </footer>
  );
}
