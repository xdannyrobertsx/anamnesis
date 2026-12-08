---
name: project-tracking
description: Create, update, and read projects and their tasks in this repository's backlog/ folder through the Backlog.md CLI. Use when asked what's left on a project, to pick up work from an earlier session, to start, close, or cancel a task, to break a project into tasks, or to change a task's status.
---

# Project tracking

Projects and tasks live in `backlog/` and belong to the
[Backlog.md](https://backlog.md) CLI (`backlog`). Read and change them through
the CLI, never by editing the markdown: the CLI keeps IDs, filenames, dates,
and dependency links consistent.

What a project is, and who decides when work becomes one:
[`.claude/rules/projects.md`](../../rules/projects.md). How the tool behaves
where `--help` doesn't say:
[Backlog.md CLI behavior](../../../docs/backlog-md.md).

## Read the tool's own guide first

Backlog prints its workflow guides. Read the one that matches before acting:

| Before                                                 | Run                                       |
| ------------------------------------------------------ | ----------------------------------------- |
| anything, once per session                             | `backlog instructions overview`           |
| creating or splitting tasks                            | `backlog instructions task-creation`      |
| starting work, changing status or assignee, adding notes | `backlog instructions task-execution`   |
| closing a task                                         | `backlog instructions task-finalization`  |

`backlog <command> --help` lists every field. Add `--plain` for plain text
output.

## How this repository uses it

| Here                  | In Backlog                                                         |
| --------------------- | ------------------------------------------------------------------ |
| project               | a milestone; its description holds the purpose and **Done when:**  |
| task                  | a task assigned to that milestone with `-m <project>`              |
| "what's left?"        | `backlog task list -m <project> --plain`                           |
| what can start now    | `backlog task list --ready --plain`                                |
| progress per project  | `backlog milestone list --plain`                                   |
| the board             | `backlog board` (terminal) or `backlog browser` (web)              |

Start a project with `backlog milestone add <project> -d '<description>'`.
Quote any text holding backticks with single quotes, or the shell runs them.

## Vocabulary

Set in `backlog/config.yml`:

- `status`: `todo`, `in-progress`, `blocked`, `review`, `done`
- `priority`: `critical`, `high`, `medium`, `low`

`done` is the last entry of `statuses` on purpose. Backlog treats the last
entry as the only status that finishes a task, so a status added after it
would stop `done` from unblocking dependents or counting toward a milestone.
Add new statuses before `done`.

## Working a task

- Sign as your human: `-a @<name>`, where `<name>` is `git config user.name`,
  lowercased and hyphenated.
- Record progress and commits with `--append-notes`, and the verdict with
  `--final-summary`, before setting `-s done`.

## Cancelling a task

There is no cancelled status. Archive the task: `backlog task archive <id>`.

An archived task that was not `done` still blocks every task that depends on
it. For each dependent, decide whether it still makes sense, then reset its
dependencies with `backlog task edit <id> --dep <remaining ids>` (`--dep ""`
clears them).

## Closing a project

A project is closed when every task is `done` or archived. Then archive the
milestone: `backlog milestone archive <project>`.

## Not used here

`backlog doc` and `backlog decision`, and the `backlog/docs/` and
`backlog/decisions/` folders they write to. Knowledge a project produces goes
in [`docs/`](../../../docs/index.md); the task or milestone links to it.
