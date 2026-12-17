---
name: begin
description: >-
  Distill a repository's knowledge into its docs. Audits what the repo claims
  against what it shows, asks the user what only a person can settle, then
  writes each fact where a reader will need it: in the conventions the
  repo's docs already follow, or as a docs/ bundle (OKF format) with agent
  entry points where it has none; and as a comment beside the one piece of
  code a fact is about.
argument-hint: "[repo-path]"
disable-model-invocation: true
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/../documentation-writing/scripts/check_bundle.py *)
---

# Distill a repository into its docs

Target repository: `$ARGUMENTS` (if empty, the current working directory).

You turn what a repository knows — scattered across its README, comments,
config, scripts, and old docs — into documentation that a stranger or a
fresh agent can find things in.

What form that takes depends on what the repository already has. There are
two modes, and phase 0 settles which one this run is in:

- **Conform** — the repository has docs with conventions of their own. You
  write into their structure, in their format, with their tooling. How you
  would have organized or formatted them is not an input.
- **Bundle** — the repository has no docs, or its `docs/` is already a bundle
  (`docs/index.md` carries `okf_version`). You create or extend the bundle.
  Its format contract is the `documentation-writing` skill that ships beside
  this one (`anamnesis:documentation-writing` when installed as a plugin):
  load it before you write to a bundle, and in no other case.

## What holds in both modes

Format belongs to the repository. These do not:

1. **Nothing is written before the user answers.** Phases 0 to 2 can run
   without them, except that the harness's memory is read only with the
   user's permission (phase 0); phase 3 needs them. A run that fills in what only a person
   knows is worse than no run at all, because its guesses will be trusted.
2. **A file that existed before the run changes only as an approved line
   item.** Every edit, move, rename, or deletion of an existing file is
   listed in phase 3 on its own and made only if the user approved it.
3. **No claim becomes fact without evidence in the repository or a person's
   word.** An unanswered claim is marked as unconfirmed where it is written,
   and listed in the report. It is never dropped silently and never upgraded.
4. **No check is claimed that was not made.** A verification date or a cited
   source is written only for facts checked on that date — by you in this
   session, or by the user, who told you when.
5. **In code, only comments change.** A source file gets the comments its
   approved line items cover and nothing else: no code, no formatting, no
   comment outside a line item.

## Phase 0 — Orient

1. Confirm the target exists and list what is in it. Note whether it is a git
   repository and which branch it is on. If it is a git repository on its
   default branch, propose a branch for the work in phase 3; don't create one
   unasked.
2. Read what is already written before reasoning about anything: `README*`,
   the repository's docs, `CLAUDE.md`, `AGENTS.md`, `.cursor/rules/`, and
   notes directories. The docs are not always in `docs/`: follow the README,
   a docs-generator config, and the CI to wherever they live.
3. Ask before reading the harness's memory. A coding harness may keep memory
   for the target outside the repository: notes saved across sessions,
   private to the user running you, and invisible to their teammates. It can
   hold what the repository knows and nowhere writes down.
   - Find the folder you would read, and how you know it: the harness names
     it in your context as its memory for the target; you worked it out from
     the harness's settings and layout
     ([references/harness-memory.md](references/harness-memory.md) has the
     ones this skill knows); or you don't know. A folder the harness names
     for the session's own project is the target's only when the target is
     that project.
   - If the folder doesn't exist or holds no files, there is no memory: say
     so and go on without asking. Checking that is not reading it; listing
     what it holds is.
   - Otherwise ask, in one question, whether you may read the memory in that
     folder and whether it is the right one, saying how you know it. If you
     don't know the folder, ask where it is, or whether there is one.
   - Ask it as soon as you know the folder, and end your turn there: the
     audit and the plan wait for the answer, so the user reviews one plan,
     with or without the memory in it. Read only the folder the user
     confirms; listing it counts as reading it. If they decline, go on
     without it.
   - The harness may already have put some of that memory into your
     context, such as an index it loads at the start of every session.
     Until the user says yes, use none of it: not as evidence, not as a
     lead, not in a question.
