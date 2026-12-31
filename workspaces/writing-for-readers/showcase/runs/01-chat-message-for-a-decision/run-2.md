Hey Dana, I need a decision on the export job before Thursday's release: can we ship a fix that changes the column order in the exported file, or should I take about 2 more days to keep the order as it is?

The job crashes because it loads the whole table into memory. That was fine at 200k rows, but our biggest customer now has 3.1M. I have a version that streams the rows instead, and on staging it finishes in about 4 minutes. But streaming changes the column order, and I don't know if anyone depends on it.

Do you know of anyone who does? If not, are you OK with shipping the new order, or do you want me to spend the 2 days?
