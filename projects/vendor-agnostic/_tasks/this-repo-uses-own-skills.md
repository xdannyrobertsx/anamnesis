---
title: "Keep the skills usable inside this repo"
status: todo
priority: medium
dependencies: ["[[skills-to-fixed-location]]"]
---

Once the skills leave `.claude/skills/`, this repo no longer loads them as project skills. Decide how it gets them back: install its own plugin (prefixed names everywhere) or another mechanism. Update `.claude/CLAUDE.md` and `docs/index.md` pointers to match.
