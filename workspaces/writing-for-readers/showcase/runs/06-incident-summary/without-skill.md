**Incident summary, April 3: login outage, resolved**

On April 3, no one could log in from about 09:12 UTC, when our monitoring raised an alert, until service recovered at 10:03 UTC. The problem is fixed.

**Who was affected**
- Anyone who tried to log in during that time. About 8,400 login attempts failed. This counts attempts, not customers, as one person may have tried several times.
- Users who were already logged in were not affected.
- No data was lost.

**What to tell customers**

> "On April 3, between about 09:12 and 10:03 UTC, a problem on our side prevented users from logging in. It has been fixed and logins are working again. No data was lost, and anyone already logged in was not affected. We're sorry for the disruption."

If customers ask for the cause: a security certificate on our internal login system had expired.

**What happened**

The certificate was created manually in 2022 and had never been included in our automated renewal process, so it expired. We first investigated a different part of the system, and identified the certificate as the cause at 09:41. It was renewed at 09:58, and service recovered five minutes later.

**What we're doing to prevent a repeat**
- Done: this certificate now renews automatically.
- In progress: we are checking for other manually created certificates, due to finish by April 17.
