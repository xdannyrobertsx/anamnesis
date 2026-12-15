---
type: Playbook
title: Distill a repository with the anamnesis plugin
description: Install the anamnesis plugin and run /anamnesis:begin to turn a repository's knowledge into a docs/ bundle.
tags: [plugin, claude-code, docs]
sources:
  - id: repo
    resource: .claude-plugin/plugin.json
    title: anamnesis plugin manifest (this repository)
    last_modified: 2026-10-02T00:00:00Z
  - id: cc-manifest
    resource: https://code.claude.com/docs/en/plugins/manifest-reference
    title: Claude Code docs — Plugin manifest reference
    last_modified: 2026-10-02T00:00:00Z
  - id: cc-skills
    resource: https://code.claude.com/docs/en/skills
    title: Claude Code docs — Skills
    last_modified: 2026-10-02T00:00:00Z
  - id: cc-commands
    resource: https://code.claude.com/docs/en/commands
    title: Claude Code docs — Commands
    last_modified: 2026-10-02T00:00:00Z
  - id: install
    resource: a target repository with the plugin installed from GitHub at project scope
    title: claude plugin list and the git diff of its .claude/settings.json
    last_modified: 2026-10-05T00:00:00Z
  - id: validate
    resource: a scratch copy of this repository with a broken .claude-plugin/plugin.json
    title: claude plugin validate . (Claude Code 2.1.347)
    last_modified: 2026-12-15T00:00:00Z
  - id: cc-scopes
    resource: https://code.claude.com/docs/en/plugins
    title: Claude Code docs — Plugins overview
    last_modified: 2026-10-02T00:00:00Z
  - id: cc-plugins
    resource: https://code.claude.com/docs/en/plugins/create-marketplace
    title: Claude Code docs — Create a marketplace
    last_modified: 2026-10-02T00:00:00Z
---

# Distill a repository with the anamnesis plugin

`anamnesis` is a Claude Code plugin that turns what a repository knows into a
`docs/` bundle in the format this repository's own `docs/` uses, plus agent
entry points that point into it.

This repository is the plugin. Its root is the plugin root:
`.claude-plugin/plugin.json` names the plugin and lists its components, which
live in this repository's own `.claude/`. The same `.claude-plugin/` holds
`marketplace.json`, which lists the plugin with `source: "./"`.

## What it contains

| Component | File | Name when installed | Does |
|---|---|---|---|
| Skill | `.claude/skills/begin/` | `/anamnesis:begin [repo-path]` | The entry point. Audit, propose, ask, write, verify. Runs only when typed. |
| Skill | `.claude/skills/documentation-writing/` | `anamnesis:documentation-writing` | The `docs/` format contract. Claude loads it whenever it edits `docs/`; hidden from the `/` menu. |
| Agent | `.claude/agents/doc-auditor.md` | `anamnesis:doc-auditor` | Read-only. Audits one slice of a repo and returns a claim ledger. `begin` spawns one per area in larger repos. |
| Script | `.claude/skills/documentation-writing/scripts/check_bundle.py` | — | Checks a bundle: frontmatter, reserved files, wikilinks, broken links, orphans. |

## Two names for each component

- **Installed as a plugin** (any other repository), components carry the
  `anamnesis:` prefix: `/anamnesis:begin`.[^skills]
- **In this repository**, the same files load as ordinary project skills and
  agents, without the prefix: `/begin`.

Because the bare name is live here, a component's name must not match a
Claude Code built-in command. The skills docs define what happens when a
project skill shares a name with a bundled skill (the project skill
wins),[^skills] but not with a built-in command such as `/init`. `begin`
matches nothing in the commands reference.[^commands]

The skill files are written to work under both names: they refer to each
other by bare name, and to the bundle check by
`${CLAUDE_SKILL_DIR}/../documentation-writing/…`, not
`${CLAUDE_PLUGIN_ROOT}`, which only plugin skills receive.[^skills]

## Get it

- **For one session:** `claude --plugin-dir <path-to-anamnesis>`[^cc]
- **Installed:** add this repository as a marketplace from GitHub, then
  install the plugin by name:[^install]

  ```bash
  claude plugin marketplace add xdannyrobertsx/anamnesis
  claude plugin install anamnesis@anamnesis
  ```

  Pick the scope deliberately. **Project** scope writes
  `"enabledPlugins": {"anamnesis@anamnesis": true}` into the target
  repository's committed `.claude/settings.json`: commit that change on its
  own, before running `/anamnesis:begin`, so the docs diff holds only the
  docs.[^install] Everyone who pulls it sees the plugin enabled for that
  repository, and each still installs it on their own machine.[^scopes]
  **User** scope enables it for you in every project on your machine.[^scopes]

  **Unconfirmed:** adding the marketplace from a local path. The Claude Code
  docs describe it;[^cc] it hasn't been run against this marketplace.

## Run it

From the target repository, run `/anamnesis:begin` (or pass a path). The
workflow stops after proposing the docs layout and asking its questions, and
writes nothing until you answer. Answers that set provenance — when a check
was made, whether a claim was tested or assumed — are the ones it can't do
without. It never commits; review the changes yourself.

## Change it

1. Edit the component files under `.claude/`. A new skill or agent ships only
   once it is listed in `.claude-plugin/plugin.json`: `agents` replaces the
   default `agents/` scan, and `skills` adds to the default `skills/`
   scan.[^manifest]
2. Keep the repository root free of the default component locations —
   `skills/`, `agents/`, `commands/`, `hooks/hooks.json`, `.mcp.json`. Because
   the root is the plugin root, anything placed there ships with the
   plugin.[^manifest]
3. Validate both manifests:[^repo]

   ```bash
   claude plugin validate --strict .claude-plugin/plugin.json
   claude plugin validate .
   ```

   `claude plugin validate .` reports errors in `plugin.json` as well as in
   `marketplace.json`.[^validate]
4. Check what loads as a plugin from outside this repository, so the project
   copies don't mask it:
   `cd /tmp && claude --plugin-dir <path-to-anamnesis> plugin details anamnesis`.
   **Trap:** `plugin details` reports `Agents (0)` for agents listed in the
   manifest's `agents` key, though they load; it counts only the default
   `agents/` folder. To see the agent, ask a session started with
   `--plugin-dir` which subagent types it has.[^repo]
5. Bump `version` in `.claude-plugin/plugin.json` when a change should reach
   installed copies.[^cc]

[^repo]: repo, checked with `claude plugin validate`, `claude plugin details`, and a `claude -p --plugin-dir` session listing its agents (Claude Code 2.1.288)
[^validate]: validate; with a non-string `version` and a missing skill path in `plugin.json`, `claude plugin validate .` failed and listed both errors
[^manifest]: cc-manifest, sections "Fields", "Path rules", and "How each key combines with its default location"
[^skills]: cc-skills, sections "Resolve skills that share a name" and "Available string substitutions"
[^commands]: cc-commands, the command table: `/init` is listed without the **Skill** marker; no `/begin`
[^install]: install; `claude plugin list` showed `anamnesis@anamnesis`, Scope: project, enabled
[^scopes]: cc-scopes, section "Understand install scopes"
[^cc]: cc-plugins, sections "Create a marketplace" and "Test an edit to a plugin"; `--plugin-dir` from the "Create a plugin" page
