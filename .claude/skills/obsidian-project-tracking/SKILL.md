---
name: obsidian-project-tracking
description: Create, update, and read projects and their tasks under this vault's projects/ folder — plain markdown + frontmatter, viewed as a kanban board through an Obsidian Base. Use when asked what's left on a project, to pick up work from an earlier session, to start or close a task, to break a project into tasks, or to change a task's status.
---

# Obsidian project tracking

A project is a folder of markdown files. Agents read and write the files;
Obsidian renders them as a kanban board through core Bases
(`projects/roadmap.base`). No plugin owns the format — this skill does.

What a project is, and who decides when work becomes one:
[`.claude/rules/projects.md`](../../rules/projects.md).

## Layout

```
projects/
  roadmap.base              # the board, shared by every project
  <project>/
    <project>.md            # project note
    _tasks/
      <task-slug>.md        # one file per task
```

A task belongs to a project by living in its `_tasks/` folder. There is no
id and no cross-reference to keep in sync.

Task slugs are unique across `projects/`, so a bare `[[<task-slug>]]` link
resolves to exactly one file. Check before creating one:
`find projects -path '*/_tasks/<task-slug>.md'`.

## Project note

```markdown
---
title: "<project>"
description: "<one line>"
---

<what the project is for>

**Done when:** <the end state, stated before work starts>

## Tasks

- [[_tasks/<task-slug>|<task title>]]
```

The task list is links only, with no checkboxes. Status lives in each task
file and nowhere else.

## Task note

```markdown
---
title: "<task title>"
status: todo
priority: high
dependencies: ["[[<task-slug>]]", "[[<task-slug>]]"]
---

<what this task does and what done means for it>
```

| Field          | Required | Values                                                       |
| -------------- | -------- | ------------------------------------------------------------ |
| `title`        | yes      | quoted string; the board shows it as the card title           |
| `status`       | yes      | `todo`, `in-progress`, `blocked`, `review`, `done`, `cancelled` |
| `priority`     | yes      | `critical`, `high`, `medium`, `low`                           |
| `dependencies` | no       | links to tasks that must finish first; omit when there are none |

`done` and `cancelled` close a task. A project is closed when every task is
closed.

As work happens, append to the task body: what was done, the commits, and
the verdict. Dates come from git; don't add date fields.

## The board

`projects/roadmap.base` filters to `projects/*/_tasks/*.md` and has two
views:

- **Board**: kanban grouped by `status`, with columns pinned by
  `groupOrder`. `cancelled` is deliberately left out of the pinned list.
- **Off-vocabulary**: tasks whose `status` or `priority` is missing or not
  in the tables above.

`groupOrder` hides every status it doesn't list, so a task with a typo in
its status disappears from the Board without any error. The Off-vocabulary
view is the only place it shows up. **If you add or rename a status or
priority, change all three in the same edit:** the table above, the Board's
`groupOrder`, and the Off-vocabulary filters.

Dragging a card in Obsidian rewrites that note's `status` and reformats its
frontmatter in block style (lists become `- item` lines). Read both list
forms; write either.

Obsidian also rewrites `roadmap.base` itself when it saves a view: it strips
comments and unneeded quotes. Explanations go in this skill, not in the
`.base` file.
