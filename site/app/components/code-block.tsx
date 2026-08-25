import type { ReactNode } from "react";

type CodeBlockProps = {
  /** Shown on the block's header strip. A path, or the shell it runs in. */
  label: string;
  /** Described to assistive tech, since the code itself is a scroll region. */
  caption: string;
  children: ReactNode;
};

export function CodeBlock({ label, caption, children }: CodeBlockProps) {
  return (
    <figure className="min-w-0 border border-granite-300 bg-paper-deep">
      <figcaption className="flex items-center gap-3 border-b border-granite-300 px-4 py-2.5 font-mono text-eyebrow tracking-eyebrow text-blaze-deep uppercase">
        <span className="block h-1.5 w-1.5 shrink-0 bg-blaze" />
        {label}
      </figcaption>
      <div
        tabIndex={0}
        role="group"
        aria-label={caption}
        className="overflow-x-auto px-4 py-4 focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-blaze-deep"
      >
        <pre className="font-mono text-code leading-[1.75] text-granite-800">
          {children}
        </pre>
      </div>
    </figure>
  );
}

/** A comment or an inline gloss inside a code sample. */
export function Note({ children }: { children: ReactNode }) {
  return <span className="text-granite-600">{children}</span>;
}

/** A frontmatter key, or the part of a path that carries the meaning. */
export function Key({ children }: { children: ReactNode }) {
  return <span className="text-blaze-deep">{children}</span>;
}
