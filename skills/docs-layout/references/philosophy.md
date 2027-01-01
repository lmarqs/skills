# Philosophy

Holds the tenets that guide decisions: what the team favors when two good options conflict. One page,
`docs/philosophy.md`. Diátaxis type: explanation.

A fact belongs here when it guides many decisions and rules something out.

What makes a good philosophy page:

- By default it opens on the first tenet.
- Each tenet is one sentence, then what it rules out. "Quality matters" rules out nothing.
- Each tenet links the records that apply it.

## Example

`docs/philosophy.md`, one good page, not the page:

```markdown
---
description: States the tenets that settle a trade-off no decision record covers.
audience: Whoever weighs two good options that no record settles
---
# Philosophy

**Run fewer things.** Rules out a new service when one already run meets the need. Applied in
[a shared session store](adr/0007-keep-sessions-in-a-shared-store.md), kept in the Redis already run for jobs.
```
