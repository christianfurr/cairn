# Writing a MAP.md worth reading

The map is the anti-relearning file, and the reason a second handoff on a repo costs less than the
first. It is judged by one thing: how much time the next session saves by reading it. A map that
sounds informed and points nowhere costs time instead of saving it.

## The template

```markdown
---
verified_at_sha: a316e35
verified_at: 2026-08-24
---

# What this repo is
Two sentences.

# Entry points
The files a newcomer opens first, with one line each on why.

# Where things live
A short table. Concern, directory, the closest example file to copy.

# How data moves
Fetching, mutation, state, validation, error handling. Name real files.

# Commands
build / typecheck / lint / test / dev, exactly as this repo defines them.

# Gotchas
Footguns found the hard way. Each one names a file or a command.
```

Use these sections and this order. A reader who knows the shape can jump straight to the section
they need, which is most of the value of having a convention at all.

## Budget: 120 lines

Hard ceiling, frontmatter included. It is an index, not a book. Past 120 lines it stops being read
in full, and a map read in part is a map whose omissions are invisible.

When a section outgrows the budget, the excess goes to `docs/` and the map links to it with one
line saying what the linked file answers. Linking is not a loophole for keeping everything: the map
still has to say enough that the reader knows whether to follow the link.

## Every claim names a file

This is the rule that separates a map from a summary. Each line either names a path, a command, or
a symbol you can grep. If a claim names nothing, it is unverifiable, which means the freshness
contract cannot be applied to it, which means it will rot silently.

Paths carry a line number when the line is the point, as in `src/app/layout.tsx:41`, and no line
number when the file is the point. Line numbers drift, so use them for "the listener is here", not
for "this directory holds the routes".

## Bad and good

**What this repo is**

- Bad: `A modern, well-architected Next.js application with a clean separation of concerns.`
- Good: `Next.js app router frontend over a Convex backend. Coaches upload film and recruiters
  browse it, and everything else in the repo serves those two flows.`

The bad version is true of a hundred repos and tells you nothing about this one. The good version
tells you what to expect and, just as usefully, what not to look for.

**Entry points**

- Bad: `The app has several entry points depending on what you are doing.`
- Good: `src/app/layout.tsx wraps every page and holds the auth provider, so start here for session
  handling. convex/schema.ts is the whole data model in one file.`

**Where things live**

- Bad: a table whose cells read `components`, `UI components`, `various`.
- Good:

```markdown
| Concern | Directory | Copy from |
|---|---|---|
| Server mutations | `convex/` | `convex/players.ts` |
| Page routes | `src/app/` | `src/app/players/[id]/page.tsx` |
| Form components | `src/components/forms/` | `src/components/forms/PlayerForm.tsx` |
```

The third column saves the most time. "Copy from" answers the question a new session actually has,
which is not where the code lives but what the house style looks like.

**How data moves**

- Bad: `Data is fetched on the server and passed down to client components as props.`
- Good: `Reads go through Convex queries called from server components. Writes go through Convex
  mutations called from client components with useMutation, never from a route handler. Validation
  lives in the mutation, using the validators in convex/validators.ts, so a client that skips form
  validation still cannot write bad data.`

**Gotchas**

- Bad: `Be careful with the auth setup, it can be tricky.`
- Good: `Never trust a client-supplied user id. Every protected mutation derives it from the session
  with getCurrentUser() in src/lib/auth.ts.`

- Bad: `Tests are a bit slow.`
- Good: `bun test runs the integration tests against a live dev deployment. For one file, use
  bun test with the file path.`

## Writing it as you go

Write each claim at the moment you learn it, not at the end of the session. The end of a session is
when context is thinnest and the specifics have already blurred into "somewhere in the components
directory". The cost of a map entry is close to zero while the file is still open in front of you.

## Refreshing rather than rewriting

Refresh only what you verified. Edit the section, then re-stamp `verified_at_sha` to the commit you
checked against and `verified_at` to today. Leaving a section untouched is honest; stamping a map
you did not read is not, and it removes the only signal that tells the next agent whether to trust
what it reads.

A claim that turns out to be wrong gets corrected, not deleted quietly. If someone already acted on
the wrong claim, the correction belongs in Gotchas with a line on what the code actually does.
