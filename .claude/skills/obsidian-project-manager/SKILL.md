---
name: obsidian-project-manager
description: Create and edit projects and tasks for the "Project Manager" Obsidian plugin (id project-manager, by Stepan Kropachev) via its markdown+frontmatter file format. Use when working with files under a vault's projects folder, when the user mentions Kanban/Gantt/table views backed by project or task notes, or when asked to track work items as tasks rather than a canvas or plain checklist.
---

# Obsidian Project Manager Skill

Drives the **Project Manager** community plugin (`.obsidian/plugins/project-manager`)
purely by writing the markdown files it reads — there is no API, this is a
file-format skill like `json-canvas` or `obsidian-bases`.

## Before writing anything: read the vault's own settings

This plugin's valid values are **user-configurable per vault**. Don't assume
the values below still hold — they are what one vault had on 2026-08-31, given
as a *shape*, not a hardcoded truth.

```bash
cat .obsidian/plugins/project-manager/data.json
```

Pull from it, every time:
- `projectsFolder` — where project files live (was `"projects"`)
- `statuses[]` — valid `status` ids for tasks (each has `id`, `label`, `color`, `complete`)
- `priorities[]` — valid `priority` ids (each has `id`, `label`, `color`)

Then find **at least one existing project note and one existing task note** in
the vault and match their frontmatter shape. Don't stop at one task note if
you can find two — a single example can be a placeholder someone created
while testing the plugin (this happened in this vault: a task body read
literally "test description"). Cross-check against a second one, or against
the field reference below, before trusting it.

## File layout

```
<projectsFolder>/
  <project-slug>/
    <project-slug>.md      # pm-project note
    _tasks/
      <task-slug>.md        # pm-task notes, one per file
```

A project note links out to its tasks with wikilinks under a `## Tasks`
heading (or similar); each task note links back with `Project: [[project-slug|label]]`
in its body. The plugin appears to associate tasks to a project primarily via
each task's `projectId` frontmatter field — keep the project's `taskIds` array
in sync too, since that's the shape observed in working files, but this
skill has not verified which of the two the plugin actually reads at render
time. Keep both in sync to be safe.

`projectId`, `taskIds`, `subtaskIds`, and `dependencies` all hold Obsidian
wikilinks at rest, not raw ids — the plugin's frontmatter writer builds each
one as `` `[[${path}]]` `` (or `` `[[${path}|${title}]]` `` when the link
text and title differ), unconditionally, independent of the vault's
`useMarkdownLinks` setting. **Write plain ids by hand** (per the field
tables below) — the plugin normalizes them to wikilinks itself on first
load/save, and there's no evidence it requires the wikilink form as input.

## Frontmatter: project note (`pm-project: true`)

| Field | Type | Notes |
| --- | --- | --- |
| `pm-project` | bool | always `true` |
| `id` | string | 16-char lowercase alphanumeric, unique |
| `title` | string | |
| `description` | string | |
| `color` | hex string | e.g. `"#ffea00"` |
| `icon` | string | a Lucide icon id, e.g. `"lucide-activity-square"` |
| `taskIds` | string[] | plain ids of this project's tasks on write — the plugin rewrites these to wikilinks (`[[_tasks/<slug>\|<title>]]`) on load/save; keep in sync with each task's `projectId` |
| `customFields` | array | shape unconfirmed — the one project note seen used `[]` |
| `teamMembers` | array | |
| `savedViews` | array | |
| `createdAt` / `updatedAt` | ISO timestamp | |

## Frontmatter: task note (`pm-task: true`)

| Field | Type | Notes |
| --- | --- | --- |
| `pm-task` | bool | always `true` |
| `projectId` | string | plain id matching the parent project's `id` on write — the plugin rewrites it to a wikilink (`[[../<project-slug>\|<title>]]`) on load/save |
| `parentId` | string \| blank | set for a subtask, blank for a top-level task; a blank/falsy value is treated as absent internally and may write back out as a bare `parentId:` (null) rather than `parentId: ""` — unconfirmed whether this is plugin normalization or just the YAML writer's null rendering |
| `id` | string | 16-char lowercase alphanumeric, unique |
| `title` | string | |
| `type` | `"task"` \| `"milestone"` | confirmed both exist in the plugin bundle — a milestone uses a single date field and is not progress-tracked the way a task is; this skill has only exercised `"task"` |
| `status` | string | must be one of `data.json`'s `statuses[].id` |
| `priority` | string | must be one of `data.json`'s `priorities[].id` |
| `start` | date string or `""` | leave blank if not yet started; a quoted ISO string may lose its quotes on the plugin's next write (unconfirmed whether this is meaningful or just YAML-writer style) |
| `due` | date string or `""` | same quoting caveat as `start` |
| `progress` | integer 0-100 | manual in every task seen; whether it auto-rolls up from subtasks is unconfirmed |
| `assignees` | array | |
| `tags` | array | |
| `subtaskIds` | string[] | plain ids on write — rewritten to wikilinks when the subtask resolves to a real file (falls back to raw id otherwise) |
| `dependencies` | string[] | plain ids on write — rewritten to wikilinks (`[[<slug>\|<title>]]`) on load/save; drives some scheduling logic alongside the `autoSchedule` setting; semantics beyond that untested by this skill |
| `customFields` | array or object | **unconfirmed shape** — project-level examples used `[]`; a default-object snippet in the plugin bundle used `{}` for what may be a different context. Inspect a real task using custom fields before assuming either shape, or ask the user |
| `createdAt` / `updatedAt` | ISO timestamp | |

Body: a short plain-text description, then a blank line, then
`Project: [[project-slug|display name]]`.

## ID generation

No known required algorithm — 16-char lowercase alphanumeric strings work
(confirmed rendering correctly in-app). Generate with:

```bash
python3 -c "import random, string; print(''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(16)))"
```

## Workflow

1. Read `data.json` for `projectsFolder`, `statuses`, `priorities` (see above).
2. Find and read an existing project + task note for shape confirmation — two
   examples if available.
3. Create/update the project note, task notes, and keep `taskIds` /
   `projectId` cross-references in sync.
4. **Tell the user the shape is unverified until they open the vault and
   check the render** — this plugin has no CLI or API this skill can use to
   confirm on its own. Don't report the work as done before that; report it
   as written and awaiting a look.

## Known gaps (don't present these as settled)

- Whether `taskIds` on the project or `projectId` on the task (or both) is
  load-bearing for the plugin actually finding a task.
- `customFields` shape at the task level (array vs. object/map).
- Whether `progress` auto-computes from `subtaskIds` or is always manual.
- `dependencies` / `autoSchedule` interaction (Gantt scheduling logic exists
  in the bundle; untested here).
- `milestone` type's full field set beyond "uses a date instead of start/due."
- Whether a blank `parentId` writing back as `parentId:` (null) instead of
  `parentId: ""` reflects real internal normalization or is just the YAML
  writer's usual null rendering.
- Whether quoted ISO date strings losing their quotes on rewrite means
  anything beyond YAML-writer style.

If a task depends on one of these being right, either grep
`.obsidian/plugins/project-manager/main.js` for the relevant key (it's a
minified bundle, but literal frontmatter key names survive un-mangled) or
ask the user to check it in the app rather than asserting an answer.
