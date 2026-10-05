---
pm-task: true
projectId: nyn67y7byt6pfjpb
parentId: ""
id: kmrnb33mrr0yraq9
title: "Move skills to the fixed skills/ location"
type: task
status: todo
priority: high
start: ""
due: ""
progress: 0
assignees: []
tags: []
subtaskIds: []
dependencies: []
customFields: []
createdAt: 2026-10-05T21:27:52.000Z
updatedAt: 2026-10-05T21:27:52.000Z
---

Agent Plugins discovers skills only at root `skills/<name>/SKILL.md`; `plugin.json` cannot redirect it. Move `begin` and `documentation-writing` from `.claude/skills/` to `skills/`. Claude Code scans root `skills/` by default, so drop the `skills` paths from `.claude-plugin/plugin.json`.

Project: [[vendor-agnostic|vendor-agnostic]]
