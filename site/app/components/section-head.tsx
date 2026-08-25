import { CairnStack } from "./cairn-stack";

type SectionHeadProps = {
  index: string;
  title: string;
  /** How many stones stand by the time the reader reaches this section. */
  stones: number;
  id: string;
};

export function SectionHead({ index, title, stones, id }: SectionHeadProps) {
  return (
    <header className="border-t border-granite-300 pt-6 sm:pt-8">
      <div className="flex items-start justify-between gap-6">
        <div>
          <p className="font-mono text-eyebrow tracking-eyebrow text-blaze-deep uppercase">
            {index}
          </p>
          <h2
            id={id}
            className="mt-4 max-w-[16ch] text-balance font-display text-headline leading-headline tracking-headline text-granite-950 uppercase"
          >
            {title}
          </h2>
        </div>
        <CairnStack
          variant="mini"
          count={stones}
          unit="3.25rem"
          className="mt-1 shrink-0 lg:hidden"
        />
      </div>
    </header>
  );
}
