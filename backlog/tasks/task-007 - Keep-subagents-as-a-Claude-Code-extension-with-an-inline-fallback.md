---
id: TASK-007
title: Keep subagents as a Claude Code extension with an inline fallback
status: todo
assignee: []
created_date: '2026-12-08T18:14:47Z'
labels: []
milestone: m-0
dependencies: []
priority: medium
ordinal: 7000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Agent Plugins has no subagent component. Keep `doc-auditor` for Claude Code (listed in `.claude-plugin/plugin.json`, possibly in a client extension directory), and make `begin` run its audit and cold read inline when the client can't spawn subagents.
<!-- SECTION:DESCRIPTION:END -->
