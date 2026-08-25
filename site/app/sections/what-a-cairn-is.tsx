import { SectionHead } from "../components/section-head";

export function WhatACairnIs() {
  return (
    <section
      aria-labelledby="what-title"
      id="what-a-cairn-is"
      className="marks-2 pb-band"
    >
      <SectionHead
        index="01 / Definition"
        title="What a cairn is"
        stones={2}
        id="what-title"
      />

      <div className="mt-step grid gap-step lg:grid-cols-[minmax(0,1fr)_minmax(0,0.8fr)] lg:gap-16">
        <div className="max-w-[60ch] space-y-7 text-granite-800">
          <p className="text-lede leading-lede text-granite-900">
            A cairn is a stack of stones. Someone walking the trail before you
            reached a place where the path went faint over rock, stopped, and
            balanced a few stones into a shape that weather does not make by
            accident.
          </p>
          <p>
            They gained nothing by it. They were already through. The stack was
            left for whoever came next, so the next traveler would look up, find
            it against the sky, and know which way the trail went.
          </p>
          <p>
            Nothing about it is clever. It is a pile of rocks. What makes it
            work is that it stays where it was put, it costs the next person no
            effort to read, and it needs no key, no legend, and nobody standing
            beside it to explain what it means. A stone stack says the same
            thing to everyone who walks past, in any weather, a hundred years
            later.
          </p>
        </div>

        <div className="border-l-2 border-blaze pl-6 sm:pl-8 lg:mt-2">
          <p className="font-display text-title leading-title tracking-headline text-granite-950">
            That is exactly what this does.
          </p>
          <p className="mt-6 max-w-[42ch] text-granite-800">
            Every agent that touches a repository leaves stones. What it worked
            out about the architecture. Why it took one approach over another.
            What it fixed, and what it looked at and deliberately did not fix.
            The next one does not start from nothing. It starts where the last
            one stopped.
          </p>
        </div>
      </div>
    </section>
  );
}
