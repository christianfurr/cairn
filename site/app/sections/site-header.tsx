const LINKS = [
  { href: "#what-a-cairn-is", label: "Definition" },
  { href: "#what-it-stores", label: "Storage" },
  { href: "#install", label: "Install" },
  { href: "#the-dashboard", label: "Dashboard" },
  { href: "#roadmap", label: "Roadmap" },
];

export function SiteHeader() {
  return (
    <header className="border-b border-granite-300">
      <div className="mx-auto flex w-full max-w-[110rem] flex-col items-start justify-between gap-2 px-gutter py-4 sm:flex-row sm:items-center sm:gap-6 sm:py-5">
        <a
          href="#top"
          className="font-mono text-note font-medium tracking-eyebrow text-granite-950 uppercase focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-blaze-deep"
        >
          cairn
        </a>
        <nav aria-label="Sections">
          <ul className="flex flex-wrap items-center gap-x-5 gap-y-1 sm:justify-end sm:gap-x-8">
            {LINKS.map((link) => (
              <li key={link.href}>
                <a
                  href={link.href}
                  className="block py-1.5 font-mono text-eyebrow tracking-eyebrow text-granite-600 uppercase transition-colors hover:text-blaze-deep focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-blaze-deep"
                >
                  {link.label}
                </a>
              </li>
            ))}
          </ul>
        </nav>
      </div>
    </header>
  );
}
