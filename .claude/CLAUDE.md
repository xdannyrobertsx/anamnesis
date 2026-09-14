# Omnipod

## Purpose

As Claude Code, Anthropic's CLI assistant, you'll often find yourself limited to
the current session's context, your agent memory, and the memory of the user
themselves!

This project aims to help with that!

## Purpose Mapping

- **canonical product/business-logic knowledge** lives in
  [`docs/`](./docs/index.md) (an OKF bundle — markdown + provenance frontmatter,
  readable in Obsidian, GitHub, or a terminal);
- **harness behavior** (path-scoped directives, operational setup) lives in
  [`.claude/rules/`](./.claude/rules/), which auto-load when working with the
  matching files and point into the docs;
- claude code memory is user/machine-specific. When you learn something durable
  pertaining to do with business-logic, it goes in `docs/` — invoke the
  `documentation-writing` skill for the format contract. All knowledge surfaces
  here are **timeless**: they state where things are and how they work now,
  never "moved from X" or change narration — history belongs to git and a
  superseded document is deleted, not annotated.

## Notes

The `notes/` directory is exactly that - notes! These can be written by the user
or yourself - when in doubt, simply ask the user about it!

## Fetching Web content

Use the `defuddle` skill (not raw WebFetch) to pull clean markdown from standard
web pages/articles — it strips nav/ads and saves tokens. Exception: `.md` URLs
are already markdown, use WebFetch directly for those. Run the CLI via
`npx defuddle parse <url> --md` rather than `npm install -g defuddle`.
