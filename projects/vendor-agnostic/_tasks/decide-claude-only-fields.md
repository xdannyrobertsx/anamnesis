---
pm-task: true
projectId: nyn67y7byt6pfjpb
parentId: ""
id: 0cocg0i8ze9g15pt
title: "Decide fate of Claude-only skill fields"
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

`begin` uses `disable-model-invocation` and `argument-hint`; `documentation-writing` uses `user-invocable`. All three fail Agent Skills validation, so Agent Plugins clients skip both skills. Decide per field: drop it, move it under `metadata`, or keep a Claude-only behavior some other way. A person decides: it trades Claude Code behavior (manual-only `begin`, hidden format skill) for portability. Check first whether Claude Code reads anything from `metadata` (unconfirmed in the docs reference).

Project: [[vendor-agnostic|vendor-agnostic]]
