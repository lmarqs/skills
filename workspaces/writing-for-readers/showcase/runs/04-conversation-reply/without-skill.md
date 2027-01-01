Not yet, so hold off on deploying the API.

**Migration:** `users` and `orders` are done. `invoices` has the new `currency` column, but the backfill was only 62% complete as of 14:40. At the current rate it needs about 25 more minutes, so it should finish around 15:05. There are no errors in the log.

**Deploy:** Wait until the backfill finishes. The new API code reads `currency` on every invoice request and doesn't handle nulls, so deploying now could break requests for any invoice that hasn't been backfilled. Before you deploy, confirm that the backfill has completed and no null `currency` values remain.

**Mobile team:** You don't need to tell them anything as long as you wait. The app doesn't call the invoice endpoints directly; it goes through the web view. If you deployed early, though, invoices in that web view could be affected too.
