import { CairnStack } from "./components/cairn-stack";
import { Hero } from "./sections/hero";
import { Install } from "./sections/install";
import { SiteFooter } from "./sections/site-footer";
import { SiteHeader } from "./sections/site-header";
import { TheDashboard } from "./sections/the-dashboard";
import { TheProblem } from "./sections/the-problem";
import { ThePromise } from "./sections/the-promise";
import { WhatACairnIs } from "./sections/what-a-cairn-is";
import { WhatItStores } from "./sections/what-it-stores";
import { WhatsNotBuilt } from "./sections/whats-not-built";

export default function Page() {
  return (
    <>
      <a
        href="#main"
        className="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-[70] focus:bg-granite-950 focus:px-4 focus:py-2.5 focus:font-mono focus:text-note focus:text-paper focus:outline-2 focus:outline-offset-2 focus:outline-blaze"
      >
        Skip to content
      </a>

      <SiteHeader />

      {/* Scope for the six section scroll timelines the rail cairn listens to. */}
      <div className="cairn-scope mx-auto w-full max-w-[110rem] flex-1 px-gutter">
        <div className="lg:grid lg:grid-cols-[minmax(0,1fr)_var(--spacing-rail)] lg:gap-gutter">
          <main id="main" className="min-w-0">
            <Hero />
            <WhatACairnIs />
            <TheProblem />
            <WhatItStores />
            <ThePromise />
            <Install />
            <TheDashboard />
            <WhatsNotBuilt />
          </main>

          {/* The marker beside the path. One stone per section, stacked on
              scroll by CSS alone, already complete without scripting. */}
          <div className="hidden lg:block" aria-hidden="true">
            <div className="sticky top-[16vh] flex flex-col items-center">
              <span className="block h-24 w-px bg-granite-300" />
              <CairnStack variant="rail" unit="11rem" className="mt-8" />
            </div>
          </div>
        </div>
      </div>

      <SiteFooter />
    </>
  );
}
