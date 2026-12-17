---
type: Playbook
title: Distill a repository with the anamnesis plugin
description: Install the anamnesis plugin and run /anamnesis:begin to distill a repository's knowledge into its docs.
tags: [plugin, claude-code, docs]
generated: { by: anamnesis/0.4.0, at: "2026-12-17T21:51:01Z" }
sources:
  - id: repo
    resource: ../.claude-plugin/plugin.json
    title: anamnesis plugin manifest (this repository)
  - id: cc-manifest
    resource: https://code.claude.com/docs/en/plugins/manifest-reference
    title: Claude Code docs — Plugin manifest reference
  - id: cc-skills
    resource: https://code.claude.com/docs/en/skills
    title: Claude Code docs — Skills
  - id: cc-commands
    resource: https://code.claude.com/docs/en/commands
    title: Claude Code docs — Commands
  - id: install
    resource: a target repository with the plugin installed from GitHub at project scope
    title: claude plugin list and the git diff of its .claude/settings.json
  - id: skills
    resource: ../.claude/skills/begin/SKILL.md · modes, "What holds in both modes", "Where each fact goes"; ../.claude/skills/documentation-writing/SKILL.md · "When this applies"; ../.claude/skills/documentation-writing/scripts/check_bundle.py · main
    title: the plugin's skill files and bundle checker (this repository)
  - id: conform-run
    resource: a scratch repository with MkDocs-style docs (four pages, a nav config, a written contribution guide), taken through begin by an agent given the skill file, not through the installed plugin
    title: one conform-mode run, phases 0 to 5, with no docs build permitted
  - id: validate
    resource: a scratch copy of this repository with a broken .claude-plugin/plugin.json
    title: claude plugin validate . (Claude Code 2.1.347)
  - id: cc-scopes
    resource: https://code.claude.com/docs/en/plugins
    title: Claude Code docs — Plugins overview
  - id: cc-plugins
    resource: https://code.claude.com/docs/en/plugins/create-marketplace
    title: Claude Code docs — Create a marketplace
  - id: harness-memory
    resource: ../.claude/skills/begin/references/harness-memory.md
    title: where harnesses keep memory for a repository (this repository)
  - id: memory-run
    resource: a scratch repository (a word-count script, a test, a fixture generator) whose memory folder, set by autoMemoryDirectory in its .claude/settings.local.json, held two memories about it, one about the user, and one about another repository; begin loaded with --plugin-dir, once in a session started in a second repository with the target added by --add-dir, and once in a session started in the target; and a second scratch repository with nothing in its memory folder
    title: three bundle-mode runs of begin (Claude Code 2.1.352), one through phase 5; that one began before phase 0 said to end the turn at the memory question and to use no memory already in context
---

# Distill a repository with the anamnesis plugin

`anamnesis` is a Claude Code plugin that distills what a repository knows
into its docs. It audits what the repository claims against what it shows,
asks what only a person can settle, then writes.

This repository is the plugin. Its root is the plugin root:
`.claude-plugin/plugin.json` names the plugin and lists its components, which
live in this repository's own `.claude/`. The same `.claude-plugin/` holds
`marketplace.json`, which lists the plugin with `source: "./"`.

## What it contains

| Component | File | Name when installed | Does |
|---|---|---|---|
| Skill | `.claude/skills/begin/` | `/anamnesis:begin [repo-path]` | The entry point. Orient, audit, propose, ask, write, verify. Runs only when typed. |
| Skill | `.claude/skills/documentation-writing/` | `anamnesis:documentation-writing` | The bundle format contract. Claude loads it when it edits a `docs/` bundle; hidden from the `/` menu. |
| Agent | `.claude/agents/doc-auditor.md` | `anamnesis:doc-auditor` | Read-only. Audits one slice of a repo and returns a claim ledger. `begin` spawns one per area in larger repos. |
| Script | `.claude/skills/documentation-writing/scripts/check_bundle.py` | — | Checks a bundle: frontmatter, reserved files, wikilinks, broken links and redirects, footnote labels against `sources` ids, orphans. Refuses a directory that isn't one. |

