---
name: documentation-writing
description: >-
  Format contract for a docs/ bundle (OKF v0.3 with local conventions). Use
  when you are about to add, change, or verify a fact in a docs/ directory
  whose index.md carries okf_version, or when creating such a bundle. Does
  not apply to docs that follow other conventions.
user-invocable: false
---

# Writing to docs/ (the OKF bundle)

## When this applies

Only to a bundle: a `docs/` whose `index.md` carries `okf_version` in its
frontmatter, or one you are creating because the user asked for it or the
`begin` workflow is in bundle mode.

If the repository's docs follow other conventions — a site generator,
another frontmatter scheme, a layout of their own — this contract does not
apply. Write in their conventions and read no further. Never convert docs
to this format unasked.

## What the bundle is for

`docs/` is the **canonical** home for how the product works and how to do
things with it. If a fact is about how the product behaves and would help
someone else who pulls the repo, it belongs here, and every other surface
links to it instead of restating it:

- **Agent instruction files** (`CLAUDE.md`, `AGENTS.md`, editor rules) say how
  an agent should work in the repo and point into `docs/` for what is true.
- **`README.md`** is the human landing page: what this is, and a link to
  `docs/index.md` for everything else.

The format is
[OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)
(Open Knowledge Format). It is pre-1.0: a minor version may break things,
and the spec lists each break with a fallback for consumers. Files must
render on GitHub, in an editor, and in a terminal — which is why the
constraints below exist.

## Hard constraints

1. **Standard relative markdown links only — never `[[wikilinks]]`.** OKF
   does not count a wikilink as a link, and GitHub does not render one. Write
   each link as a path relative to the file it is in:
   `[publishing](publishing.md)`, `[setup](../setup/index.md)`. OKF resolves
   it from that file's directory, as GitHub and editors do. (OKF also accepts
   `/`-prefixed paths from the bundle root; GitHub resolves those from the
   repository root instead, so this contract doesn't use them.)
2. **Every concept file has YAML frontmatter with a non-empty `type`.** OKF
   treats a `.md` file without one as not a concept and skips it, so a page
   meant as a concept silently disappears from every OKF consumer.
   `index.md` and `log.md` are reserved names and carry no frontmatter; the
   one exception is the bundle-root `index.md`, which carries the bundle
   metadata below.
3. **Never fabricate provenance.** Write a `verified` event only for a check
   that was made, on the date it was made, by the actor it names — you in
   this session, or a person who told you when they checked. Never write
   `human:` for an agent's work, even work done for a person.
4. **Keep what you don't recognize.** When you edit a file, keep every
   frontmatter key you don't know, at any depth, and don't rewrite values you
   didn't change. OKF requires the first; the second keeps diffs to what
   changed. A key of your own is named `x-<producer>-<name>`.

## The hierarchy

```text
docs/
├── index.md              # bundle metadata frontmatter; links each concept/area
├── <concept>.md          # one concept per file
└── <area>/               # a group of related concepts
    ├── index.md          # no frontmatter; links its concepts
    └── <concept>.md
```

- One concept per file. A concept is what a reader opens a doc to learn or
  do, not a source file or a heading of the old README.
- An area gets its own directory and `index.md` once it holds several
  concepts, and is linked from the bundle-root `index.md`. An area may span
  repos, services, or websites — cite each in `sources`.
- Every `index.md` lists its concepts, grouped under headings, one line each:
  `- [Title](file.md) — <the file's frontmatter description>`.

## Bundle metadata

The bundle-root `index.md` is the only index with frontmatter:

```yaml
---
okf_version: "0.3"
title: <the bundle's name>
description: <one sentence: what the bundle covers and when to read it>
---
```

`description` is how an agent choosing among bundles picks this one; write
it for that reader. `license` (an SPDX expression, or a path to a license
file) belongs here too, but only when the repository states one. Never
choose a license for someone.

Don't change a declared `okf_version` as a side effect of other work. Moving
a bundle from 0.2 to 0.3 is its own change, and includes rewriting every
`resource` path that was written from the bundle or repository root (see
the template below).

## Where a new fact goes

- Extend the existing concept file whose subject it belongs to, and update
  its `generated` (see Provenance below).
- A new concept goes in a new file next to its siblings, linked from the
  appropriate `index.md`.
- A fact someone needs to use, set up, or run the thing goes in `docs/`,
  however plainly the code shows it: that reader isn't reading the code.
- Any other fact that anyone reading the code sees unaided goes nowhere: a
  page that repeats the code adds nothing, and goes stale when the code
  changes.
