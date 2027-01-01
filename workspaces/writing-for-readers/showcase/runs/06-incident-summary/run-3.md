**Incident summary, April 3: logins failed for all users, now fixed**

On April 3, nobody could log in from about 09:12 UTC, when our monitoring raised an alert, until service recovered at 10:03 UTC. Users who were already logged in were not affected, and no data was lost. About 8,400 login attempts failed. That counts attempts, not customers, since one person may have tried several times.

**Cause:** a security certificate on our internal login service expired. It had been created manually in 2022 and was never added to automated renewal, so nothing renewed it. Engineers first suspected another part of the system and restarted it, which did not help. They found the expired certificate at 09:41 and renewed it at 09:58.

**Prevention:** that certificate now renews automatically. Engineers are also checking for other manually created certificates, and that check is due to finish on April 17.

**What to tell customers who ask:** "On April 3, a problem on our side stopped all logins from about 09:12 to 10:03 UTC. It was caused by an expired security certificate, which we have renewed and set to renew automatically. No data was lost, and you can log in again."
