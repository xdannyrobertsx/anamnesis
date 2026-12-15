# Backlog: what gets tracked

`backlog/` is the execution layer: a Backlog.md board, read and changed through
the `backlog` CLI. It is how work survives across sessions, machines, and
users. The **how** (commands, statuses and priorities, cancelling, closing) is
the `project-tracking` skill's job; invoke it before touching the board. This
rule is the **what**.

## What makes something a project

A project is a milestone and its tasks. Work is a project when it has all
three of:

1. **Multiple units**, each individually closeable.
2. A **defined end state**: what "done" means is known before starting.
3. Enough length that "what's left?" is a question someone will actually ask.

One-shot fixes are not projects. Open-ended ledgers (QA findings runs,
tech-debt lists) are not projects either; they accrete, they don't finish.
Neither goes on the board.

**The user decides when an endeavor becomes a project.** An agent may point out
that work looks like one; it never creates a project unasked. Until then, raw
material stays in your $SCRATCHPAD with no structure demanded.

## What does not live on the board

Durable knowledge. When a project produces something worth referencing later —
an architecture decision, a runbook, a requirement — it goes in
[`docs/`](../../docs/index.md) and the task or milestone links to it.

## Identity

Agents don't have their own names — what matters is who you belong to. You
sign as your human: `git config user.name`, lowercased and hyphenated.
