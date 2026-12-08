---
id: TASK-005
title: Make skill bodies tool-neutral
status: todo
assignee: []
created_date: '2026-12-08T18:14:46Z'
labels: []
milestone: m-0
dependencies: []
priority: medium
ordinal: 5000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Skill bodies use Claude Code substitutions: `$ARGUMENTS` in `begin` and `${CLAUDE_SKILL_DIR}` for the bundle-check path. Rewrite so another client can follow them: take the target path from the user's request, and reference bundled files by path relative to the skill directory.
<!-- SECTION:DESCRIPTION:END -->
