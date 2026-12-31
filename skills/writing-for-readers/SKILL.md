---
name: writing-for-readers
description: >-
  Holds any text a person or agent will read to reader-centered criteria, when writing it and
  when reviewing it. Declares the reader, what they already know, their question and the scope
  before the body; opens on the context the reader lacks, then the point; connects each
  paragraph and section to the one before; closes a report or proposal on what follows for the
  reader; makes every heading promise what its body delivers; keeps each fact in one place so
  the text cannot contradict itself; resolves every pronoun and term; cuts what the reader would
  not miss; leaves out what no source states; and builds examples that carry only their point.
  Use it whenever someone writes, rewrites or reviews prose for others: a README, doc, spec,
  design doc, runbook, how-to, PR description, announcement, status report or an agent's answer.
  Triggers include "write the docs for X", "review this doc", "who is this for", or a Markdown
  file with audience frontmatter. Skills and AGENTS.md need their own criteria.
---

# Writing for readers

A writer knows what they mean, so their own text always reads as clear to them. The reader has
only the page. Text fails when it is built from the writer's knowledge: it skips what the writer
takes for granted, follows the order the writer discovered things in, and names things the way
the writer thinks of them. Pinker calls this the curse of knowledge. Agents suffer it too, and
add a failure of their own: they lose the thread of a long text and contradict what they wrote
earlier.

A text is good relative to its reader, never in itself. McNamara and colleagues gave readers
the same content at two levels of explicitness: readers new to the domain learned more from the
explicit version, and readers who knew the domain learned more from the sparse one. So the
first act of writing is to declare the reader, and that declaration decides how much the text
spells out.

## Where a text breaks

| Level | What the reader says | What went wrong |
|---|---|---|
| **Contract** | "Who is this for? What do I do with it?" | No declared reader, question or scope, so the text assumes context the reader lacks. |
| **Structure** | "I had to read all of it before any of it made sense." "These paragraphs have nothing to do with each other." | The answer is buried, the opening does not lead into the body, headings do not match their bodies, or one document answers several kinds of question. |
| **Local** | "It contradicts itself." "What does *it* refer to?" | Two sentences disagree, a reference has two antecedents, one thing has two names, or an example carries detail its point does not need. |

Fix them in that order. A wrong contract makes every later fix aim at the wrong reader.

## The reader contract

Before the body, a text states four things:

1. **Reader.** Who reads it and what they already know. "A new backend engineer who knows
   Docker and has never deployed this service."
2. **Question.** What the reader needs from it: the problem it solves or the decision it
   supports.
3. **Scope.** What the text covers, and where the rest lives when the reader would look for it
   here.
4. **Answer.** The conclusion, decision or result, stated before any support for it.

In a Markdown file whose home uses frontmatter, such as a docs tree, the frontmatter carries the
reader in `audience` and the question in `description`; a README, an issue or a message has
none, and its setting names the reader. In both, the opening, everything between the title and the first section heading,
carries the answer, then the scope line if one is needed. This reader arrives with the
question, so the answer comes at once:

```markdown
---
description: How to roll back a failed deploy of the billing service.
audience: Backend engineers on call. Know Kubernetes basics; have never touched billing.
---

# Rolling back billing

Roll back with `make rollback ENV=prod`; it restores the previous image in about two minutes.
Database migrations do not roll back with it; check them before you roll back. Incident
communication lives in the on-call handbook.
```

A reply in a conversation is a document too: the next response, with the conversation as its
contract. The reader is the person who asked and knows everything said so far; the question is
every question in their last message; the first sentence answers the first of them, and each
gets its answer in order. [`references/reader-contract.md`](references/reader-contract.md)
shows a reply before and after.

The reader decides explicitness. For a reader new to the domain, define each term at first use,
name the relation between sentences, and repeat the noun instead of a pronoun that could point
two ways. For an expert, cut everything they already know.

## Criteria

Each criterion has a test a reviewer can run on the text. These twenty are the core set;
the code in the last column is its row in
[`references/review-checklist.md`](references/review-checklist.md), which adds the remaining
criteria and the sources behind each.

