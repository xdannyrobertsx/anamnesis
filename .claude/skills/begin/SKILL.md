---
name: begin
description: >-
  Distill a repository's knowledge into a docs/ bundle (OKF format) with agent
  entry points that point into it. Audits what the repo claims against what
  it shows, asks the user what only a person can settle, then writes.
argument-hint: "[repo-path]"
disable-model-invocation: true
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/../documentation-writing/scripts/check_bundle.py *)
---

# Distill a repository into docs/

Target repository: `$ARGUMENTS` (if empty, the current working directory).

You turn what a repository knows — scattered across its README, comments,
config, scripts, and old docs — into a `docs/` bundle that a stranger or a
fresh agent can find things in. The format contract is the
`documentation-writing` skill that ships beside this one
(`anamnesis:documentation-writing` when installed as a plugin): load it
before you write anything.

The workflow has a hard stop in the middle. Phases 1 and 2 can run without
the user; phase 3 needs them; nothing is written to the repository before
they answer. A run that fills in what only a person knows is worse than no
run at all, because its guesses will be trusted.

## Phase 0 — Orient

1. Confirm the target exists and list what is in it. Note whether it is a git
   repository and which branch it is on. If it is a git repository on its
   default branch, propose a branch for the work in phase 3; don't create one
   unasked.
2. Read what is already written before reasoning about anything: `README*`,
   any existing `docs/`, `CLAUDE.md`, `AGENTS.md`, `.cursor/rules/`, and
   notes directories. An existing `docs/` bundle is extended, not replaced.
3. Separate locally written content from vendored or generated content
   (dependency trees, downloaded skills or plugins, build output). Audit only
   the first unless the user says otherwise, and say what you skipped.
   Describe skipped content by what identifies it — a directory, a marker
   file, a file count — never by values you didn't read. Reading one marker
   file doesn't tell you what the other twenty say.

Do not run anything that reaches an external system (cloud APIs, deploys,
network calls, logins) during the audit. If a check needs one, it becomes a
question in phase 3, offered as "I can run X if you want this verified."

## Phase 1 — Audit

Build a claim ledger: every claim the repo's prose makes and every fact its
code shows, each marked `confirmed`, `contradicted`, `code-only`,
`needs-person`, or `stale-risk`, with evidence cited as `path · symbol`.

- **Small repo** (a handful of locally written files): audit it yourself.
- **Larger repo**: split it into areas and spawn one `doc-auditor` subagent
  per area (`anamnesis:doc-auditor` when installed as a plugin), all in a
  single message so they run in parallel. Give each one its slice, the
  repository root, and anything it must skip. Merge their ledgers and
  deduplicate the questions.

Keep the ledger in your scratchpad, not in the repository.

## Phase 2 — Propose the shape

From the ledger, draft the concept map: the `docs/` files you would write,
one line each with its `type` (`Reference` or `Playbook`) and description,
grouped as they would appear in `docs/index.md`. Organize by what a reader
opens a doc to learn or do, not by the old README's headings.

Also draft:

- **The entry point**: the `AGENTS.md` + one-line `CLAUDE.md` pair from
  [references/entry-points.md](references/entry-points.md), or the reason the
  repo doesn't need one. It says how an agent should work in the repo and
  links into `docs/`; it restates nothing.
- **The README**: a short landing page — what this is, and a link to
  `docs/index.md`. Every fact it holds moves into `docs/`.

## Phase 3 — Ask, then stop

Present, in one message:

1. The concept map, entry point, and README plan from phase 2.
2. Every `contradicted` item, with both sides.
3. The `needs-person` questions, batched, sharp, and answerable in a line:
   intent, audience, when a check was last made and by whom, whether a claim
   was tested or assumed, what an agent may and may not do in this repo.
   Split them in two:
   - **Blocking** — the answer changes what gets written: the concept map,
     the entry point's rules, a claim's provenance. Lead with these, most
     consequential first, and keep the list to what truly blocks.
   - **Optional** — the answer only upgrades a claim from `Unconfirmed`.
     Say that leaving them unanswered is fine.
   Decisions you have already made (such as leaving a file out of the docs)
   are statements in the plan, not questions.
4. Any checks you could run yourself if the user permits them.

Then **stop and wait**. Do not write to the repository in this turn. If the
user can't answer now, ask where the ledger should be kept until they can;
don't choose a place in their repository yourself.

## Phase 4 — Write

After the user answers:

1. Load the `documentation-writing` skill and follow it exactly.
2. Write `docs/index.md` (with `okf_version: "0.2"`), each concept file, and
   area `index.md` files as the approved map says.
3. Provenance: a `last_modified` date only for facts checked on that date —
   by you in this session, or by the user, who told you when. Anything still
   unanswered is written as `**Unconfirmed:**` with what would confirm it.
   Never drop an unanswered claim silently, and never upgrade it to fact.
4. Write the entry point and slim the README as approved. Delete superseded
   docs the user approved removing; don't annotate them.
5. Don't commit. Leave the changes for the user to review.

## Phase 5 — Verify

1. Run the bundle check and fix every error:
   `python3 ${CLAUDE_SKILL_DIR}/../documentation-writing/scripts/check_bundle.py <repo>/docs`
2. Cold read: spawn a `general-purpose` subagent with no context from this
   conversation. Give it only the repository path and one realistic task a
   newcomer would have (for example, "get set up and confirm access"). Tell it
   to use only `README.md`, the entry point, and `docs/`, and to report every
   point where it had to guess, got lost, or found two docs disagreeing.
   Fix what it finds; whatever needs the user goes in the final report.

## Report

End with: the files written or changed, the check result, what the cold read
found and what you fixed, every claim left `Unconfirmed`, and anything the
user still has to decide. Keep it short; the docs are the deliverable.
