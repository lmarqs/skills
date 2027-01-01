# 0007: Split import errors by who can fix them

Status: accepted, 2026-03-18

Import errors are split into **row errors**, which the person importing can fix in their file, and **system errors**,
which only we can fix. This applies to every import, present and future.

## Row errors promise

- The row number as the person sees it in their spreadsheet, so the heading is row 1
- The name of the column as it is written in their file, not the name of our field
- The value that was refused, cut at 40 characters
- What would be accepted

## System errors promise

- A code that support can search for
- Whether the import can be tried again
- Never the text of an exception

## The rule

**The code that finds an error must not write its message.** A check returns the kind of error and its values. The
message is written in one place, `import_messages`.

## Do not

- Stop at the first row error. Check the whole file and report the errors together
- Show more than 100 row errors. Show the first 100 and the total
- Mix both kinds in one list

## Options

**One kind of error for everything.** This is what we had. Support answered 35 questions in February that were about a
wrong date in one cell, because the page said "Import failed (E-2231)".

**Let each import write its own messages.** Quick to start. The product import and the price import had already
described the same wrong date in two ways.

**Split by who can fix it (chosen).** The person gets what they can act on, and support gets the rest. It costs one more
step when a check is added, because the message lives elsewhere.

## Consequences

- Both existing imports have to be changed
- A translator can work on one file
- A check cannot be tried out with its message until both are written