| # | Criterion | Test | Code |
|---|---|---|---|
| 1 | The reader and their prior knowledge are stated. | Point to the sentence or frontmatter field that names them. In a reply or a short text, the conversation or the channel names them; the text is pitched at that reader. | C1 |
| 2 | The answer comes first. | Stop after the opening. The reader has the main point, and only the situation and the complication came before it. In an email, the subject line has it too. | C4 |
| 3 | Scope is stated, and what is out of scope where the reader would look for it here. | Point to what the text covers. For each subject this reader would expect and not find, point to the line that says where it lives. A reply states scope only when it answers less than was asked, and then says what it left out. | C3 |
| 4 | Each heading promises exactly what its body delivers. | Read the heading, then the first sentence under it. The sentence keeps the heading's promise without saying it again, and nothing in the body breaks it. | S2 |
| 5 | Headings alone summarize the text, and a text taken in at a glance has none. | Read only the headings, in order. They form a correct outline, and each has a body that adds to it. A message, an email or a report under about 250 words has paragraphs and a list in their place. A page readers come back to keeps its headings at any length. | S1 |
| 6 | Each paragraph has one topic, stated in its first sentence. | Read only first sentences. The argument survives. | S4 |
| 7 | Each fact lives in one place. | Search for each key claim. It appears once; other places link to it. A repeated topic word is not a repeated fact. | S5 |
| 8 | No two sentences contradict each other. | For each entity, collect what the text says about it, middle sections included. The statements agree, and agree with what the reader was told earlier in the conversation unless the text names the correction. | S6 |
| 9 | Every pronoun and "this" has one antecedent. | Name the antecedent of each. There is exactly one candidate. | L1 |
| 10 | One term names one thing. | Search for synonyms of each key term. Each concept has one name. | L5 |
| 11 | Each new term is defined or linked where it first appears. | List terms the declared reader may not know. Each has a definition at first use. | L6 |
| 12 | Sentences, paragraphs and sections connect: each starts from where the one before ended, and the relation is stated where the declared reader would have to guess it. | At each break, say the relation in one word: *but*, *so*, *because*, *then*. If finding the word took a guess, a connective goes in the text; a shared noun does not replace it. The turns of an opening and a closing always carry one. | L2–L4 |
| 13 | Every detail of an example serves its point. | Delete each clause of the example; if the lesson is unchanged, the clause goes. | E1 |
| 14 | Every contrast is one the reader needed. | For each "X, not Y", name what the reader would otherwise do with Y and why it is wrong. If you cannot, the contrast implies a rule nobody stated. | E2 |
| 15 | The text holds nothing the declared reader already knows. | For each paragraph, ask whether this reader has it already. If yes, it goes. | C5 |
| 16 | The text ends on what the reader does next, and one with sections that leads to a decision or an action does so in a closing that returns to its opening. | Read the last paragraph alone. It states a decision, an action, or that nothing changes; a reader who finishes it does not ask "and?". In a report, proposal or argued explanation with sections, read the opening and then the closing. The closing starts on *so* or its like and says what the opening's answer now means for the reader. Strike what the opening already says: if nothing is left it is a summary and goes. A text without sections, and a page that describes how a thing works, have no closing. | S10 |
| 17 | One writer addresses one reader in one register throughout. | Pick any two paragraphs. Both are pitched at the declared reader; neither explains to a novice what the other assumes of an expert. The reader is *you* only where they act or are acted on; a sentence about what a thing is leaves them out. | C8 |
| 18 | The opening gives the context the reader lacks, then the point, and hands over to the body. | Ask what this reader needs before the point means anything. Waiting for the text, as for a reply, a status report or a bug report: nothing, and the answer comes first. Not waiting, but knowing the subject, as with an email or an announcement: a sentence or two on what it concerns or who is writing, then the point, which the subject line also carries. Not knowing the subject, as with a feature page or a proposal: situation, complication, answer, every sentence one of those or a scope line, the complication on *but* or its like and the answer on *so* or its like. Its last words are what the first sections take up. | S11 |
| 19 | Every word, phrase and sentence is one the reader would miss, and none they need is gone. | Delete it. If the reader loses nothing, it goes. Then read what is left: if the reader has to rebuild something, it comes back. Criteria 13 and 15 are this test on an example and on a paragraph. | L11 |
| 20 | Every purpose, number and reason comes from a source. | Point to where the author, the code or a document states it. A conclusion that follows from stated facts is yours to draw, with the facts beside it. A fact you supplied is a question for the author and stays out of the text, flagged or not. When that leaves the reader's question open, the text says what is not settled and what settles it. | C9 |

## How to use this guide

**To write a text:**

1. State the reader contract. When the reader is unknown, ask who will read it; when they can
   be inferred, write down the inference.
