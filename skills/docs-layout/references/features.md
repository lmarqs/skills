# Features

Holds what the system does, one page per unit of behavior. Diátaxis type: reference. A page answers "what does it do,
and why is it so?"

A fact belongs here when it states what a unit owes its users and the code cannot be read for it: a threshold, a rule,
who may do what. A limit an interface's callers rely on is the interface's; a reason that meets the decision bar is a
record; operating the unit is a runbook. A trap of the product, a behavior that looks right to its users and is not,
belongs here.

What makes a good feature page:

- By default it opens in three short sentences, one idea each: what the unit is, to its users; *but* what goes wrong
  or is not obvious; *so* what the design does, ending on the words the sections pick up. Rules wait for the sections.
- Its prose says what users see happen and when; tables, classes, functions and jobs stay in the code.
- It tells as it happened each reason too small for a record.
- It follows the unit's own structure, its inputs, states and outputs. A rule that is arithmetic over state carries a
  worked example.
- It lists its entry points once, flat: each route, command, job or event that reaches the unit, with what the caller
  gets back and the side effects in a sentence. Parameters, payloads and refusals stay with [the interface](api.md),
  linked.
- It stays under about 650 words. Past that, take whole facts out, least useful first; never squeeze sentences.
- It names what the unit does not handle, each with its workaround, and links the decisions behind it.

## Example

`docs/features/sessions.md`, one good page, not the page:

```markdown
---
description: Explains how long a session lasts, what renews it and what ends it.
audience: Whoever changes login
keywords: [session timeout, idle logout]
---
# Sessions

A session keeps a shopper logged in. But a shopper slow to pay looks like one who left: until 2023 a 10-minute limit
emptied carts mid-checkout. So a session waits 30 minutes for the next request, which renews it, and ends at logout.

## Renewal and end

Each request starts the 30 minutes again; logout ends them at once. Every replica reads the same
[session store](../adr/0007-keep-sessions-in-a-shared-store.md), so any of them can answer.

## Entry points

- `POST /login`: returns the session cookie; starts a session.
- `POST /logout`: returns nothing; ends the session.
```
