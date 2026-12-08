---
id: m-0
title: "vendor-agnostic"
---

## Description

Make the anamnesis plugin a conformant Agent Plugins v1.0.0 package, so
Agent Plugins clients (Cursor, Copilot, Codex, Kiro, Hermes) load it, while
Claude Code keeps loading it with its own manifest.

**Done when:** root `plugin.json` validates against the 1.0.0 schema, both
skills pass `skills-ref validate` and live at `skills/`, `claude plugin
validate` passes, and `/anamnesis:begin` still works in Claude Code.

What the format requires and how Claude Code treats it:
[Agent Plugins format and Claude Code](../../docs/agent-plugins.md).
