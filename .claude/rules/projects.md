# Projects: when work becomes one

`projects/` is the execution layer — status boards in the Obsidian Project
Manager plugin format, one folder per project, one pm-task file per unit under
`_tasks/`. The **how** (file format, valid status/priority ids, `data.json`) is
the `obsidian-project-manager` skill's job. This rule is the **when**.

## How projects are organized

| Concept     | Primary purpose                                                          | Core question it answers                                      | Typical contents / output                                                                | Time orientation                                        | Key distinction                                                               |
| ----------- | ------------------------------------------------------------------------ | ------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------- | ----------------------------------------------------------------------------- |
| **Task**    | Track a discrete unit of work                                            | **What needs to be done?**                                    | Task, bug, story, request, acceptance criteria, assignee, status                         | Usually short-lived; moves toward completion            | The basic actionable unit of work                                             |
| **Project** | Group related tickets around a larger outcome or initiative              | **What larger goal does this work contribute to?**            | Collection of related tasks, broader scope, business/technical objective                 | Usually spans multiple sessions                         | Organizes work by **purpose/scope**, not by time                              |
| **Sprint**  | Define a fixed period in which selected work is intended to be completed | **What are we focusing on during this timebox?**              | A selected set of tasks, usually with a sprint goal                                      | Fixed-duration, often a session or two                  | Organizes work by **time**; primarily a Scrum concept rather than pure Kanban |
| **Retro**   | Inspect and improve how the processes work                               | **What should we keep, stop, or change about our processes?** | Observations, lessons learned, process changes, action items                             | Recurring; often after a sprint or on a regular cadence | Focuses on the **processes**                                                  |

Durable knowledge does not live here. When a project produces something worth
referencing later — an architecture decision, a runbook, a requirement — it goes
in [`docs/`](../../docs/index.md) and the project links to it.

### Identity in projects

**Identity**: agents don't have their own names — what matters is who you belong
to. You sign as your human: `git config user.name`, lowercased and hyphenated.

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
