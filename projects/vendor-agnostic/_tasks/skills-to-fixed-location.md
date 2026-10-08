---
title: "Move skills to the fixed skills/ location"
status: todo
priority: high
---

Agent Plugins discovers skills only at root `skills/<name>/SKILL.md`; `plugin.json` cannot redirect it. Move `begin` and `documentation-writing` from `.claude/skills/` to `skills/`. Claude Code scans root `skills/` by default, so drop the `skills` paths from `.claude-plugin/plugin.json`.
