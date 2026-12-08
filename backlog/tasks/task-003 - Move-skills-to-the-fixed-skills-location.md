---
id: TASK-003
title: Move skills to the fixed skills/ location
status: todo
assignee: []
created_date: '2026-12-08T18:14:46Z'
labels: []
milestone: m-0
dependencies: []
priority: high
ordinal: 3000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Agent Plugins discovers skills only at root `skills/<name>/SKILL.md`; `plugin.json` cannot redirect it. Move `begin` and `documentation-writing` from `.claude/skills/` to `skills/`. Claude Code scans root `skills/` by default, so drop the `skills` paths from `.claude-plugin/plugin.json`.
<!-- SECTION:DESCRIPTION:END -->