## What it writes

`/anamnesis:begin` settles one of two modes before it audits anything:[^skills]

| The repository has | Mode | It writes |
|---|---|---|
| docs with conventions of their own | conform | into those docs, in their structure, file format, navigation, and style |
| a `docs/` whose `index.md` carries `okf_version` | bundle | more of that bundle |
| no docs beyond a README and agent instruction files | bundle | a new `docs/` bundle, an agent entry point, and a slimmed README |

A bundle is the format this repository's own `docs/` uses; its contract is
the `documentation-writing` skill. Conform mode applies none of that
contract, and the plan it presents tells the user they can have the bundle
format instead.

Five rules hold in both modes:[^skills]

1. Nothing is written before the user answers the plan and its questions.
2. A file that existed before the run changes only as a line item the user
   approved.
3. No claim is written as fact without evidence in the repository or a
   person's word. An unanswered claim is marked unconfirmed where it is
   written.
4. No verification date or source is claimed for a check that was not made.
5. In a source file, only comments change, and only those a line item
   covers.

In both modes, every fact the audit finds is sorted by where a reader will
need it before anything is drafted:[^skills]

| The fact is | It goes |
|---|---|
| about using, setting up, or running the repository | the docs, however plainly the code shows it |
| obvious to anyone reading the code, and needed by nobody else | nowhere |
| not obvious, and about one place in the code | a comment there, in the file's own style |
| not obvious, and about several places | the docs |

The first row that fits wins.

A comment holds only what is settled by the code or by a person. An
unanswered question about intent goes in the report, not into the
code.[^skills]

Where a repository's pages have no place for sources or review dates,
provenance goes in the run's final report, not into the pages.[^skills]

One conform-mode run has been observed. It changed four existing files, each
as an approved line item; kept the pages' own frontmatter keys; marked
unanswered claims in the block the repository's contribution guide sets
aside for them; left the navigation config and the pages no line item
covered as they were; ran neither the format contract nor the bundle check;
and put provenance in its report.[^conform-run]

**Unconfirmed:** conform mode on docs with no written guide, in a format
other than markdown, or outside `docs/`, and with the repository's own docs
build as the check. A run against a repository of each kind would confirm
it.

**Unconfirmed:** the sort and the comments it proposes. No run has
exercised them; a run against a repository whose code holds a non-obvious
limit or workaround would confirm it.

**Unconfirmed:** bundle mode end to end with the skill text as it stands. A
run against a repository with no docs, and one against an existing bundle,
would confirm it.

The format contract and the bundle check keep to bundles on their own, apart
from `begin`: the `documentation-writing` skill tells its reader to stop
unless `docs/index.md` carries `okf_version`, and `check_bundle.py` exits 2
without checking anything on a directory that isn't a bundle.[^skills]

## The harness's memory

A coding harness can keep memory for a repository outside it: notes private
to the person running `begin`, which their teammates can't see. `begin`
reads it only with that person's permission:[^skills]

1. In phase 0 it names the folder it would read and how it knows it: the
   harness named it, it was worked out from the harness's settings and
   layout, or it is unknown and the user is asked. Then it stops until the
   user answers. Until they say yes, it uses none of that memory, including
   any the harness already loaded into its context.
2. A memory about the target becomes a claim in the ledger, checked against
   the repository like any other. The memory alone never confirms it.
   Memories about the user, or about other repositories, stay out.
3. Each memory anything would be written from is its own line item in the
   phase 3 plan. The report lists the memories written into the repository,
   so the user can remove them from memory.

The target need not be the session's own project. The layouts `begin` can
work a folder out from are in
[`references/harness-memory.md`](../.claude/skills/begin/references/harness-memory.md).
The one that shapes this step: Claude Code names, in a session's context,
the memory folder of the session's own project only, not of a directory
added with `--add-dir`.[^harness-memory]

Three runs have been observed: two against a repository whose memory held
two facts about it, and one against a repository with no memory.[^memory-run]

