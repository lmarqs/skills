Hey Dana, I need a decision from you before Thursday's release: can the export job fix change the column order in the file, or should I take maybe 2 more days to keep the order as it is?

The job crashes because it loads the whole table into memory. That was fine at 200k rows, but our biggest customer now has 3.1M. I have a version that streams the table instead, and on staging it finishes in about 4 minutes.

But streaming changes the column order, and I don't know if anyone depends on it. If you know that nobody does, we can go with the version I have. If someone does, or you'd rather not risk it, I'll do the extra work. Which do you prefer?