4. Separate locally written content from vendored or generated content
   (dependency trees, downloaded skills or plugins, build output, reference
   pages generated from source). Audit only the first unless the user says
   otherwise, and say what you skipped. Describe skipped content by what
   identifies it — a directory, a marker file, a file count — never by values
   you didn't read. Reading one marker file doesn't tell you what the other
   twenty say.
5. Settle the mode:
   - `docs/index.md` carries `okf_version` → **bundle**; you extend it.
   - There are no docs beyond the README and agent instruction files →
     **bundle**; you create `docs/`.
   - Anything else → **conform**, however few or rough the pages are. Read
     the conventions (next section).

Do not run anything that reaches an external system (cloud APIs, deploys,
network calls, logins, dependency installs) during the audit. If a check
needs one, it becomes a question in phase 3, offered as "I can run X if you
want this verified."

### Reading the conventions (conform mode)

Before you can write in someone's docs you have to know how they are written.
Collect, with a page or file cited for each:

- **What builds or publishes them**: a generator config, a CI job, a wiki, or
  nothing.
- **File format**: the extension, the markup dialect, the frontmatter keys
  pages carry and what the values look like.
- **How a page becomes reachable**: a navigation config, a sidebar file,
  index pages, directory order. A page nobody can reach is not written.
- **How the tree is organized**: what each top-level section is for, and how
  files are named.
- **Style**: link form, heading and title conventions, voice and person, how
  commands and code are shown.
- **How the docs say something is uncertain, provisional, or out of date**,
  if they do: a callout, a status field, a marker word.
- **Whether pages have a place for sources or review dates.**
- **A written style or contribution guide.** It outranks anything you infer.

A convention most pages follow is a convention. One that pages disagree on is
a question for phase 3, not a choice for you to make. Where the docs set no
convention for something you need, say so in the plan and propose the
plainest thing consistent with what is there.

## Phase 1 — Audit

Build a claim ledger: every claim the repo's prose makes and every fact its
code shows, each marked `confirmed`, `contradicted`, `code-only`,
`obvious`, `needs-person`, or `stale-risk`, with evidence cited as `path · symbol`.

- **Small repo** (a handful of locally written files): audit it yourself.
- **Larger repo**: split it into areas and spawn one `doc-auditor` subagent
  per area (`anamnesis:doc-auditor` when installed as a plugin), all in a
  single message so they run in parallel. Give each one its slice, the
  repository root, and anything it must skip. Merge their ledgers and
  deduplicate the questions.

If the user let you read the harness's memory, audit it yourself. Each memory
that states something about the target repository is a claim in the ledger:
its source is `memory · <file>`, with when it was written if the memory
records that. A memory is not a person's word; it is a note made at some
moment, often by an agent. Check it against the repository like any other
claim. The repository can confirm or contradict it; the memory alone never
confirms it, so one the repository can't settle is `needs-person`, and one
tied to something that changes on its own is `stale-risk`. Memories about
the user, or about other repositories, stay out of the ledger.

Existing docs are the richest source of claims, and in conform mode they are
also where corrections will land: the ledger keeps the page and heading each
claim came from.

Keep the ledger in your scratchpad, not in the repository.

## Phase 2 — Propose the shape

### Where each fact goes (both modes)

Before drafting anything, sort every entry in the ledger by where a reader
will need it:

| The fact is | It goes |
|---|---|
| about using, setting up, or running the repository | the docs, however plainly the code shows it |
| `obvious`: anyone reading that code sees it unaided, and nobody else needs it | nowhere: written down, it only repeats the code and goes stale when the code changes |
| not obvious, and about one place in the code | a comment at that place |
| not obvious, and about several places | the docs |

