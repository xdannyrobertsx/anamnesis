---
title: "Keep subagents as a Claude Code extension with an inline fallback"
status: todo
priority: medium
---

Agent Plugins has no subagent component. Keep `doc-auditor` for Claude Code (listed in `.claude-plugin/plugin.json`, possibly in a client extension directory), and make `begin` run its audit and cold read inline when the client can't spawn subagents.
