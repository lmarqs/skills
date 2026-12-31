Hey Dana, I need a decision from you on the export job fix, ideally with Thursday's release in mind: is it OK to ship it if it changes the column order in the exported file?

The export job has been crashing because it loads the whole table into memory. That was fine at 200k rows, but our biggest customer now has 3.1M. I have a streaming version that works on staging and finishes in about 4 minutes, but it changes the column order, and I don't know if anyone depends on that order.

The options:
1. Ship the streaming version as it is. The crash is fixed, but anyone relying on the current column order could be affected.
2. Keep the current column order. That's maybe 2 more days of work, so it could be tight for Thursday.

Which would you prefer? If you know whether anyone relies on the column order, or who would know, that would help too.
