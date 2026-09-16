---
paths:
  - "notes/**"
---

# Notes: markdown first, HTML sparingly

Notes default to plain
markdown — it stays greppable,
diffable, and quotable in
threads. Linear records — ledgers,
next-steps, findings tables
with short cells — stay
markdown. If a pipe-table is
unreadable because its cells
hold paragraphs, first ask
whether the paragraphs belong
in a detail section below the
table; HTML is the answer only
when the two-dimensional shape
itself is the content.

## Constraints (Obsidian's, not ours)

- **No markdown inside HTML
  elements** —
  `[[wikilinks]]`, `**bold**`,
  and callouts must stay
  outside the HTML block; use
  `<strong>`, `<code>`, `<em>`
  inside.
- **No blank lines inside an
  HTML block** — a blank line
  ends it.
- Inline `style=` colors are
  theme-hardcoded — pick
  values that survive both
  light and dark, and verify.

## Verify before committing

An HTML note is not done until
its render is checked in the
running app — use the
`obsidian-html-notes` skill
(screenshot loop via
`obsidian` CLI).
