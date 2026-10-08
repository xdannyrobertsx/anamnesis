---
title: "Make skill bodies tool-neutral"
status: todo
priority: medium
---

Skill bodies use Claude Code substitutions: `$ARGUMENTS` in `begin` and `${CLAUDE_SKILL_DIR}` for the bundle-check path. Rewrite so another client can follow them: take the target path from the user's request, and reference bundled files by path relative to the skill directory.
