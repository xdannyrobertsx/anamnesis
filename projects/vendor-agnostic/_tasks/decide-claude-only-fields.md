---
title: "Decide fate of Claude-only skill fields"
status: todo
priority: high
---

`begin` uses `disable-model-invocation` and `argument-hint`; `documentation-writing` uses `user-invocable`. All three fail Agent Skills validation, so Agent Plugins clients skip both skills. Decide per field: drop it, move it under `metadata`, or keep a Claude-only behavior some other way. A person decides: it trades Claude Code behavior (manual-only `begin`, hidden format skill) for portability. Check first whether Claude Code reads anything from `metadata` (unconfirmed in the docs reference).
