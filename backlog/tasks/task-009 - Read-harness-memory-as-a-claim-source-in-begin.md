---
id: TASK-009
title: Read harness memory as a claim source in begin
status: todo
assignee: []
created_date: '2026-12-15T19:54:43Z'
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

Agreed so far:

- A memory is a claim made at some moment, not a fact. It enters the ledger as `needs-person` or `stale-risk`.
- Memory is private to one person and docs are committed, so moving a memory into the docs is the user's decision, one memory at a time, in the phase 3 plan.
- The skill text stays harness-neutral ("the harness's memory for this repository, if it has one"), in line with TASK-005. In Claude Code the memory directory was observed at `~/.claude/projects/<repo-slug>/memory/`.

Not decided: whether `begin` reads memory by default or asks before reading it. The recommendation on the table is to read by default and promote nothing without per-item approval; the user has not ruled on it. Settle it with the user before building.

Sequenced after conform mode, which is described in the linked doc.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 `begin` reads the harness memory for the target repository during orientation when the harness has one, and says so when it has none
- [ ] #2 Each memory that states something about the repository enters the claim ledger as a claim and is never marked confirmed on the memory alone
- [ ] #3 Memories proposed for the docs appear in the phase 3 plan as individual line items, and none is written without the user approving that item
- [ ] #4 The behavior is the same in conform mode and bundle mode
- [ ] #5 The skill text names no harness-specific path or product for memory
- [ ] #6 The read-by-default or ask-first question is answered by the user and the skill follows the answer
- [ ] #7 `docs/anamnesis-plugin.md` describes the memory step, citing a run against a repository whose harness memory holds at least one repository fact
<!-- AC:END -->
