---
title: Conformance checks and docs
status: todo
priority: medium
dependencies:
  - "[[root-plugin-manifest]]"
  - "[[skills-pass-validation]]"
  - "[[subagent-fallback]]"
  - "[[this-repo-uses-own-skills]]"
---

Run all three checks: the Agent Plugins schema on `plugin.json`, `skills-ref` on each skill, and `claude plugin validate`. Update `docs/anamnesis-plugin.md` for the new layout and add the checks to its "Change it" steps. Bump `version` in both manifests.
