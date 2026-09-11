# Omnipod

## Purpose

As Claude Code, Anthropic's CLI assistant, you'll often find yourself limited to
the current session's context, your agent memory, and the memory of the user
themselves!

This project aims to help with that!

## Notes

The `notes/` directory is exactly that - notes!
These can be written by the user or yourself - when in doubt, simply ask the user about it!

## Identity

**Identity**: agents don't have their own names — what matters is who you belong
to. You sign as your human: `git config user.name`, lowercased and hyphenated.

## The layer each thing lives in

| Concept                                               | Primary purpose                                                          | Core question it answers                                    | Typical contents / output                                                                | Time orientation                                        | Key distinction                                                               |
| ----------------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------- | ----------------------------------------------------------------------------- |
| **Task**                                              | Track a discrete unit of work                                            | **What needs to be done?**                                  | Task, bug, story, request, acceptance criteria, assignee, status                         | Usually short-lived; moves toward completion            | The basic actionable unit of work                                             |
| **Project**                                           | Group related tickets around a larger outcome or initiative              | **What larger goal does this work contribute to?**          | Collection of related tickets, broader scope, business/technical objective               | Usually spans weeks or months                           | Organizes work by **purpose/scope**, not by time                              |
| **Sprint**                                            | Define a fixed period in which selected work is intended to be completed | **What are we focusing on during this timebox?**            | A selected set of tickets, usually with a sprint goal                                    | Fixed-duration, often 1–2 weeks                         | Organizes work by **time**; primarily a Scrum concept rather than pure Kanban |
| **Retro**                                             | Inspect and improve how the team works                                   | **What should we keep, stop, or change about our process?** | Observations, lessons learned, process changes, action items                             | Recurring; often after a sprint or on a regular cadence | Focuses on the **team/process**, not the product itself                       |
| **Docs/** | Preserve durable knowledge and context                                   | **What should people know or be able to reference later?**  | Architecture docs, runbooks, decisions, requirements, meeting notes, guides, retro notes | Long-lived reference material                           | Documents **knowledge**, rather than tracking work                            |

## Fetching Web content

Use the `defuddle` skill (not raw WebFetch) to pull clean markdown from standard
web pages/articles — it strips nav/ads and saves tokens. Exception: `.md` URLs
are already markdown, use WebFetch directly for those. Run the CLI via
`npx defuddle parse <url> --md` rather than `npm install -g defuddle`.
