---
type: Reference
title: Harness memory
description: Where the coding harnesses this skill knows keep their memory for a repository, and how to find the folder to propose in phase 0.
tags: [agents, claude-code, memory]
sources:
  - id: cc-memory
    resource: https://code.claude.com/docs/en/memory
    title: Claude Code docs — How Claude remembers your project
  - id: cc-settings
    resource: https://code.claude.com/docs/en/settings
    title: Claude Code docs — Settings
  - id: cc-settings-ref
    resource: https://code.claude.com/docs/en/settings-reference
    title: Claude Code docs — Settings reference
  - id: cc-sessions
    resource: https://code.claude.com/docs/en/sessions
    title: Claude Code docs — Sessions
  - id: observed
    resource: Claude Code 2.1.352 sessions started with claude -p, one in a git repository and one in a second repository with the first added by --add-dir, each asked to quote every memory folder its context names; and the memory files on one machine
    title: what a session's context names, and what memory files hold
---

# Harness memory

A coding harness may keep memory for a repository outside it. Phase 0 of
`begin` proposes the folder it would read and says how it knows it. This page
is for the case where the harness didn't name the folder and it has to be
worked out.

## Claude Code

### The target is the session's own project

The context names one folder as the session's memory directory, whether or
not anything has been saved there yet. Claude Code has already applied every
setting below to get it. Propose that folder.[^observed]

Claude Code creates that folder at the start of a session, so it exists
even when nothing has been saved: whether it holds any files is what tells
you there is memory.[^observed]

The session's project includes every worktree and subfolder of the same git
repository: they share one memory folder.[^cc-memory]

### The target is any other repository

The context names no memory folder for it, even for a directory added with
`--add-dir`, and even with
`CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1` set.[^observed] Work it out,
first match wins:

1. **`autoMemoryDirectory`.** Look for it in, highest precedence first:
   managed settings, `--settings`, the target's `.claude/settings.local.json`,
   the target's `.claude/settings.json`, and the user's
   `~/.claude/settings.json`.[^cc-settings] Its value is an absolute path or
   starts with `~/`.[^cc-settings-ref]
   - A value from the target's own settings files is honored only once the
     user has trusted that folder, and never while
     `permissions.blockReadsOutsideWorkingDirectories` is on.[^cc-memory] When
     the folder comes from there, say that Claude Code may not be using it.
   - The setting names one folder for every project it applies to, so the
     folder can hold memories about other repositories.[^cc-settings-ref]
2. **`CLAUDE_CODE_PROJECT_DIR_NAME`**, set beside `CLAUDE_CONFIG_DIR`
   (v2.1.234 or later): `<config dir>/projects/<that name>/memory/`. It
   applies to sessions launched with it, whichever repository they are
   in.[^cc-memory] You can see only your own session's environment; say
   which you assumed.
3. **The default**: `<config dir>/projects/<project>/memory/`, where
   `<config dir>` is `CLAUDE_CONFIG_DIR` or `~/.claude`.[^cc-sessions]
   `<project>` comes from the git repository, so worktrees and subfolders
   share it; outside a git repository it comes from the project
   root.[^cc-memory] On this skill's observations it is the repository's
   absolute path with every character other than a letter or digit replaced
   by `-`: `/Users/me/src/app` → `-Users-me-src-app`.[^observed]
   **Unconfirmed:** which path a worktree's sessions use. The docs say
   worktrees share the folder;[^cc-memory] that it is the main checkout's
   path is an inference, not a check.

The folder may not exist: nothing has been saved for that repository.

### What the folder holds

- `MEMORY.md`, an index with one line per memory, and one topic file per
  memory.[^cc-memory]
- A topic file's YAML frontmatter has a `type`: `user`, `feedback`,
  `project`, or `reference`.[^cc-memory] Files on the observed machine also
  had `name` and `description`.[^observed] `project` memories are the likeliest
  to hold what the repository doesn't say: Claude saves there what it can't
  derive from the code or git history.[^cc-memory]
- When Claude writes a memory file that begins with frontmatter, Claude Code
  records the write time in a `modified` field. That is when the claim was
  made.[^cc-memory]

## Other harnesses

This skill doesn't know where any other harness keeps memory, or whether it
keeps any. Ask the user.

[^cc-memory]: cc-memory, sections "Storage location", "How it works", and "Auto memory"
[^cc-settings]: cc-settings, section "Settings precedence"
[^cc-settings-ref]: cc-settings-ref, entry `autoMemoryDirectory`
[^cc-sessions]: cc-sessions, section "Name the project directory yourself"
[^observed]: observed
