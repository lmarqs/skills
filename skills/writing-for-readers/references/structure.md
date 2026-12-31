---
description: How to order a text so a reader gets the point without reading all of it: answer first, an opening that leads into the body, headings that summarize, one topic per paragraph, one place per fact, and a closing that returns to the opening and ends on the next step.
audience: Whoever organizes a text or reviews its shape with the writing-for-readers skill.
---

# Structure

Structure decides whether a reader can get the point without reading everything. Most readers
do not read everything: in Nielsen's 1997 study, "79 percent of our test users always scanned
any new page they came across" and "only 16 percent read word-by-word". A structure built for
scanners also serves the reader who reads every word, since both start at the top and both
use the headings to know where they are.

## Contents

- Answer first, at every level
- The opening
- Outline before drafting
- Headings
- Paragraphs
- One place per fact
- Checking a long text for contradictions
- Lists, conditions and steps
- The closing

## Answer first, at every level

The point comes first in the document, in each section, and in each paragraph.

- **Document.** The answer is in the opening, ahead of its support. Nielsen Norman Group's
  eyetracking shows "First lines of text on a page receive more gazes than subsequent lines",
  and their advice is to "Include the most important points in the first two paragraphs on the page." Google's
  course puts the test as: "Imagine that your peers might only read the first paragraph of your
  document."
- **Section.** The first sentence under a heading keeps the heading's promise, and the
  section's point comes no later than the end of its opening paragraph.
- **Paragraph.** The first sentence states the paragraph's claim. Strunk's rule 9: "begin each
  paragraph with a topic sentence, end it in conformity with the beginning", which "enables
  [the reader] to discover the purpose of each paragraph as he begins to read it."

Answer-first is the right order for documents and agent answers because their readers have a
job to do.

## The opening

The opening is everything between the title and the first section heading. There the reader
learns what the subject is and why it matters to them, and decides whether to go on.

Every text has an opening, and its first job is to place the reader: to give the context they
need before the point can mean anything to them. Gopen and Swan: "provide context for your
reader before asking that reader to consider anything new." How much context that takes depends
on how the reader arrives.

| The reader | Context they lack | The opening |
|---|---|---|
| is waiting for the text: they asked, they searched, or they read this kind of text for one thing, as with a reply, a how-to, a status report, a release note, a bug report in a triage queue | None. Their question is the context. | The answer, in the first sentence. |
| did not ask for it, and knows the subject: an email or a message about their order, their project or an earlier exchange; an announcement | Which thing this concerns, or who is writing. | A sentence or two of context, then the point that follows from it. The subject line carries the point, for the reader who only sorts their inbox. |
| does not know the subject, or that it needs explaining: a page about a feature, a proposal, a design document | What the subject is, and what goes wrong. | Situation, complication, answer. |

Context is what this reader needs to make sense of the point, and no more. A greeting formula,
the writer's biography and praise for the reader are not context. An email to a stranger, opened
on its context:

> I maintain the route planner at a logistics company, built on your library since 2020. But
> after we upgraded to 4.2, `solve()` returns equal-cost routes in a different order than 4.1
> did. Is that intended?

The full shape is the one Minto teaches as situation, complication, question and answer, with
the question left unspoken:

1. **Situation.** The context: what the subject is, in the reader's world. Introducing it is this sentence's
   job, even when a glossary defines it too. The ordinary meaning of an ordinary term needs no
   source; what a coined term means does.
2. **Complication.** What goes wrong. Williams splits a problem into a condition and its cost:
   something happens, and someone pays for it. Look for the one fact that holds both. "The copy
   sits on the shelf while the next member waits" needs no second sentence saying that waiting
   is bad.
3. **Answer.** What the subject does about it, ending on the words the first sections take up.

An opening that raises the question has all three steps, and each turn is marked: the
complication starts on *but*, *however* or their like, the answer on *so*. The writer who leaves
the connective out because the turn seems obvious is the one who knows the subject.

