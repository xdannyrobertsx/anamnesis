---
pm-task: true
projectId: nyn67y7byt6pfjpb
parentId: ""
id: 9k4lz4yox4hcrfh8
title: "Make skill bodies tool-neutral"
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

Skill bodies use Claude Code substitutions: `$ARGUMENTS` in `begin` and `${CLAUDE_SKILL_DIR}` for the bundle-check path. Rewrite so another client can follow them: take the target path from the user's request, and reference bundled files by path relative to the skill directory.

Project: [[vendor-agnostic|vendor-agnostic]]