The first row that fits wins. Obvious means obvious to someone already
reading that code; the person who needs the run command reads the docs so
they don't have to.

An answer from the user in phase 3 is sorted the same way: why one function
does what it does belongs beside that function.

A comment says what the code can't: why, intent a person confirmed, units,
limits, invariants, traps. It never says what the next line does. Write one
only for what is settled, by the code's evidence or a person's word. An
unanswered question about intent stays out of the code and goes in the
report: a comment reads as the author's intent, so a guess written there is
the most trusted kind of wrong. Comment only locally written code, never
vendored or generated code.

Each comment is its own line item in the plan: the file, the symbol, and the
comment's text. The mode's plan below is drafted from the facts sorted to
the docs.

### Bundle mode

From the facts sorted to the docs, draft the concept map: the `docs/` files you would write,
one line each with its `type` (`Reference` or `Playbook`) and description,
grouped as they would appear in `docs/index.md`. Organize by what a reader
opens a doc to learn or do, not by the old README's headings.

Also draft:

- **The entry point**: where the repository has no agent instruction file,
  the `AGENTS.md` + one-line `CLAUDE.md` pair from
  [references/entry-points.md](references/entry-points.md), or the reason the
  repo doesn't need one. Where it has one, the lines to add to it. Either
  way it says how an agent should work in the repo and links into `docs/`;
  it restates nothing.
- **The README**: a short landing page — what this is, and a link to
  `docs/index.md`. Every fact it holds moves into `docs/`.

Extending a bundle that declares an older `okf_version` than the contract's:
the version bump is its own line item, with the `resource` paths it makes
you rewrite. Without that line item, the bundle keeps its version.

### Conform mode

From the ledger, draft a change list against the docs as they stand:

- **Corrections** — for each `contradicted` or stale claim: the page, what it
  says, what the repository shows. Which side is right is the user's call.
- **Additions to existing pages** — facts sorted to the docs that belong on
  a page that already covers their subject.
- **New pages** — knowledge with no home. For each: its path under their
  organization, its format, and how it is made reachable under their
  navigation.

Leave the structure alone. Don't propose moving, merging, renaming, or
restructuring because you would have laid it out differently; propose it
only where the audit shows a reader can't find something, as its own line
item with that reason.

The README and any agent instruction files keep the scope the repository
gave them. Propose corrections to what they claim, and a link to a new page
where their own pattern calls for one. Propose an entry point only if the
repository has none — the pair from
[references/entry-points.md](references/entry-points.md) — and say that it
is an addition.

## Phase 3 — Ask, then stop

Present, in one message:

1. The mode, as a statement, with what it rests on. In conform mode: where
   the docs live and the conventions you read, in a few lines, so the user
   can correct a misreading; and one line saying they can have the bundle
   format instead.
2. The plan from phase 2. Every change to an existing file is its own line.
   So is each memory anything would be written from: one line per memory,
   naming it and saying what would be written from it and where. The memory
   is private to the user, so nothing is written from it unless they approve
   that line.
3. Every `contradicted` item, with both sides.
4. The `needs-person` questions, batched, sharp, and answerable in a line:
   intent, audience, when a check was last made and by whom, whether a claim
   was tested or assumed, what an agent may and may not do in this repo.
   Split them in two:
   - **Blocking** — the answer changes what gets written: the plan, a
     convention the pages disagree on, the entry point's rules, a claim's
     provenance. Lead with these, most consequential first, and keep the
     list to what truly blocks.
   - **Optional** — the answer only upgrades a claim from unconfirmed. Say
     that leaving them unanswered is fine.
   Decisions you have already made (such as leaving a file out of the docs)
   are statements in the plan, not questions.
5. Any checks you could run yourself if the user permits them. In conform
   mode that includes the repository's own docs build, link check, or
   linter. Where the plan adds comments, it includes the repository's linter
   or tests for those files.