- A fact that isn't obvious and is about one place in the code goes in a
  comment there, in the file's own style, not in `docs/`; a page may link to
  the file. `docs/` holds what spans several places, and how to use, set up,
  or run the thing.
- Keep the `type` vocabulary small: **`Reference`** (how something works) and
  **`Playbook`** (how to do something). OKF has no central type registry; don't
  mint new types casually.

## Frontmatter template

```yaml
---
type: Reference
title: <short noun phrase>
description: <one sentence; used by index listings and search>
tags: [setup, cost]
sources:
  - id: <short key, used by footnotes>
    resource: <URL, path relative to this file, or scope descriptor>
    title: <human name of the source, with the version checked if it has one>
generated: { by: anamnesis/<version>, at: "<now, in UTC: YYYY-MM-DDTHH:MM:SSZ>" }
---
```

`sources` is OKF's provenance field: optional in OKF, written here for every
page whose claims come from somewhere. A `resource` path resolves the way a
link does, from this file's directory, so a file elsewhere in the repository
is `../src/app.py`, not `src/app.py`. Cite code as `path · symbol`, never
`path:line` — line numbers move on the next commit and turn the citation
into a wrong thing that gets trusted.

## Provenance

- **`generated`** records the last meaningful change to the page: who made
  it and when. Update it whenever you change what the page says; leave it
  alone for formatting, whitespace, or link repair. Write it as
  `anamnesis/<version>` for an agent working under this contract (the
  `version` in `${CLAUDE_SKILL_DIR}/../../../.claude-plugin/plugin.json`),
  or `human:<id>` when a person wrote the change themselves, where `<id>` is
  their `git config user.name`, lowercased and hyphenated.
- **`verified`** records a check of **every claim on the page** against its
  sources, as `{ by, at }` events with full date-times. A check of one
  source is not a `verified` event. Don't verify a page you just generated:
  the audit you wrote from is not a check of what you wrote. A person's
  check, or a later check of a page you didn't write, is. OKF counts only
  events at or after `generated.at`, so a meaningful change sends the page
  back to unverified until someone checks it again; older events stay as
  history.
- **A source's version** goes in its `title` when it has one: a release, a
  tag, or a commit outside this repository (`claude plugin validate`,
  Claude Code 2.1.347). A file in the same repository needs none; it shares
  the page's git history.
- **`last_modified`** keeps its OKF meaning: when the source itself last
  changed. Write it only when the source says so. It is not when you checked
  it.

## Body style

- **Timeless documentation**: state where things ARE and how they work NOW —
  never "moved to X", "recently", "new", or change narration. History lives in
  git; decisions keep their rationale, locations don't keep their history.
  When a concept moves or is renamed, a redirect goes at the OLD path, never
  an annotation on the new one: a stub whose frontmatter keeps its `type`
  and adds `status: deprecated` and `superseded_by: <relative path to the
  new file>`, with a one-line body linking there. OKF consumers follow
  `superseded_by`; people follow the link. A superseded document — knowledge
  replaced, not moved — is deleted, not annotated or deprecated. The
  timestamps in `generated` and `verified` are the one sanctioned time
  anchor.
- **Say what is unknown as precisely as what is known.** Write
  `**Unconfirmed:**` before a claim nobody has checked, with what would confirm
  it. A confident guess written down is a trap for whoever finds it.
- **Intent belongs to people.** Code shows what something does, not whether
  that is by design, a known quirk, or a bug. Don't document observed behavior
  as intended without a person saying so; mark it unconfirmed instead.
- Tight, mechanism-first markdown; headings and lists over prose walls. State
  the _why it matters for a reader_ (traps, invariants), not change history.
- Per-claim attribution where a claim is load-bearing: a footnote whose
  label is a `sources[].id` (`...expires after 8 hours.[^ps]` →
  `[^ps]: permission set config, checked with the account admin`). The label
  is the join key: OKF consumers find the source by it and never read the
  footnote text, so a label that matches no `id` attributes the claim to
  nothing.
- Cross-link related concepts liberally — links are the graph.

## After writing

1. Ensure the concept is linked from its `index.md`, annotated with its
   frontmatter `description`.
2. Run the bundle check and fix every error, and every warning about a page
   you wrote: a page it calls "not a concept" is one OKF consumers skip.
   `python3 "${CLAUDE_SKILL_DIR}/scripts/check_bundle.py" docs`
3. Don't duplicate the fact into an instruction file or memory — those point
   here. An instruction file may earn a one-line pointer at most.
