---
type: Reference
title: Agent entry points
description: Which instruction files Claude Code and Cursor load, and the one-file layout that works for both.
tags: [agents, claude-code, cursor]
sources:
  - id: cc-memory
    resource: https://code.claude.com/docs/en/memory
    title: Claude Code docs — How Claude remembers your project
    last_modified: 2026-10-01T00:00:00Z
  - id: cursor-rules
    resource: https://cursor.com/docs/context/rules
    title: Cursor docs — Rules
    last_modified: 2026-10-02T00:00:00Z
---

# Agent entry points

An agent entry point is the instruction file a coding tool loads on its own.
In a distilled repo it holds how to work there and points into `docs/`; it
never restates what `docs/` says.

## The layout to write

This layout is for a repository that has no agent instruction file. One that
already has its own is added to where it stands, not rearranged into this.

```text
<dir>/AGENTS.md    # the instructions; links into docs/
<dir>/CLAUDE.md    # one line: @AGENTS.md
```

`<dir>` is the repo root, or a package directory in a monorepo.
`AGENTS.md` is the shared file; the `CLAUDE.md` beside it is a pointer, not a
second copy, so it doesn't break "one home". It is there because Claude Code's
`AGENTS.md` loading turns off silently in common setups (below). Importing a
file that Claude Code also reads directly never loads it twice.[^cc]

Use the `@AGENTS.md` import, not a symlink: Git on Windows checks a committed
symlink out as a one-line text file unless `core.symlinks` is enabled.[^cc]

## Claude Code

- Reads `AGENTS.md` natively from v2.1.277. Some sessions before v2.1.281
  (Amazon Bedrock, telemetry disabled) and the first session after upgrading
  from v2.1.276 or earlier read `CLAUDE.md` only.[^cc]
- By default it is one or the other: Claude reads `AGENTS.md` only when there
  is no `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` in the working
  directory or above it. If any exists, it reads the `CLAUDE.md` files
  only.[^cc]
- **The trap:** a teammate's personal, gitignored `CLAUDE.local.md` counts.
  It silently stops their Claude Code from loading the shared `AGENTS.md`, and
  no check of the repo can see it. The pointer `CLAUDE.md` defends against
  this.[^cc]
- A subdirectory's `CLAUDE.md` (or `AGENTS.md`, when no `CLAUDE.md` counts)
  loads when Claude reads a file in that subdirectory, not at launch.[^cc]
- Users can choose to read both with `/config` → **Project instructions** →
  `claude-md-and-agents-md`. Claude Code ignores that setting in project
  settings files, so a repo can't set it for its team.[^cc]
- Confirm what loaded with `/context` (under **Memory files**) or
  `/memory`.[^cc]

## Cursor

- Reads `AGENTS.md` as plain-markdown instructions, in the project root and
  in subdirectories.[^cursor]
- `.cursor/rules/` holds `.mdc` files with their own frontmatter; Cursor
  ignores plain `.md` files there.[^cursor]
- **Unconfirmed:** how nested `AGENTS.md` files combine with parent ones and
  which takes precedence. Another agent session reported the Cursor docs say
  the more specific file wins; the copy of the page fetched for this reference
  didn't include that passage. Confirm on the live page before relying on it.

[^cc]: cc-memory, sections "AGENTS.md" and "How CLAUDE.md files load"
[^cursor]: cursor-rules, sections "AGENTS.md" and "Rule file structure"
