---
id: TASK-009
title: Read harness memory as a claim source in begin
status: review
assignee:
  - '@danny'
created_date: '2026-12-15T19:54:43Z'
updated_date: '2026-12-17T21:53:02Z'
labels: []
dependencies: []
references:
  - docs/anamnesis-plugin.md
  - .claude/skills/begin/SKILL.md
priority: medium
type: feature
ordinal: 9000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Some of what is known about a repository lives only in the coding harness's memory for it: user- and machine-specific, outside the repository, and invisible to teammates, who may not know it exists. `begin` does not read it; its orientation phase lists the README, the docs, agent instruction files, and notes directories, and the `doc-auditor` agent only sees slices of the repository. Reading it would let a run surface that knowledge and offer to move it into the docs.

Decided:

- A memory is a claim made at some moment, not a fact. It enters the ledger as `needs-person` or `stale-risk`.
- Memory is private to one person and docs are committed, so moving a memory into the docs is the user's decision, one memory at a time, in the phase 3 plan.
- The skill text stays harness-neutral ("the harness's memory for this repository, if it has one"), in line with TASK-005. In Claude Code the memory directory was observed at `~/.claude/projects/<repo-slug>/memory/`, and `autoMemoryDirectory` (user, project, local, or managed settings) can move it.
- `begin` reads memory only after the user gives permission (danny, 2026-12-17).
- Reading is not limited to the session's own project: the target can be another repository open in the same session, such as one added with `/add-dir` in Claude Code (danny, 2026-12-17).
- The permission question is also where the folder is settled (danny, 2026-12-17). `begin` proposes the folder it would read and how it knows it (the harness named it, it was derived from the target's settings, or it is unknown and the user is asked), and reads only the folder the user confirms. Harness-specific layouts are not in SKILL.md. The Claude Code layout is in `.claude/skills/begin/references/harness-memory.md`, which ships with the skill so a run in another repository can read it; `docs/anamnesis-plugin.md` describes the step and links there. Placing it in a references file, not in the docs page, departs from what was agreed and awaits danny's review.

Observed (Claude Code 2.1.352): a session's context names the memory folder of the session's own project only, not of a directory added with `--add-dir`, even with `CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1`. For any other target, `begin` works the folder out or asks.

Sequenced after conform mode, which is described in the linked doc.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 `begin` reads the harness memory for the target repository during orientation when the harness has one, and says so when it has none
- [x] #2 Each memory that states something about the repository enters the claim ledger as a claim and is never marked confirmed on the memory alone
- [x] #3 Memories proposed for the docs appear in the phase 3 plan as individual line items, and none is written without the user approving that item
- [ ] #4 The behavior is the same in conform mode and bundle mode
- [x] #5 The skill text names no harness-specific path or product for memory
- [x] #6 The read-by-default or ask-first question is answered by the user and the skill follows the answer
- [x] #7 `docs/anamnesis-plugin.md` describes the memory step, citing a run against a repository whose harness memory holds at least one repository fact
- [x] #8 When the target is not the session's own project, `begin` still offers to read that repository's memory
- [x] #9 The permission question names the memory folder `begin` would read and how it knows it, and `begin` reads only the folder the user confirms
<!-- AC:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The autoMemoryDirectory scopes in the description (and the trust rule, blockReadsOutsideWorkingDirectories, CLAUDE_CODE_PROJECT_DIR_NAME) came from a fetch agent's summary of https://code.claude.com/docs/en/memory.md and settings-reference.md, not their verbatim text (2026-12-17). Read them verbatim before citing them in docs/anamnesis-plugin.md.

Built: phase 0 step 3 (ask before reading; propose folder and how it is known; end the turn; no use of memory already in context), phase 1 memory audit, phase 3 one line item per memory, report lists memories written. Claude Code layout in .claude/skills/begin/references/harness-memory.md, from the memory, settings, settings-reference, and sessions docs read verbatim (2026-12-17). Plugin 0.4.0.

Runs (Claude Code 2.1.352, sonnet, --plugin-dir, scratch repos): added-dir target with autoMemoryDirectory in its settings.local.json found the folder from those settings, flagged trust, stopped; after yes, ledgered 2 repo memories, excluded user and other-repo memories, one line item each; approved one, declined one, and grep of the written files found none of the declined memory. Session-own target: proposed the folder its context named and stopped; declined, planned without it. Empty memory folder: said so and went on without asking (after the skill stopped treating a missing folder as the only sign of none: Claude Code creates the folder at session start).

First own-project run (before the fix) folded the memory question into phase 3 instead of stopping, and its plan echoed the MEMORY.md index the harness had loaded into context. Fixed with the end-the-turn and use-none-of-it bullets.

AC #4 unchecked: no conform-mode run; the step sits in phases 0, 1, and 3, which both modes share.
<!-- SECTION:NOTES:END -->
