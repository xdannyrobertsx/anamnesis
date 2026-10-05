---
pm-task: true
projectId: nyn67y7byt6pfjpb
parentId: ""
id: cqnn3etjd4wfyc90
title: "Keep subagents as a Claude Code extension with an inline fallback"
type: task
status: todo
priority: medium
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

Agent Plugins has no subagent component. Keep `doc-auditor` for Claude Code (listed in `.claude-plugin/plugin.json`, possibly in a client extension directory), and make `begin` run its audit and cold read inline when the client can't spawn subagents.

Project: [[vendor-agnostic|vendor-agnostic]]
