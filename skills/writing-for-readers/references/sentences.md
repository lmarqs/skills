---
description: Sentence-level criteria, each with its test: actors as subjects, the person each sentence takes, concrete words, cuts that leave no gaps, hedges as conditions, no sentences about the document, one register, length and reading aloud.
audience: Whoever edits a text sentence by sentence with the writing-for-readers skill.
---

# Sentences

A good sentence reads the way a clear person talks: someone does something, in words the
listener knows, and the sentence stops when the point is made.

## Contents

- Actors as subjects, actions as verbs
- Person
- When the passive is right
- Concrete words
- Cutting
- Hedges and conditions
- Sentences about the document
- Writer and reader as equals
- Length
- Reading aloud
- Where the sources disagree

## Actors as subjects, actions as verbs

Readers expect the main character of a sentence in its subject and the main action in its
verb. A sentence is hard when it hides either.

- **The action is a noun.** "The implementation of caching resulted in a reduction of
  latency." The actions are *implement* and *reduce*. Rewrite with the actor as subject and
  the action as verb: "We added caching and latency dropped."
- **The actor is missing or buried.** "A decision was made to deprecate the endpoint." Who
  decided? Name them when the reader needs to know.
- **The verb is empty.** Orwell called phrases like "render inoperative", "give rise to" and
  "make contact with" verbal false limbs: "These save the trouble of picking out appropriate
  verbs and nouns." Each collapses to one verb.

Test: underline the subject and verb of each clause. The subject names who or what acts; the
verb names the act. A noun ending in -tion, -ment or -ance next to *is*, *occurs* or *takes
place* usually hides the real verb.

The actors come from the subject, in the declared reader's vocabulary. In a page about holds
they are the member, the copy and the hold; `holds` rows, the job that updates them and the page
itself are how the system or the writer sees it. "A member has seven days to collect the copy"
beats "The record expires after seven days". A table is the right subject only when the reader's
question is about the table.

