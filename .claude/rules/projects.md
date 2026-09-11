# Projects: when work becomes one

`projects/` is the execution layer — status boards in the Obsidian Project
Manager plugin format, one folder per project, one pm-task file per unit under
`_tasks/`. The **how** (file format, valid status/priority ids, `data.json`) is
the `obsidian-project-manager` skill's job. This rule is the **when**.

## When to convert work into a project

A body of work earns a project when all three hold:

1. It decomposes into **multiple units**, each individually closeable.
2. It has a **defined end state** — you can say what "done" means before
   starting.
3. It will run long enough that "what's left?" is a question someone will
   actually ask.

One-shot fixes stay in notes. Open-ended ledgers (QA findings runs, tech-debt
lists) stay in notes — they accrete, they don't finish.

## Lifecycle

1. Raw material lands in your $SCRATCHPAD — no structure demanded yet.
2. When the batch is in and the unit decomposition is known, convert: create the
   project folder, one task per unit, and fold the scratch note's content into
   the proper detail note(s).
3. Work the units; task files carry `status`, `progress`, dates, commits +
   verdict summaries.
4. On close: all tasks `done`, boxes checked in the project root file, project
   complete!
