# Observability

Holds what the telemetry definitions leave out: what each signal means and cannot tell apart, why each alert sits where
it does, and where the system is not seen. Diátaxis type: reference.

A fact belongs here when a reader needs it to judge an alert or a quiet dashboard. The monitors hold the queries.

What makes a good observability page:

- By default it opens with what is watched and what its signals miss or mix up.
- Each signal says what it measures, its source, what it splits by and what it cannot tell apart.
- Each alert carries the reason for its threshold and links the runbook that answers it.
- It names the blind spots, each with how a reader finds out otherwise.

## Example

`docs/observability/api.md`, one good page, not the page:

```markdown
---
description: Interprets what each API signal shows, when it alerts and what none of them sees.
audience: Whoever reads an API alert or judges a deploy
---
# API

Request status comes from the load balancer, split by caller key, so partner and mobile traffic read apart: a deploy
once looked healthy for an hour while every partner order failed. 5xx above 1% for 5 minutes alerts; below that, one
partner's retries make noise; [API errors](../runbooks/api-errors.md) answers it. Jobs the worker takes leave no request
trace.
```
