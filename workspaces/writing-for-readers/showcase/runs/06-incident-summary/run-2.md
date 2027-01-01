**Incident summary, April 3: logins failed for 51 minutes**

No one could log in between 09:12 UTC, when our alert fired, and 10:03 UTC, when service recovered. About 8,400 login attempts failed. Users who were already logged in were not affected, and no data was lost.

The cause was an expired security certificate on the internal service that handles logins. It had been created manually in 2022 and was never added to our automated renewal, so it ran out. We renewed it at 09:58, and logins recovered five minutes later.

That certificate now renews automatically. We are also auditing our other manually created certificates, and that work is due April 17.

If customers ask, you can tell them:

- Logins failed for all users on April 3 from about 09:12 to 10:03 UTC because of a problem on our side, which is now fixed.
- They can log in again.
- No data was lost, and anyone already logged in at the time was not affected.
