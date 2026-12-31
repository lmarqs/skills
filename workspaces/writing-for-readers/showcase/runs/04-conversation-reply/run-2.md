Not yet: `users` and `orders` are done, but `invoices` is still backfilling its new `currency` column. It was at 62% at 14:40, with no errors in the log, and at that rate should finish around 15:05.

**Deploying the API:** not safe until the backfill finishes. The release reads `currency` on every invoice request and does not handle a null, so any invoice not yet backfilled would hit that gap.

**Mobile team:** nothing to tell them if you wait for the backfill. The app doesn't call the invoice endpoints directly; it goes through the web view.

So hold the deploy until the log shows the `invoices` backfill has completed, then go ahead.