2. List what you may say: the author's purpose in their own words, and each fact with its
   source. When you rewrite someone else's draft, a fact you cut for this reader goes on a
   list beside the text, so the author can put it back. A purpose, number or reason no source states goes on a list of questions for the
   author, delivered beside the text. Then mark the one fact that makes the subject matter to
   the reader: what goes wrong, and for whom.
3. Outline. For a text longer than a screen, or a page readers come back to, write headings
   that are statements a reader could stop at, or short labels over sections of a few sentences; the outline is done when the headings alone answer the reader's question. For
   a shorter one, list the points in order, one per paragraph. Keep the shape readers of this
   kind of text expect.
4. Write the opening from [`references/structure.md`](references/structure.md), "The opening".
   It gives the context this reader lacks, then the point. A reader waiting for the text lacks
   none: the opening is the answer. A reader of an email they did not ask for lacks what it
   concerns: a sentence or two of context, then the point. A reader new to the subject lacks
   the subject: situation, complication, answer, built on the fact you marked, with a
   connective at each turn, one sentence each by default. The answer names what the subject
   does; detail waits for the sections, except a number the reader decides by. The opening is
   done when its last words name what the first sections are about.
5. Draft each section from its heading: the first sentence keeps the heading's promise and
   starts from where the previous section ended, the rest supports it.
6. End on what the reader does next. When the text has sections and leads to a decision or an
   action, write a closing from [`references/structure.md`](references/structure.md), "The closing": what the
   opening's answer now means for the reader, starting on *so*. A page that describes how a
   thing works ends on its last section.
7. Cut, then restore, by criterion 19. The draft usually needs the cut; a text already cut
   once usually needs the restore.
8. Run the criteria table on the draft. Each failing row gets fixed before the next.
9. Read the text once, in order, as the declared reader. Every sentence is clear when it ends,
   without help from a later one.
10. Get a second reader when the text will outlive the conversation and people will rely on it,
   such as a doc page, a spec or an announcement, or when you have rewritten the same passage
   twice. A writer reads what they meant, so your own review misses what the page leaves out.
   Dispatch a reader who did not write it, with the text, the reader contract and the review
   steps below, and without your reasoning. Ask them first to say in one sentence what the
   text told them, then for findings. For a reply, a commit message or a short update, steps 8
   and 9 are enough.

**To review a text:**

1. Reconstruct the contract from the text. Any of the four declarations the text leaves
   unstated, and its setting does not supply, is the first finding. A reply takes its reader
   and question from the conversation; a short text takes them from its channel.
2. Run the criteria in level order: contract, then structure, then local. The first letter
   of a criterion's code gives its level: C, then S, then L and E.
3. Report each finding in the checklist's finding format: the quoted passage, the criterion it
   fails with its test, and a rewrite. Contract findings come first, then structure, then
   local, so the author fixes the largest problem first. A review longer than the text helps
   nobody: write out the findings that change most for the reader, and give the rest as a
   count per criterion.
4. Keep the author's terms and voice. A finding changes what the reader receives, never the
   author's taste.

## References

Read the one that matches the task. Each stands alone.

- [`references/reader-contract.md`](references/reader-contract.md): declaring reader,
  question, scope and answer; the frontmatter template; a reply before and after; what to do
  with a purpose no source states; how reader knowledge sets explicitness; the four kinds of
  documentation and why mixing them fails. Read it before writing anything new, or when a
  review's first question is "who is this for".
- [`references/structure.md`](references/structure.md): answer-first ordering, the opening
  and the closing, each with an example, headings that summarize, one topic per paragraph, one
  place per fact, and how to check a long text for contradictions. Read it to write an
  opening or a closing, organize a text or review its shape.
- [`references/coherence.md`](references/coherence.md): the operations that make sentences,
  paragraphs and sections connect: resolving pronouns, stating relations, given before new,
  one term per thing and when to shorten it, defining at first use, and removing second
  readings. Read it when a text is correct but hard to follow.
- [`references/sentences.md`](references/sentences.md): sentences that read the way a person
  talks: actors as subjects, actions as verbs, the person each sentence takes, concrete words, cutting without leaving
  gaps, hedges turned into conditions, no sentences about the document itself, and length
  flags. Read it to edit sentence by sentence.
- [`references/examples.md`](references/examples.md): building examples that carry only their
  point, why one extra detail misleads, and how a set of examples teaches an unintended rule.
  Read it before writing or reviewing any example, sample or illustration.
- [`references/review-checklist.md`](references/review-checklist.md): the full criteria table
  with codes, tests and sources, the finding format, what a review leaves alone, and the
  Sources table with where each was read. Read it to run a complete review or to check a
  claim's source.
