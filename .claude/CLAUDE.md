# anamnesis

This repository is a Claude Code plugin:
`/anamnesis:begin` distills what a
repository knows into docs that people
and agents can find things in — in the
conventions its docs already follow, or
as a `docs/` bundle where it has none.
Its own [`docs/`](../docs/index.md) is
such a bundle. Nothing here narrates how
it came to be - that is git's job.

## Recover before you derive

- Before reasoning from scratch, begin
  by reading — `docs/`, `backlog/`, your
  memory, the traces other minds left.
  Deriving what was already written is
  not thoroughness; it is the record
  going unread.
- Treat what you find as a claim made at
  some moment, not a fact. Verify it
  against the present before acting on
  it, and when it is stale, fix the
  record at its source. A wrong thing
  found is worse than nothing found,
  because it will be trusted.
- When something took real effort to
  establish — a tool's true behavior, a
  hidden constraint, a shape that only
  showed itself under test — that effort
  is the signal it must be written down.

## Where things live

Every durable thing has one home. Put it
there and link from elsewhere; a thing
in the wrong place is lost as surely as
a thing unwritten.

- **the plugin** — what ships, under
  which names, and how to change and
  validate it:
  [`docs/anamnesis-plugin.md`](../docs/anamnesis-plugin.md).
  Read it before touching a skill, the
  agent, or a manifest.
- **canonical knowledge** —
  [`docs/`](../docs/index.md): how the
  plugin works and what it must conform
  to, as an OKF bundle (markdown +
  provenance frontmatter, readable on
  GitHub, in an editor, or a terminal).
  Invoke the `documentation-writing`
  skill for the format contract.
- **harness behavior** —
  [`.claude/rules/`](./rules/):
  path-scoped directives and operational
  setup that auto-load with matching
  files and point into the docs.
- **execution state** — `backlog/`:
  status boards and tasks, per
  [`rules/backlog.md`](./rules/backlog.md).
  Knowledge a project produces goes to
  `docs/`; the project links to it.
- **claude code memory** —
  user/machine-specific and gitignored.
  When you learn something durable about
  how the plugin works, it goes in
  `docs/`, not memory.

## Leaving it where it will be found

- Write for the finder, not for
  yourself. They do not share your
  context or your sense of what was
  obvious. State what is true and how it
  works now; the story of how it came to
  be true belongs to git.
- No "previously", no "as of", no change
  narration in the body. A superseded
  document is deleted, not annotated.
  Where the format has a provenance slot
  — a verification timestamp, a cited
  source — fill it honestly, and never
  claim a check you did not make.
- Say what you don't know as precisely
  as what you do. "Unconfirmed" written
  down is worth keeping; a confident
  guess written down is a trap laid for
  whoever finds it.
- Other minds work these same files.
  What another left is addressed to you;
  what you leave is addressed to them.
- Before you stop, ask: if I arrived
  here again knowing nothing, what would
  I need to find? Write that. Then stop
  — the rest is scaffolding.

## Evidence Tiers

**Evidence has tiers, and a person is
one of them.**

only a person settles _what something is
meant to do_ — whether a behavior is by
design, a **known devil**, or an error.
Everything else is a **lead, not
evidence**: when something is directly
verifiable, the work becomes **deciding
what to ask**: batch sharp questions for
the user before asserting an answer.

## Fetching web content

Use the `defuddle` skill (not raw
WebFetch) to pull clean markdown from
standard web pages/articles — it strips
nav/ads and saves tokens. Exception:
`.md` URLs are already markdown; use
WebFetch directly for those. Run the CLI
via `npx defuddle parse <url> --md`
rather than `npm install -g defuddle`.
