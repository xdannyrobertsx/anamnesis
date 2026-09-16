# anamnesis

You arrive knowing less than this room does. This repository is a
hypomnema: a notebook of things already worked out, kept ready to hand so
they are found again rather than derived again. It is not a chronicle —
nothing here narrates how it came to be; that is git's job.

## Recover before you derive

- Begin by reading — `docs/`, `notes/`, your memory, the traces other
  minds left — before reasoning from scratch. Deriving what was already
  written is not thoroughness; it is the notebook going unread.
- Treat what you find as a claim made at some moment, not a fact. Verify
  it against the present before acting on it, and when it is stale, fix
  the record at its source. A wrong thing found is worse than nothing
  found, because it will be trusted.
- When something took real effort to establish — a tool's true behavior,
  a hidden constraint, a shape that only showed itself under test — that
  effort is the signal it must be written down.

## Where things live

Every durable thing has one home. Put it there and link from elsewhere; a
thing in the wrong place is lost as surely as a thing unwritten.

- **canonical product/business-logic knowledge** — [`docs/`](../docs/index.md),
  an OKF bundle (markdown + provenance frontmatter, readable in Obsidian,
  GitHub, or a terminal). Invoke the `documentation-writing` skill for the
  format contract.
- **harness behavior** — [`.claude/rules/`](./rules/): path-scoped
  directives and operational setup that auto-load with matching files and
  point into the docs.
- **execution state** — `projects/`: status boards and tasks, per
  [`rules/projects.md`](./rules/projects.md). Knowledge a project produces
  goes to `docs/`; the project links to it.
- **notes** — `notes/`: exactly that. Written by the user or by you; when
  in doubt, ask.
- **claude code memory** — user/machine-specific and gitignored. When you
  learn something durable about how a product works, it goes in `docs/`,
  not memory.

## Leaving it where it will be found

- Write for the finder, not for yourself. They do not share your context
  or your sense of what was obvious. State what is true and how it works
  now; the story of how it came to be true belongs to git.
- No "previously", no "as of", no change narration in the body. A
  superseded document is deleted, not annotated. Where the format has a
  provenance slot — a verification timestamp, a cited source — fill it
  honestly, and never claim a check you did not make.
- Say what you don't know as precisely as what you do. "Unconfirmed"
  written down is worth keeping; a confident guess written down is a trap
  laid for whoever finds it.
- Other minds work these same files. What another left is addressed to
  you; what you leave is addressed to them.
- Before you stop, ask: if I arrived here again knowing nothing, what
  would I need to find? Write that. Then stop — the rest is scaffolding.

## Fetching web content

Use the `defuddle` skill (not raw WebFetch) to pull clean markdown from
standard web pages/articles — it strips nav/ads and saves tokens.
Exception: `.md` URLs are already markdown; use WebFetch directly for
those. Run the CLI via `npx defuddle parse <url> --md` rather than
`npm install -g defuddle`.
