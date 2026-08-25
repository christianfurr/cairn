import { SectionHead } from "../components/section-head";

export function ThePromise() {
  return (
    <section
      aria-labelledby="promise-title"
      id="the-promise"
      className="marks-5 pb-band"
    >
      <SectionHead
        index="04 / Guarantee"
        title="The promise"
        stones={5}
        id="promise-title"
      />

      {/* The single inversion on the page. A granite plate set into the trail. */}
      <div className="mt-step bg-granite-950 px-6 py-12 text-paper sm:px-12 sm:py-16 lg:px-16 lg:py-20">
        <p className="max-w-[16ch] text-balance font-display text-plate leading-headline tracking-headline text-paper uppercase">
          Markdown is the only source of truth
        </p>

        <div className="mt-10 h-px w-24 bg-blaze" />

        <p className="mt-10 max-w-[56ch] text-lede leading-lede text-granite-300">
          Delete the CLI. Delete the skill. Every issue, every plan, every
          review is still sitting there, readable in any editor, greppable from
          any shell, diffable in any code review you already run. There is no
          export step, because there is nothing to export it out of.
        </p>

        <p className="mt-8 max-w-[56ch] text-granite-400">
          The files are the product. The CLI is a convenience over writes a
          person could have made by hand, which is the reason editing them
          directly is always legitimate and never corrupts anything.
        </p>

        <pre
          tabIndex={0}
          role="group"
          aria-label="Finding every open issue with grep"
          className="mt-10 overflow-x-auto border border-granite-800 bg-granite-900 px-4 py-4 font-mono text-code text-blaze-pale focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-blaze"
        >
          {'grep -rn "status: open" .cairn/issues/'}
        </pre>
      </div>
    </section>
  );
}