Length follows the text. One sentence for each step is the default; a step takes more only to
give background this reader lacks. A short text gives all three in one paragraph, which
may hold the closing too; a long design document may give each step a paragraph. A style guide
or a skill that defines a kind of page may fix the length for it. Beyond the three steps, the
opening holds only a scope line, when the reader would look here for something that lives
elsewhere. Anything else that seems to belong is body.

The answer is also the **hand-over** to the body. A reader who stops there has the gist; one who
goes on knows what the sections will give, because the answer named the subject they develop;
it does not list them. The answer
names what the subject does and leaves the thresholds, steps and exceptions to the sections,
keeping only a number the reader decides by, such as a tool's throughput in a README: "each
hold has a pickup date" in the answer, "seven days after the copy arrives" in the section. An
opening that already gives the numbers leaves the first section to say them again. That holds
for a text with sections. In one without, there is no second depth: the opening gives the dates
and the deadline the reader acts on, and nothing later says them again. The answer
speaks about the subject and leaves the page unmentioned ([`sentences.md`](sentences.md),
"Sentences about the document").

An example, for a page whose sections are "The pickup date is seven days after the copy arrives"
and "An uncollected copy goes to the next member":

> A hold keeps a member's place in line for a book that is out on loan. But a member who has
> found the book elsewhere may never come for the copy, and it sits on the shelf while the next
> member waits. So each hold has a pickup date, and once that date passes, the copy goes to the
> next member.

The same page, opened from the writer's side:

> Holds are stored in the `holds` table, with the member, the copy and an expiry date.
> Uncollected holds lower circulation, a significant cost for libraries. The two rules below
> govern how holds expire.

The first sentence is about storage, the second claims a cost no source gave, and the third is
about the page. The reader still does not know what a hold is.

Other kinds of document open in other ways: a proposal states objective, problem and goal
([`reader-contract.md`](reader-contract.md)). When a style guide or another skill defines the
opening for a kind of page, use that one.

## Outline before drafting

Write the headings first, as statements, and check that they alone answer the reader's
question. Then draft each section from its heading.

The outline is the text's macrostructure, the global level a reader builds from headings and
topic sentences. McNamara et al. raised global coherence with two signals: "adding topic
headers" and "adding macropropositions serving to link each paragraph to the rest of the text
and overall topic".

## Headings

A text gets headings when it is too long to take in at a glance, about a screen or 250 words, or
when readers come back to it for one of several things, as with a documentation page that says
both how a feature behaves and how to use it. A message, an email or a short report is
paragraphs and at most a list; headings there cost the reader more lines than they save. A bold label at the start of a paragraph or a
list item is a label, and is fine there. A kind of text with a shape its
readers expect keeps it: a README gives the install command right after the opening, and a pull
request description says what changed, why, and how it was tested.

A heading is a promise about the text beneath it. The promise holds when:

- **It is specific, and as long as its section can carry.** Over a section that develops one
  claim across several paragraphs, the heading states the claim: "Rollback restores the previous
  image" beats "Rollback". Over a section of two or three sentences, a statement heading says
  everything and leaves the body to repeat it, so the heading names what the reader came for in a
  few words: "When an appointment is cancelled", "Adding a patient".
- **Its first words carry the topic.** NN/g: "Start headings and subheadings with the words
  carrying most information." Read a heading cut to its first two words; the topic survives.
- **It works out of context.** NN/g: "Make sure the headline works out of context." A heading
  read alone in a table of contents still says what the section holds.
- **Its body keeps the promise.** The first sentence under it delivers what it names, and
  nothing in the section contradicts it. A heading that states "Rollback is automatic" over a
  section describing a manual command is the heading-body contradiction readers notice first.
- **It has a body.** Google: "Don't use empty headings. Make sure headings are followed by
  content." Two headings in a row with nothing between them is an empty heading. So is a
  heading whose body only says the heading again: the first sentence under it adds to it, and a
  section with one sentence to give joins its neighbour.
- **It uses the reader's words**, the terms the declared reader uses for the topic.

Headings read in order form the outline.

## Paragraphs

