**Incident summary, April 3: logins failed for all users, now fixed**

On April 3, nobody could log in from about 09:12 UTC, when our monitoring raised the alert, until 10:03 UTC. Logins are working again, and no data was lost.

**Who was affected:** anyone who tried to log in during that time. About 8,400 login attempts failed. Users who were already logged in were not affected.

**What happened:** a security certificate on our internal login system expired. It had been created manually in 2022 and was never added to automatic renewal. We first looked for the fault in another system, found the expired certificate at 09:41, and renewed it at 09:58.

**What we are doing about it:** that certificate now renews automatically. We are also checking for other manually created certificates, with the check due to finish on April 17.

**What to tell customers who ask:** "On April 3, logins failed for all users between about 09:12 and 10:03 UTC. The cause was an expired security certificate on our side, not a problem with your account. It has been fixed, no data was lost, and you can log in again."
