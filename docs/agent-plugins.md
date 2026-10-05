---
type: Reference
title: Agent Plugins format and Claude Code
description: What the vendor-neutral Agent Plugins v1.0.0 format requires, and how Claude Code treats a package built to it.
tags: [plugin, agent-plugins, agent-skills, claude-code]
sources:
  - id: ap-spec
    resource: https://agent-plugins.org/specification
    title: Agent Plugins Specification v1.0.0 (status Published)
    last_modified: 2026-10-05T00:00:00Z
  - id: ap-clients
    resource: https://agent-plugins.org/compatible-clients
    title: Agent Plugins — Compatible clients
    last_modified: 2026-10-05T00:00:00Z
  - id: as-spec
    resource: https://agentskills.io/specification
    title: Agent Skills specification
    last_modified: 2026-10-05T00:00:00Z
  - id: probe
    resource: local probes with Claude Code 2.1.288 and skills-ref @ agentskills/agentskills 69ef37e
    title: claude plugin validate/details/list on an Agent Plugins-only package; skills-ref validate on this repo's skills
    last_modified: 2026-10-05T00:00:00Z
---

# Agent Plugins format and Claude Code

Agent Plugins is a vendor-neutral package format for skills and MCP servers.
Version 1.0.0 is published at agent-plugins.org.[^spec] Clients listed as
compatible: Cursor, GitHub Copilot, ChatGPT & Codex, Kiro, Hermes Agent.
Claude Code is not listed.[^clients]

## What a conformant package is

```text
<plugin-root>/
├── plugin.json        # required, closed schema
├── skills/            # optional; each immediate child with a SKILL.md is a skill
│   └── <name>/SKILL.md
├── mcp.json           # optional; MCP servers
└── <reverse.domain>/  # optional client extension directory, ignored by other clients
```

- **Manifest:** `plugin.json` at the root, exactly one. Required:
  `"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"`
  and `name` (1–64 chars: lowercase letters, digits, `-`, `.`). Optional:
  `version`, `description`, `author`, `homepage`, `repository`, `license`,
  `keywords`, `extensions`. Any other top-level field is reported and
  ignored; other schema violations reject the plugin.[^spec]
- **Fixed locations:** clients discover components only at `skills/` and
  `mcp.json`. `plugin.json` cannot point elsewhere or declare components
  inline.[^spec]
- **Two component types:** skills and MCP servers. Clients ignore any other
  type; there is no portable subagent, hook, or command.[^spec]
- **Skills** must conform to the Agent Skills specification. A
  non-conforming skill is skipped, not loaded.[^spec]
- **Paths** supplied by the package stay inside the plugin root; configured
  plugin-relative paths start with `./`.[^spec]
- **Client-specific data** goes under `extensions` keyed by reverse-domain
  namespace, and client-owned files in a top-level directory named exactly
  that namespace.[^spec]
- Installation, distribution, marketplaces, enablement, and updates are
  outside the format.[^spec]

## Agent Skills frontmatter

Allowed fields: `name` (required; lowercase letters, digits, hyphens; ≤64),
`description` (required; ≤1024), `license`, `compatibility` (≤500),
`metadata` (string-to-string map), `allowed-tools` (experimental,
space-separated).[^as] The reference validator rejects anything else:

```text
skills-ref validate <skill-dir>
Unexpected fields in frontmatter: argument-hint, disable-model-invocation.
Only ['allowed-tools', 'compatibility', 'description', 'license', 'metadata', 'name'] are allowed.
```

Run it without installing:
`uvx --from "git+https://github.com/agentskills/agentskills#subdirectory=skills-ref" skills-ref validate <skill-dir>`.[^probe]

Claude Code-only fields that fail this check include
`disable-model-invocation`, `user-invocable`, and `argument-hint`.[^probe]

## How Claude Code treats an Agent Plugins package

Loaded with `--plugin-dir`, a package with only a root `plugin.json` and
`skills/<name>/SKILL.md`:[^probe]

- passes `claude plugin validate`;
- loads, and its skill appears;
- ignores the root `plugin.json`: the plugin is named after its directory,
  its version shows `unknown`, and its description reads
  `Plugin from <dir>@inline`.

Adding `.claude-plugin/plugin.json` beside the root `plugin.json` gives
Claude Code its metadata back: the same package then loads under the
`.claude-plugin` name, version, and description, still with the root
`skills/` tree, and validates cleanly. One package can carry both manifests
over a single `skills/` tree.[^probe]

**Unconfirmed:** whether Claude Code reads anything from a skill's
`metadata` map, which is the spec-sanctioned place for client-specific skill
properties.

[^spec]: ap-spec, sections 4–7 and the plugin-authors pages (manifest, skills, client extensions)
[^clients]: ap-clients
[^as]: as-spec, section "Frontmatter"
[^probe]: probe
