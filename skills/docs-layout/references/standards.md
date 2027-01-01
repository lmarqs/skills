# Standards

Holds the practices every artifact of one sort follows, such as every log record, where no check enforces them.
Diátaxis type: reference.

A fact belongs here when it constrains something a person writes, everywhere it is written. A practice a check comes to
enforce leaves the page, its reason moving to a comment beside the check.

What makes a good standard:

- It is named after what the person is writing, as `log-records.md`, `migrations.md` or `pull-requests.md`, and never
  after a quality or a tool, as `security.md` or `typescript.md`.
- By default it opens with what it covers and what goes wrong without it.
- Each practice carries its reason, so a reader applies its intent to a case its words leave open.
- What must not vary is unmistakable, as the BCP 14 keywords MUST, SHOULD and MAY make it.

## Example

`docs/standards/error-messages.md`, one good page, not the page:

```markdown
---
description: Sets how the acme command line words a failure message.
audience: Whoever writes or reviews a failure message
---
# Error messages

Every failure message of the command line follows these. In 2024, half the support tickets quoted a message that named
no next step.

- A message names what failed and the next step, so the reader acts without opening the docs.
- A message MUST start with `acme:`. Scripts that wrap the tool break when it varies.
```
