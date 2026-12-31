Hey Dana, I need a decision from you on the export job before Thursday's release: do we ship a fix that changes the column order in the exported file, or do I spend maybe 2 more days keeping the order as it is?

The job crashes because it loads the whole table into memory. That was fine at 200k rows, but our biggest customer now has 3.1M. I have a version that streams the rows instead, and on staging it finishes in about 4 minutes.

But streaming changes the column order, and I don't know if anyone depends on it. Do you know of anyone who does? If not, are you OK with shipping the new order on Thursday?
