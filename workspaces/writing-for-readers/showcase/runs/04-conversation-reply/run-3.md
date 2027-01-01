Not yet: `users` and `orders` are done, but `invoices` is still backfilling its new `currency` column. It was at 62% at 14:40, with no errors in the log, and at that rate it should finish around 15:05.

Don't deploy the API yet. The release reads `currency` on every invoice request and doesn't handle a null, so requests for invoices that haven't been backfilled would break.

You don't need to tell the mobile team anything, as long as the deploy waits for the backfill. The app doesn't call the invoice endpoints directly; it goes through the web view.

Before you deploy, check that the backfill has actually completed, since 15:05 is only an estimate.
