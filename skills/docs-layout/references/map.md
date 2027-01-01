# The map, `docs/README.md`

## Where a fact goes

The kind is the question a reader brings to a fact, never its subject: one subject feeds several kinds. In `acme`,
the session timeout is a feature rule, the shared session store is a decision, and clearing sessions is a
runbook. Each fact has one owner; link text elsewhere names it, as `wait out [the rate limit](api/orders.md)`.

## What a page holds

- What the repository shows nowhere else: a reason, a rule, a convention and its scope. Code, contracts and history
  hold their own facts, and a page links them. A feature page's entry points are the exception: they lead to the code.
- An **opening**, all between the title and the first section heading: it answers the kind's question, so a reader can
  stop there. Each kind's reference gives a default, which the team's map may replace.
- Reasons told as **what happened**: the situation, what it cost, what was tried, then the conclusion. "We need a
  queue" is a conclusion; "the payment call timed out and customers who retried were charged twice" is a reason.

## Front matter

Front matter describes the page for a reader choosing from a listing; the body holds only content. `description`: one
sentence, at most 160 characters, opening with a verb naming the kind, as "Records why", unique. `audience`: who opens
it and when, at most 100 characters. `keywords`, optional: search words the body lacks, as an error text.

## Terms and guides

`docs/glossary.md` gives each concept one name, in [this form](glossary.md). A kind of many pages has a guide,
`docs/<kind>/README.md`, listing each page with a sentence.

## Misfilings

- A feature rule written as a decision. Giveaway: its options had to be invented.
- A decision filed under the feature it touches. Giveaway: a product's name with the reason it beat another.
- Implementation written as a feature. Giveaway: it opens on a table, a class or a job.
- A screen or output convention written into a feature page. Giveaway: it names a component, a color or a position.
- A feature's behavior written as a standard. Giveaway: it applies to one unit only.
- A procedure written as a feature. Giveaway: numbered steps a responder follows.
- A copy of the tracker's state. Giveaway: a phase or status updated by hand. A plan kept for its reasons is a
  declared kind.

## A new kind

Do its facts fit no other kind, as an FAQ's answers fit features? Can a good page of it be described?

## A good map

It says, for each kind, when a fact belongs there and what a good page achieves, and links its pages once they exist.
It names no section a page must have. A worked example follows one subject of this repository into different kinds. It
names the misfilings this team meets. Its language, headings and order are the team's.
