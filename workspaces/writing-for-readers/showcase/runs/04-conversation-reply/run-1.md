Not yet: the `invoices` backfill is still running. It was at 62% at 14:40 and should finish around 15:05 at the current rate. `users` and `orders` are done, and the log shows no errors.

**Deploying the API:** not safe until the backfill finishes. The release reads `invoices.currency` on every invoice request and doesn't handle a null, so requests for invoices that aren't backfilled yet would fail.

**Mobile team:** nothing to tell them if you wait for the backfill. The app doesn't call the invoice endpoints directly; it goes through the web view.

So hold the deploy until the log shows the `invoices` backfill has completed.
