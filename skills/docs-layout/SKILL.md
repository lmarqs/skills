---
name: docs-layout
description: Teaches where a fact goes in docs/ and why. Writes the map, docs/README.md, with the team, then writes and reviews pages by it. Use it to record a decision, describe a feature, interface, standard, telemetry, runbook, architecture or tenets, add a glossary term, place a fact, review docs/, find pages to join, split or move, or adopt an existing docs tree.
---

# docs-layout

Each fact reads best on one page, its owner; other pages link it. The map, `docs/README.md`, says which kinds of page
this repository keeps and what a good page of each achieves.

## Three rules

**The map is this repository's, and where it and this skill differ, the map wins.** The references' examples come from
a made-up project, `acme`.

**A page never holds a placeholder or a guess.** Ask the person for what the sources do not give. A purpose, number or
reason that neither states, however likely it looks, is left out and reported as an open question.

**An existing page is edited for its facts.** Fix what is wrong, missing or stated twice. Change its shape only when it
fails a reader, and say how.

## Invoked with arguments

| Arguments | Do |
| --- | --- |
| `map` | [Write the map](#map), or add or remove a kind on it |
| `<kind> [title]` | [Write a page](#write-a-page) of that kind |
| `term <term>` | Add the entry to `docs/glossary.md`, in its form or as [references/glossary.md](references/glossary.md) shows, and replace its rejected synonyms where they name this concept |
| `review` | [Review](#review) the pages, or those under a path, and report |
| `review --fix` | Review, then fix what the person agrees to |
| `review tree` | Find pages to join, split or move, by [references/tree.md](references/tree.md) |
| `adopt` | Follow [references/adopt.md](references/adopt.md) |
| None | Pick what the request fits; with no map, start with `map` |

## Map

When there is no map, or it names no kind, ask the person what the repository holds that its code and history do
not show, and what went wrong for want of it, as a decision argued again or a procedure found by trial. Pick the kinds
those facts need: [adr](references/adr.md), [features](references/features.md), [api](references/api.md),
[standards](references/standards.md), [observability](references/observability.md), [runbooks](references/runbooks.md),
[architecture](references/architecture.md), [philosophy](references/philosophy.md). Write the map by
[references/map.md](references/map.md).

## Write a page

1. Search `docs/` for the subject, by its term and synonyms. When a page owns it, edit that page; for a paragraph or
   two, check its facts, edit, and go to step 7.
2. Place a new page by the map and [references/map.md](references/map.md), by the question its facts answer and never by
   their subject. When **no kind fits**, say so and offer: outside `docs/`, a kind the team declares, or nowhere.
3. Gather three inputs, kept apart:
   - **Intent**, first, from the person and the issue: what the subject is for, to whoever uses it; what went wrong
     without it, its cost and what was tried; what was chosen and why; what would surprise a reader.
   - **Facts**, a list read from the code, contract and history: for a feature, its entry points, what each returns,
     side effects, names visible from outside and limits; for another kind, what its reference asks for.
   - **The map**, the kind's reference, and the glossary by [references/glossary.md](references/glossary.md).
4. Write the body from the inputs with the code closed, or its names and order end up in the page. With subagents, one
   reads the code and returns the list, and another, given only the inputs, writes; without them, finish the list
   first. Take the shape from the kind's pages, else the map and the reference. Write the front matter last.
5. When the kind keeps a directory, list the page in its guide, `docs/<kind>/README.md`, created with the first page.
   Link a new guide, one-page kind or glossary from the map, and replace other pages' copies of its facts with links.
6. Have a new page, or one whose opening or structure changed, [reviewed](#review) by a reader who did not write it,
   given only the page and the map: a subagent, else the person. The writer fixes only the sentences it names.
7. Report the files written and the open questions.

## Review

Compare each page with the map, and report where it differs from these signs:

- It sits in a declared kind, or is the glossary, and is reached from the map; its links resolve.
- It achieves, opening included, what the map describes for its kind, or the kind's reference where the map is silent,
  and no part had to be invented to fit.
- A feature page's prose could have been written without opening the code, and its entry points are listed once.
- Each fact is stated on its owner, in the glossary's terms.
- Its front matter tells a reader from a listing whether to open it, and the body bears it out.
- Each reason tells what happened first; no placeholder or guess stands in for a fact.
- Its shape did not change in a commit that changed no fact.

Give each difference with its sign and the step that closes it. A shape that serves its
readers is no difference.
