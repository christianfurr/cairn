import type { CSSProperties } from "react";

export function Hero() {
  return (
    <section
      id="top"
      aria-labelledby="hero-title"
      className="marks-1 pt-10 pb-band sm:pt-16"
    >
      <p className="settle font-mono text-eyebrow tracking-eyebrow text-blaze-deep uppercase">
        Trailhead
      </p>

      <h1
        id="hero-title"
        className="settle mt-8 font-display text-marker leading-marker tracking-marker text-granite-950 lowercase"
        style={{ "--settle-step": 1 } as CSSProperties}
      >
        cairn
      </h1>

      <div className="mt-8 grid gap-10 sm:mt-10 sm:grid-cols-[auto_minmax(0,1fr)] sm:items-end sm:gap-12">
        {/* The first stone. The motif starts here, at the foot of the word. */}
        <div
          aria-hidden="true"
          className="cairn-cast h-[clamp(3.25rem,6vw,5.5rem)] w-[min(100%,15rem)] stone-a bg-granite-700 sm:w-[clamp(13rem,22vw,24rem)]"
        />

        <div className="max-w-[40rem]">
          <p
            className="settle text-lede leading-lede text-granite-800"
            style={{ "--settle-step": 2 } as CSSProperties}
          >
            An issue tracker and project context store for AI coding agents.
            Issues, a repo navigation map, PRDs, and review records live as
            plain markdown in a{" "}
            <code className="font-mono text-[0.92em] text-blaze-deep">
              .cairn/
            </code>{" "}
            directory, committed next to the code they describe.
          </p>
          <p
            className="settle mt-7 font-mono text-note text-granite-600"
            style={{ "--settle-step": 3 } as CSSProperties}
          >
            Single file Python CLI. No dependencies. No database. No daemon.
          </p>
        </div>
      </div>
    </section>
  );
}