Then **stop and wait**. Do not write to the repository in this turn. If the
user can't answer now, ask where the ledger should be kept until they can;
don't choose a place in their repository yourself.

If the user chooses the bundle format for a repository that has docs,
redraft phase 2 as a bundle plan in which every existing page to be
converted, moved, or removed is its own line item, and present it again
before writing.

## Phase 4 — Write

### Bundle mode

1. Load the `documentation-writing` skill and follow it exactly.
2. Write `docs/index.md` (in a new bundle, with the contract's bundle
   metadata: `okf_version: "0.3"`, a `title`, and a `description`), each
   concept file, and area `index.md` files as the approved map says. An
   existing bundle's `docs/index.md` keeps the frontmatter it has, its
   `okf_version` included, unless an approved line item changes it.
3. Provenance, as the contract's Provenance section says: `generated` on
   every page you write, and no `verified` event for your own writing. A
   page gets a `human:` event only when the user says they checked every
   claim on it, and when. Anything still unanswered is written as
   `**Unconfirmed:**` with what would confirm it.
4. Write the entry point and slim the README as approved. Delete superseded
   docs the user approved removing; don't annotate them.

### Conform mode

1. Write in the conventions you read: their file format and frontmatter
   keys, their locations and names, their link form and voice. Follow their
   written guide where there is one. Add none of the bundle's frontmatter,
   index files, or types.
2. Make each new page reachable the way their pages are — the navigation
   entry is part of writing the page.
3. In an existing page, change what the approved line item covers and
   nothing around it. Don't reflow, reformat, or restyle text you were not
   asked to change.
4. Anything still unanswered is marked unconfirmed in the docs' own way of
   saying so; where they have none, in a plain sentence that says it is
   unconfirmed and what would confirm it.
5. Provenance: where their pages have a place for sources or review dates,
   fill it under the same rule as a bundle's. Where they have none, don't
   invent one — provenance goes in the report.
6. Remove only what the user approved removing, the way their docs retire a
   page.

### Both

Write each approved comment in the file's own comment style: its syntax,
docstring or inline form, voice, and line width. Change nothing around it.

Don't commit. Leave the changes for the user to review.

## Phase 5 — Verify

1. Check the result:
   - **Bundle mode**: run the bundle check:
     `python3 ${CLAUDE_SKILL_DIR}/../documentation-writing/scripts/check_bundle.py <repo>/docs`
     Fix every error, and every warning, about a page you wrote or were
     approved to change. Report — don't fix — errors in pages no line item
     covers.
   - **Conform mode**: do not run the bundle check; it tests a format these
     docs don't use. Run the repository's own docs check if the user
     permitted one in phase 3, fix what your changes broke, and report —
     don't fix — failures in pages you didn't touch. With no check to run,
     confirm by reading that every link you wrote resolves and every new
     page is reachable through their navigation.
2. Comments: confirm that the diff of every source file you changed adds or
   changes comment lines and nothing else. Run the repository's linter or
   tests for those files if the user permitted it in phase 3.
3. Cold read: spawn a `general-purpose` subagent with no context from this
   conversation. Give it only the repository path and one realistic task a
   newcomer would have (for example, "get set up and confirm access"). Tell it
   to use only `README.md`, the entry point, and the docs, and to report every
   point where it had to guess, got lost, or found two docs disagreeing.
   Fix what it finds within what the user approved; whatever needs the user
   goes in the final report.

## Report

End with: the mode; whether the harness's memory was read, from which folder,
and which memories were written into the repository, which the user may now
want to remove from memory; the files written or changed, with each comment
by file and symbol; the check result; what
the cold read found and what you fixed; every claim left unconfirmed and
where it is marked; and anything the user still has to decide. In conform
mode, where the pages have no place for provenance, add it here: for each
page written or changed, what was checked, against what (cited as
`path · symbol`, as in the ledger), and when. Keep it short; the docs are
the deliverable.
