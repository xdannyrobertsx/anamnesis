# Projects: what they are

`backlog/` is the execution layer: a Backlog.md board with one milestone per
project and one task per unit, read and changed through the `backlog` CLI. It
is how work survives across sessions, machines, and users. The **how**
(commands, valid statuses and priorities, the board) is the `project-tracking`
skill's job. This rule is the **what**.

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

## What makes something a project

A project is a body of work with all three of:

1. **Multiple units**, each individually closeable.
2. A **defined end state**: what "done" means is known before starting.
3. Enough length that "what's left?" is a question someone will actually ask.

One-shot fixes are not projects. Open-ended ledgers (QA findings runs,
tech-debt lists) are not projects either; they accrete, they don't finish.
Both belong in notes.

**The user decides when an endeavor becomes a project.** An agent may point out
that work looks like one; it never creates a project unasked.

## Lifecycle

1. Raw material lands in your $SCRATCHPAD — no structure demanded yet.
2. When the user makes it a project, convert: create the milestone, one task
   per unit, and fold the scratch note's content into the milestone and task
   descriptions.
3. Work the units; tasks carry `status` and, in their notes and final summary,
   commits + verdicts.
4. On close: every task `done` or archived (cancelled work is archived, not
   given a status), project complete!