- **One topic per paragraph.** Strunk rule 8: "one paragraph to each topic", whose object "is,
  of course, to aid the reader". Gopen and Swan: "Each unit of discourse, no matter what the
  size, is expected to serve a single function, to make a single point." Test: name the
  paragraph's topic in a few words without "and".
- **Topic sentence first.** Google: "The opening sentence is the most important sentence of
  any paragraph."
- **The ending stays on topic.** Strunk: "Ending with a digression, or with an unimportant
  detail, is particularly to be avoided."
- **Short.** Google: "Readers generally welcome paragraphs containing three to five
  sentences."

## One place per fact

Each fact is stated in exactly one place; other places link to it. A fact stated twice gets
edited once and the two copies drift into a contradiction. Look for the copies that change form:
a list at the end that restates two sections, or one condition written into three table rows. An
answer in the opening and the section that develops it are one fact at two depths, and both
stay. In agent-written text the drift happens within a single draft: the model restates a figure
or rule in a later section with a different value.

## Checking a long text for contradictions

Mündler et al. (2023) found self-contradictions "in 17.7% of all sentences produced by
ChatGPT", and 35.2% of them "cannot be verified using online text": only reading the text
against itself finds them.

To check:

1. List the entities the text makes claims about: components, numbers, names, defaults,
   decisions.
2. For each entity, collect every sentence that says something about it, including headings,
   captions, tables and examples.
3. Compare the claims. Any two that cannot both be true are a finding, even when one is in a
   heading and the other in a code sample.
4. Give the middle third of the text the same attention as the opening and the end.

## Lists, conditions and steps

- **Enumerations become lists.** A sentence listing three or more parallel items reads faster
  as a list. Items share grammar: Strunk rule 15, "Express co-ordinate ideas in similar form."
- **Condition before instruction.** Google: "mention the circumstance, conditions, or goal
  before you provide the instruction." "If the deploy failed, run `make rollback`" lets the
  reader skip a step that does not apply before acting on it.
- **One instruction per step.** ASD-STE100: "One instruction per sentence."
- **Nothing to remember across sections.** A section that needs a definition from an earlier
  section links to it, since a scanning reader may arrive there first. The definition itself
  stays in one place.

## The closing

A text with sections that leads its reader to a decision or an action has a closing: a report, a
proposal, an explanation that argues a case. The opening leads the reader in and the closing
leads them out, back to where they started: it says what the opening's answer now means for
them, which the opening could not say before the body had made its case. It starts on its
relation to the body, *so* or its like, as the opening marks its turns, and it takes its own
heading, since a closing left under the last section breaks that section's promise.

A closing that repeats the answer is a summary, and the reader already has it. A proposal opened
on "each hold should get a pickup date, after which the copy goes to the next member". Its
closing, and a summary in its place:

> So the decision is how long the pickup window is. Seven days frees copies sooner; fourteen
> loses fewer members who meant to come.

> In summary, holds would get a pickup date, and uncollected copies would go to the next member.

Test: write the closing, then strike every part the opening already says. If nothing is left,
the text has no closing.

Two kinds of text have none. A text that describes how a thing works or how to do a task (a
feature page, a reference page, a how-to, a README) ends on its last section: its opening
already gave the point, its readers come back to look one thing up, and a closing there can only
repeat the opening or lecture the reader. A text without sections (a reply, a message, an email,
a short announcement or note) lets its last sentence do the work; a second "so" a few lines
after the opening's reads as a formula.

A closing never holds what the reader needs sooner: a deadline, an install command or a warning
stays where the reader meets it in time.

The last paragraph is the second place a scanning reader lands, and it is where the reader
decides what to do. It states the decision, the action the reader takes next, or that
nothing changes. An explanation that stops at its last piece of evidence makes the reader ask
"and?"; a text that ends on a list of links or a summary of itself spends its last line on
something the reader already has. Strunk's rule for the sentence, "Place the emphatic words
of a sentence at the end", holds for the text: the end carries the thing that matters most to
the reader, which is what they do with it.
