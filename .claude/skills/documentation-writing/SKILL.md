---
name: documentation-writing
description: >-
  How to write and update documentation using OKF v0.2 format
  Use whenever you are about to add, change, or verify a fact in the docs/
---

# Writing to docs/ (the OKF bundle)

`docs/` is the **canonical** home for product/business-logic knowledge in this
repository. Per the purpose taxonomy: docs = how the products work;
`.claude/rules/` = harness behavior (directives, local setup); `.claude/memory/`
= user/machine-specific. If a fact is about how a product behaves and would help
someone else who pulls this repo, it belongs here.

The format is
[OKF v0.2](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md).
Files must render well in Obsidian, on GitHub, and in a terminal — which is why
the constraints below exist.

## Hard constraints

1. **Standard markdown links only — never `[[wikilinks]]`** (they don't render
   on GitHub and OKF consumers can't extract them). Relative paths between
   concepts: `[publishing](publishing.md)`. The vault's `.obsidian/app.json`
   already makes Obsidian generate this style.
2. **Every concept file has YAML frontmatter with at least `type`** — that's OKF
   conformance. `index.md` and `log.md` are reserved names (only the bundle-root
   `index.md` carries frontmatter: `okf_version`).
3. **Never fabricate provenance.** Only claim a verification date for facts
   actually checked against the cited source on that date.

## Where a new fact goes

- Extend the existing concept file whose subject it belongs to (one concept per
  file — atomic, Obsidian-friendly). Update that file's
  `sources[].last_modified` if you re-verified or meaningfully changed it.
- New concept in an existing product: new file next to its siblings, linked from
  the appropriate `index.md` with a one-line description.
- New concept or user stated exploration lives in `docs/<concept>/` with its own
  `index.md`, linked from the bundle-root `index.md`. A "concept" may span
  repos, libraries, or websites (think frontend / backend repos or mapping a
  concept like semiotics) — cite each source, repo or otherwise, in `sources`.
- Keep the `type` vocabulary small: **`Reference`** (how something works) and
  **`Playbook`** (how to do something). Don't mint new types casually.

## Frontmatter template

```yaml
---
type: Reference
title: <short noun phrase>
description: <one sentence; used by index listings and search>
tags: [convention, architecture]
sources:
  - id:
    resource: # repo path, URL, or scope descriptor
    title:
    last_modified: 2026-09-10T00:00:00Z # when the facts were verified
---
```

## Body style

- **Timeless documentation** (the Google style-guide sense): current-state
  surfaces state where things ARE and how they work NOW — never "moved to X",
  "recently", "new", or change narration. History lives in git; decisions keep
  their rationale, locations don't keep their history. When something moves, the
  marker goes at the OLD location as a redirect (the 301 / `@deprecated` / ADR
  "superseded-by" pattern) — never as an annotation on the new one — and a
  superseded document is deleted, not annotated. Verification _dates_ are the
  one sanctioned time anchor (they're the staleness signal).
- Tight, mechanism-first markdown; headings and lists over prose walls. State
  the _why it matters for a reader_ (traps, invariants), not change history.
- Per-claim attribution where a claim is load-bearing: markdown footnote keyed
  to a `sources[].id` (`...as`events_YYYYMMDD`.[^ts]` →
  `[^ts]: thrillshare @ origin/develop`).
- Cross-link related concepts liberally — links are the graph.

## After writing

1. Ensure the concept is linked from its product `index.md` (with the
   frontmatter `description` as the annotation).
2. Check your relative links resolve (every `](...md)` target exists).
3. Don't duplicate the new fact into a rule or memory — those layers point here.
   A rule may earn a one-line pointer update at most.