A nominalization earns its place when it refers back to the previous sentence ("This
decision…"), names a concept the reader already treats as a thing ("the migration"), or
replaces an awkward "the fact that".

## Person

Each sentence has a job, and the job picks the person:

| The sentence | Person | Example |
|---|---|---|
| says what a thing is or does | third: the thing is the actor | "logsift removes the log lines that match the user's rules." |
| tells the reader what to do, or what happens to them | second | "Write one rule per line." "Your notes are converted the first time the app starts." |
| says what the writer did, decided or asks | first | "I tested it against the sandbox." "We move on June 14." |

The common slip is *you* in a sentence about the thing: "logsift removes the log lines that match
rules you write". The reader is not acting there, and the sentence now describes the tool and
addresses its user at once. Test: is the reader doing something, or having something done to
them, in this sentence? If not, they are not in it.

Taking the reader out must not take a fact with them. "Rules you write" says the rules are the
user's own; "the user's rules" keeps that, and "rules written" leaves the reader asking by whom.
Reread the whole sentence after the change, since a new noun can capture a phrase that followed
the old one. When no third-person wording keeps the fact, *you* stays.

A text moves between persons as its sentences change job: a page describes the feature in the
third person, then tells the reader how to use it in the second. Inside one sentence, hold one.

## When the passive is right

Strunk (rule 10) and Orwell ("Never use the passive where you can use the active") give the
default. A flagged passive stays when one of these holds:

- The actor is unknown or self-evident: "The file was deleted at 03:12."
- The passive replaces a long subject with a short one.
- The passive keeps the topic string: the sentence stays about the same thing as its
  neighbours.

For instructions, use the imperative: "Install the component", rather than "The component
must be installed". ASD-STE100 explains the choice: write "the kind of language that we would
use if we were standing next to the mechanic doing the job."

## Concrete words

Strunk rule 12: "Prefer the specific to the general, the definite to the vague, the concrete to
the abstract." Replace each vague word with the value it stands for:

| Vague | Concrete |
|---|---|
| "a number of services" | "four services" |
| "recently" | "on 3 November" |
| "improved performance" | "p95 latency fell from 800 ms to 120 ms" |
| "the appropriate team" | "the billing team" |

Orwell's rules cover the rest: "Never use a long word where a short one will do", and "Never
use a foreign phrase, a scientific word or a jargon word if you can think of an everyday
English equivalent." His per-sentence questions make a usable editing pass: "What am I trying
to say? What words will express it? … Could I put it more shortly?"

Stock phrases deserve their own pass. Orwell: ready-made phrases "will construct your sentences
for you – even think your thoughts for you". A phrase that arrived without being chosen ("at
the end of the day", "moving forward", "a key consideration") is rewritten from what it means.

## Cutting

Strunk rule 13: "A sentence should contain no unnecessary words, a paragraph no unnecessary
sentences". NN/g measured the effect on web text: a concise version scored 58 percent better
than the original on their usability measure.

The test is deletion, and it has two sides. Remove a word, phrase or sentence and reread the
opening or section it sits in, since the words around it may already carry its meaning. If the
declared reader loses nothing, the deletion stays. If they have to rebuild what was removed, it
comes back.

| Version | Text | Verdict |
|---|---|---|
| Draft | "Each hold that a member has placed has a pickup date, and the pickup date of the hold is set when the copy arrives." | A hold is always placed by a member; the date is named twice. |
| Cut | "Each hold has a pickup date, set when the copy arrives." | Nothing is missed. |
| Cut too far | "Each has one, set on arrival." | The reader rebuilds what has what, and whose arrival. |

Typical cuts:

- Words the verb or noun already implies: "clench tightly", "personal friend", "end result".
- Qualifiers: "a bit", "sort of", "rather", "quite", "somewhat". Commit to the claim.
- Intensifiers: "very", "really", "extremely", "critical", "key".
- A closing sentence that restates the paragraph.

Agent drafts need this pass first. The automatic judges used to evaluate models reward length
itself: Dubois et al. (2024) note that AlpacaEval "is known to favor models that generate
longer outputs".

## Hedges and conditions

A hedge that names when the claim fails is information; keep it and make the condition
explicit. A hedge that only signals the writer's discomfort is noise; delete it. Pinker draws
the same line: a qualification spells out the circumstances in which the claim does not hold;
a hedge only softens it.

| Process hedge | Stated condition |
|---|---|
| "This should probably work in most cases." | "This works for tables under 10 million rows; larger tables time out." |
| "It seems the cache may be the cause." | "The cache is the likely cause: errors stop when it is disabled. Not yet confirmed in production." |

When a claim is unverified, say that once, plainly, and say what would verify it.

## Sentences about the document

A sentence whose subject is the text itself ("This section will discuss…", "As mentioned
above…", "It is worth noting that…") spends the reader's attention on the writer's process.
Pinker's name for it is metadiscourse, and his point is that it helps the writer, not the
reader. Replace each with the content it announces. A scope line is content: "Incident
communication lives in the on-call handbook" tells the reader where to go, so it stays. Headings already tell a scanning reader
where they are.

## Writer and reader as equals

Clear prose treats the reader as an equal: the writer has seen something and shows it to a
reader able to see it too. Words that talk down ("simply",
"obviously", "just", "of course") tell a reader who is stuck that the fault is theirs. Words
that defer ("as you surely know") spend a sentence on something the reader either knows or
does not. Both go.

The stance also holds the register steady. One writer addresses one reader from the first
paragraph to the last, in the words that reader uses. A text that explains retries to an engineer with a story
about a shop assistant leaving the room, then switches to `operation_timeout` two lines
later, has changed reader mid-text; the declared reader gets only the second version.

## Length

Sentence length is a flag. ASD-STE100's limits, written for maintenance manuals, fit most
text people read for a task:

| Text | Flag sentences over |
|---|---|
| Procedures and steps | 20 words (ASD-STE100) |
| Descriptive and explanatory text | 25 words (ASD-STE100) |

A long sentence that passes the subject-verb test and has one point can stay. Strunk does not
require short sentences, only that "every word tell."

## Reading aloud

Clear prose can be read aloud correctly on the first pass, without looking ahead or back.
Read the text aloud once, in order. A sentence that you stumble on, that you would never say,
or that only makes sense after the next one gets rewritten.

## Where the sources disagree

- **Rules versus effect.** Strunk, Orwell and ASD-STE100 give rules; McNamara et al. showed the
  same text helps one reader and hinders another. Use the rules to find candidates and the
  reader's effect to decide. A flagged passive that keeps the topic string stays.
- **Signposts.** Pinker counts signposting as metadiscourse that serves the writer; NN/g
  measured that scannable layout improved usability by 47 percent. Documents and answers serve
  readers with a job, so headings and summaries stay, and the sentences inside a section still
  speak about the subject, never about the document.