- **Started in another repository, with the target added:** `begin` found
  the folder from the target's `autoMemoryDirectory`, said Claude Code may
  not be using it, and stopped. Once allowed, it put the two repository
  memories in the ledger, left the other two out, and listed each of the two
  as its own line item. With one approved and one declined, only the
  approved one's content was written.
- **Started in the target:** it proposed the folder its context named, and
  stopped. Declined, it planned from the repository alone.
- **No memory:** the folder its context named held no files. It said so and
  went on without asking.

**Unconfirmed:** the memory step in conform mode. It sits in phases 0, 1, and
3, which both modes share, but no conform-mode run has exercised it. Also
unconfirmed: a harness other than Claude Code.

## Two names for each component

- **Installed as a plugin** (any other repository), components carry the
  `anamnesis:` prefix: `/anamnesis:begin`.[^skills]
- **In this repository**, the same files load as ordinary project skills and
  agents, without the prefix: `/begin`.

Because the bare name is live here, a component's name must not match a
Claude Code built-in command. The skills docs define what happens when a
project skill shares a name with a bundled skill (the project skill
wins),[^cc-skills] but not with a built-in command such as `/init`. `begin`
matches nothing in the commands reference.[^cc-commands]

The skill files are written to work under both names: they refer to each
other by bare name, and to the bundle check by
`${CLAUDE_SKILL_DIR}/../documentation-writing/…`, not
`${CLAUDE_PLUGIN_ROOT}`, which only plugin skills receive.[^cc-skills]

## Get it

- **For one session:** `claude --plugin-dir <path-to-anamnesis>`[^cc-plugins]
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
  repository, and each still installs it on their own machine.[^cc-scopes]
  **User** scope enables it for you in every project on your machine.[^cc-scopes]

  **Unconfirmed:** adding the marketplace from a local path. The Claude Code
  docs describe it;[^cc-plugins] it hasn't been run against this marketplace.

## Run it

From the target repository, run `/anamnesis:begin` (or pass a path). The
workflow stops after presenting its plan and asking its questions, and
writes nothing until you answer. Answers that set provenance — when a check
was made, whether a claim was tested or assumed — are the ones it can't do
without. It never commits; review the changes yourself.

## Change it

1. Edit the component files under `.claude/`. A new skill or agent ships only
   once it is listed in `.claude-plugin/plugin.json`: `agents` replaces the
   default `agents/` scan, and `skills` adds to the default `skills/`
   scan.[^cc-manifest]
2. Keep the repository root free of the default component locations —
   `skills/`, `agents/`, `commands/`, `hooks/hooks.json`, `.mcp.json`. Because
   the root is the plugin root, anything placed there ships with the
   plugin.[^cc-manifest]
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
   installed copies.[^cc-plugins]

[^repo]: repo, checked with `claude plugin validate`, `claude plugin details`, and a `claude -p --plugin-dir` session listing its agents (Claude Code 2.1.288)
[^skills]: skills; the checker's refusal was run against a directory whose `index.md` has no `okf_version`
[^conform-run]: conform-run; checked against the run's `git diff`, which showed no `type`, `sources`, or `okf_version` key in any page
[^validate]: validate; with a non-string `version` and a missing skill path in `plugin.json`, `claude plugin validate .` failed and listed both errors
[^cc-manifest]: cc-manifest, sections "Fields", "Path rules", and "How each key combines with its default location"
[^cc-skills]: cc-skills, sections "Resolve skills that share a name" and "Available string substitutions"
[^cc-commands]: cc-commands, the command table: `/init` is listed without the **Skill** marker; no `/begin`
[^install]: install; `claude plugin list` showed `anamnesis@anamnesis`, Scope: project, enabled
[^cc-scopes]: cc-scopes, section "Understand install scopes"
[^harness-memory]: harness-memory; the context of a Claude Code 2.1.352 session was asked for every memory folder it names, with and without a second repository added
[^memory-run]: memory-run; the written files were checked for the declined memory's content and passed the bundle check
[^cc-plugins]: cc-plugins, sections "Create a marketplace" and "Test an edit to a plugin"; `--plugin-dir` from the "Create a plugin" page
