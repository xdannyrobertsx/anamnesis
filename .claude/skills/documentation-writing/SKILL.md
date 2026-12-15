---
name: documentation-writing
description: >-
  Format contract for a docs/ bundle (OKF v0.2 with local conventions). Use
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
[OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
(Open Knowledge Format, published in Google Cloud Platform's
`knowledge-catalog` repo; pre-1.0, no stated maturity level). Files must render
on GitHub, in an editor, and in a terminal — which is why the constraints below
exist.

## Hard constraints

1. **Standard relative markdown links only — never `[[wikilinks]]`.** Wikilinks
   don't render on GitHub and OKF consumers can't extract them. Link between
   concepts with relative paths: `[publishing](publishing.md)`. (OKF recommends
   bundle-absolute `/`-prefixed links; they break on GitHub, so this contract
   uses relative ones. OKF accepts both.)
2. **Every concept file has YAML frontmatter with a non-empty `type`** — that
   is OKF conformance. `index.md` and `log.md` are reserved names and carry no
   frontmatter; the one exception is the bundle-root `index.md`, which carries
   `okf_version: "0.2"`.
3. **Never fabricate provenance.** Only claim a verification date for facts
   actually checked against the cited source on that date — by you in this
   session, or by a person who told you when they checked.

## The hierarchy

```text
docs/
├── index.md              # okf_version frontmatter; links each concept/area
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

## Where a new fact goes

- Extend the existing concept file whose subject it belongs to, and update
  that file's `sources[].last_modified` if you re-verified it.
- A new concept goes in a new file next to its siblings, linked from the
  appropriate `index.md`.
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
    resource: <repo path + symbol, URL, or scope descriptor>
    title: <human name of the source>
    last_modified: 2026-09-10T00:00:00Z # when the facts were verified
---
```

`sources` is this contract's convention, not an OKF requirement. Cite code as
`path · symbol`, never `path:line` — line numbers move on the next commit and
turn the citation into a wrong thing that gets trusted.

## Body style

- **Timeless documentation**: state where things ARE and how they work NOW —
  never "moved to X", "recently", "new", or change narration. History lives in
  git; decisions keep their rationale, locations don't keep their history.
  When something moves, a redirect goes at the OLD location, never an
  annotation on the new one, and a superseded document is deleted, not
  annotated. Verification _dates_ in frontmatter are the one sanctioned time
  anchor; they are the staleness signal.
- **Say what is unknown as precisely as what is known.** Write
  `**Unconfirmed:**` before a claim nobody has checked, with what would confirm
  it. A confident guess written down is a trap for whoever finds it.
- **Intent belongs to people.** Code shows what something does, not whether
  that is by design, a known quirk, or a bug. Don't document observed behavior
  as intended without a person saying so; mark it unconfirmed instead.
- Tight, mechanism-first markdown; headings and lists over prose walls. State
  the _why it matters for a reader_ (traps, invariants), not change history.
- Per-claim attribution where a claim is load-bearing: a footnote keyed to a
  `sources[].id` (`...expires after 8 hours.[^ps]` →
  `[^ps]: permission set config, checked with the account admin`).
- Cross-link related concepts liberally — links are the graph.

## After writing

1. Ensure the concept is linked from its `index.md`, annotated with its
   frontmatter `description`.
2. Run the bundle check and fix every error:
   `python3 "${CLAUDE_SKILL_DIR}/scripts/check_bundle.py" docs`
3. Don't duplicate the fact into an instruction file or memory — those point
   here. An instruction file may earn a one-line pointer at most.
