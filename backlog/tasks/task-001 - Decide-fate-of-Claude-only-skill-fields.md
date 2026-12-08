---
id: TASK-001
title: Decide fate of Claude-only skill fields
status: todo
assignee: []
created_date: '2026-12-08T18:14:46Z'
labels: []
milestone: m-0
dependencies: []
priority: high
ordinal: 1000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
`begin` uses `disable-model-invocation` and `argument-hint`; `documentation-writing` uses `user-invocable`. All three fail Agent Skills validation, so Agent Plugins clients skip both skills. Decide per field: drop it, move it under `metadata`, or keep a Claude-only behavior some other way. A person decides: it trades Claude Code behavior (manual-only `begin`, hidden format skill) for portability. Check first whether Claude Code reads anything from `metadata` (unconfirmed in the docs reference).
<!-- SECTION:DESCRIPTION:END -->
