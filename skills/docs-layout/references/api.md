# Interfaces

Holds what an interface's contract file leaves out: who calls it and why, authentication, versioning, deprecation and
limits. An interface is any contract another system depends on: an HTTP API, an event stream, a webhook.
Diátaxis type: reference.

A fact belongs here when a caller needs it and the definition file, an OpenAPI document, a proto or a schema, does not
hold it.

What makes a good interface page:

- It covers one interface, and by default opens with who calls it and what they needed it for.
- What a call does in the product stays with [the feature](features.md) it enters.
- It links the definition file and how the reference is built from it.

## Example

`docs/api/orders.md`, one good page, not the page:

```markdown
---
description: Introduces the orders API to a partner, and points to its contract.
audience: Whoever integrates a partner or changes the API
---
# Orders API

Partners asked for it in 2024, when they were keying 200 emailed orders a day into acme by hand.
[openapi/orders.yaml](../../openapi/orders.yaml) is the contract; `make api-docs` builds the reference.

Partners send an API key in `X-Acme-Key`. A key allows 600 requests a minute; a 429 carries `Retry-After`.
```
