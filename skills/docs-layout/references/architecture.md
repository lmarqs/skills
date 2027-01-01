# Architecture

Holds how the parts of the system fit together. One page, `docs/architecture.md`. Diátaxis type: explanation.

A fact belongs here when it is about the whole: what each part does, how they depend on each other. Why a part is
shaped so is a record, linked here, when it meets that bar, else a sentence here.

What makes a good architecture page:

- By default it opens with what the system is and its main parts, in a sentence or two.
- It names each part as the repository names it, with the directory it lives in.
- It shows the dependencies and main flows, with a diagram where one helps.

## Example

`docs/architecture.md`, one good page, not the page:

```markdown
---
description: Maps the parts of acme, what each does and how they connect.
audience: Whoever joins the team or changes how the parts connect
---
# Architecture

`acme` is a web shop: **web**, in `web/`, renders the shop and calls the **API**, in `api/`, which writes orders to
Postgres and queues slow work on Redis for the **worker**, in `worker/`, which sends mail and settles payments. Sessions
sit in a [shared store](adr/0007-keep-sessions-in-a-shared-store.md).
```
