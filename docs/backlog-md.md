---
type: Reference
title: Backlog.md CLI behavior
description: How the Backlog.md CLI decides a task is finished, what archiving does to dependencies, and which init and config choices are hard to change.
tags: [backlog, project-tracking, tooling]
sources:
  - id: probe
    resource: local probes with Backlog.md 1.57.4 in throwaway git repositories
    title: backlog init, config, task, and milestone commands run with varied flags and config
    last_modified: 2026-12-08T00:00:00Z
  - id: guides
    resource: backlog instructions overview · task-creation · task-execution · task-finalization (Backlog.md 1.57.4)
    title: Workflow guides the CLI prints for agents
    last_modified: 2026-12-08T00:00:00Z
  - id: help
    resource: backlog init --help · backlog config set --help · backlog config list (Backlog.md 1.57.4)
    title: CLI help and config listing
    last_modified: 2026-12-08T00:00:00Z
  - id: pkg
    resource: backlog.md npm package · package.json
    title: Package metadata (homepage https://backlog.md, repository https://github.com/MrLesk/Backlog.md)
    last_modified: 2026-12-08T00:00:00Z
---

# Backlog.md CLI behavior

[Backlog.md](https://backlog.md) is a CLI (`backlog`) that keeps tasks,
milestones, and its config as markdown and YAML inside a repository.[^pkg]
This page records the behavior that is not obvious from `--help`. The
conventions this repository layers on top are in the `project-tracking`
skill (`.claude/skills/project-tracking/SKILL.md`).

## One status finishes a task: the last one in `statuses`

Backlog treats the **last entry** of the `statuses` list in its config as the
only finished status. Its guides call it "the configured final status".[^guides]
Position decides it, not the name.[^probe]

| `statuses` ends in | Tasks set to | Milestone count | Dependents show under `task list --ready` |
| ------------------ | ------------ | --------------- | ----------------------------------------- |
| `cancelled`        | `done`       | not counted     | no                                        |
| `cancelled`        | `cancelled`  | counted         | yes                                       |
| `done`             | `cancelled`  | not counted     | no                                        |
| `done`             | `done`       | counted         | yes                                       |

A second closing status therefore cannot exist. Any status that is not last
keeps its dependents blocked and holds its milestone open.

## Archiving

`backlog task archive <id>` moves a task in any status from `tasks/` to
`archive/tasks/`. The guides name it as the way to take cancelled, duplicate,
or invalid work off the board.[^guides]

- An archived task keeps its ID, and other tasks keep their dependency on
  it.[^guides]
- A dependency on an archived task is satisfied only if that task was in the
  final status. Archiving an unfinished task leaves its dependents
  blocked.[^guides][^probe]
- An archived task no longer counts toward its milestone: a milestone at
  "1/3 done" reads "1/2 done" after one unfinished task is archived.[^probe]
- Archived tasks are read-only until `backlog task restore <id>`.[^guides]

`backlog task edit <id> --dep <ids>` **replaces** the dependency list, and
`--dep ""` empties it.[^probe]

## Milestones

A milestone is a file in `milestones/` with an id (`m-0`), a title, and a
description body. Tasks join it with `-m <id or title>`.[^probe]

- `backlog milestone list` prints each active milestone with a "done" count.
- When every task is in the final status, the milestone moves to "Completed
  milestones", collapsed unless `--show-completed` is passed.
- `backlog milestone archive <name>` moves the file to `archive/milestones/`
  and removes it from both lists.[^probe]

A task also has a `project` field (`--project`), which takes its values from
`projects` in the config. It is a label to filter by: it writes no file of its
own, and no command reports completion per project.[^help][^probe]

## Init choices

`backlog init` prompts for its choices; `--defaults` answers every prompt with
the default.[^help]

| Choice | Behavior |
| ------ | -------- |
| `--task-prefix` | Read-only after init: `backlog config list` marks it so and `config set` does not accept it.[^help] |
| `--backlog-dir <custom path>` | Refused unless `--config-location root`, which puts `backlog.config.yml` at the repository root. The built-in `backlog` directory keeps `config.yml` inside the folder.[^probe] |
| `--check-branches false` | Writes `check_active_branches: false` and also `remote_operations: false`.[^probe] |
| `--zero-padded-ids 3` | IDs and filenames are padded: `TASK-001`, `task-001 - <Title>.md`.[^probe] |
| `--integration-mode none` | Writes no agent instruction files. It is rejected together with `--agent-instructions` or `--install-claude-agent`.[^probe] |
| `--agent-instructions claude` | Writes a `CLAUDE.md` at the repository root even when `.claude/CLAUDE.md` exists, and leaves that file untouched. The block it writes tells agents to run `backlog instructions overview` at the start of every conversation.[^probe] |
| `--install-claude-agent true` | Writes `.claude/agents/project-manager-backlog.md` (197 lines).[^probe] |

With `--defaults`, init does not commit; it writes `auto_commit: false`.[^probe]

**Unconfirmed:** what `--integration-mode mcp` writes or registers. It was not
run; running it in a throwaway repository and diffing the Claude Code
configuration before and after would confirm it.

## Config

- `backlog config set` accepts a fixed list of keys. `statuses`, `priorities`,
  and `projects` are not among them.[^help]
- Editing those keys by hand in `config.yml` works: custom lowercase statuses
  and a fourth priority (`critical`) are accepted by `task create` and `task
  edit`, and `task list` groups by them.[^probe]
- The default priorities are `High, Medium, Low`.[^help]
- `backlog config set` rewrites `config.yml` and keeps hand-added `statuses`
  and `priorities`.[^probe]

## Editor

Pressing `E` in the terminal task view (`backlog task view <id>`) opens the
task file in an editor, chosen in this order:[^probe]

1. the `EDITOR` environment variable;
2. `default_editor` in the config;
3. on macOS, `nano`.

- `default_editor` can be a bare command name such as `nvim`. It is looked up
  on `PATH` when the editor is launched.
- `backlog config set defaultEditor <command>` refuses a command that is not
  on `PATH` and leaves the config unchanged.
- A `default_editor` that names a missing command does not affect commands
  that open no editor.
- `backlog init --defaults` copies `EDITOR` verbatim into `default_editor`, so
  an absolute path such as `/opt/homebrew/bin/nvim` lands in the config. With
  `EDITOR` unset it writes no `default_editor` line.
- Because `EDITOR` wins, `default_editor` only takes effect on a machine where
  `EDITOR` is unset.

**Unconfirmed:** the fallback editor on Linux and Windows. The embedded source
reads `nano` and `notepad`; neither platform was run.

## What it writes

```text
backlog/
├── config.yml
├── tasks/              task-001 - <Title>.md
├── milestones/         m-0 - <title>.md
├── drafts/  docs/  decisions/
└── archive/            tasks/  milestones/  drafts/
```

The folders other than `tasks/` and `milestones/` are created empty.[^probe]

- Task frontmatter: `id`, `title`, `status`, `assignee`, `created_date`,
  `labels`, `milestone`, `dependencies` (task IDs), `priority`, `ordinal`.
  `updated_date` appears after the first edit. The CLI stamps the dates, and
  `backlog init` has no option to turn them off.[^probe][^help]
- The description sits between `<!-- SECTION:DESCRIPTION:BEGIN -->` and
  `<!-- SECTION:DESCRIPTION:END -->` markers.[^probe]
- A title edit renames the file; the ID stays.[^guides]
- The guides tell agents never to edit task, draft, document, decision, or
  milestone files directly.[^guides]

`backlog doctor` reports duplicate IDs and self-referential or cyclic
dependencies.[^help]

[^probe]: Local probes with Backlog.md 1.57.4 in throwaway git repositories.
[^guides]: `backlog instructions <guide>` output, Backlog.md 1.57.4.
[^help]: `backlog init --help`, `backlog config set --help`, `backlog config list`, Backlog.md 1.57.4.
[^pkg]: `package.json` of the installed `backlog.md` package.
