---
title: "vendor-agnostic"
description: "Make the anamnesis plugin conform to Agent Plugins v1.0.0 while it keeps working in Claude Code."
---

Make the anamnesis plugin a conformant Agent Plugins v1.0.0 package, so
Agent Plugins clients (Cursor, Copilot, Codex, Kiro, Hermes) load it, while
Claude Code keeps loading it with its own manifest.

**Done when:** root `plugin.json` validates against the 1.0.0 schema, both
skills pass `skills-ref validate` and live at `skills/`, `claude plugin
validate` passes, and `/anamnesis:begin` still works in Claude Code.

What the format requires and how Claude Code treats it:
[Agent Plugins format and Claude Code](../../docs/agent-plugins.md).

## Tasks

- [[_tasks/decide-claude-only-fields|Decide fate of Claude-only skill fields]]
- [[_tasks/root-plugin-manifest|Add root plugin.json per Agent Plugins v1.0.0]]
- [[_tasks/skills-to-fixed-location|Move skills to the fixed skills/ location]]
- [[_tasks/this-repo-uses-own-skills|Keep the skills usable inside this repo]]
- [[_tasks/portable-skill-instructions|Make skill bodies tool-neutral]]
- [[_tasks/skills-pass-validation|Both skills pass Agent Skills validation]]
- [[_tasks/subagent-fallback|Keep subagents as a Claude Code extension with an inline fallback]]
- [[_tasks/conformance-checks-and-docs|Conformance checks and docs]]
