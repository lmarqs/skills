**Title: SMS reminders sent late for appointments after 4 pm at clinics on Pacific time (Riverside now, Lakeview from the 1st)**

**Summary**
Since Riverside switched its time zone setting from Eastern to Pacific two weeks ago, its patients with appointments after 4 pm Pacific don't get their SMS reminder the day before. It goes out a day late, on the day of the appointment, and sometimes after the appointment has started.

**Impact**
- 41 Riverside appointments were affected in the last two weeks.
- 9 of those 41 (about 22%) were no-shows. The clinic's usual rate is around 5%.
- Riverside is the only clinic on Pacific today, but Lakeview switches on the 1st and would likely be affected too. All other clinics are on Eastern.

**Likely cause (from the logs, not confirmed in code)**
The reminder job runs at 18:00 UTC (10 am Pacific) and sends reminders for the next day's appointments. I think it computes "tomorrow" in UTC. 4 pm Pacific is midnight UTC, so an appointment after 4 pm tomorrow falls on the day after tomorrow in UTC. That day's run skips it, and the next run picks it up.

One thing doesn't fit: I recorded the late reminders as going out 0 to 8 hours before the appointment, or after it started. A 10 am Pacific run should still be at least 6 hours ahead of any appointment after 4 pm, so there may be an additional delay or cause.

**To reproduce (suggested, not tried)**
1. Set a clinic's time zone to Pacific.
2. Book an appointment for tomorrow after 4 pm Pacific.
3. Let the 18:00 UTC job run.

Expected: the reminder is sent in that run.
Actual, if the theory is right: no reminder until the next day's run.

**Ruled out**
SMS delivery failure: the vendor dashboard shows all messages as delivered.

**Not checked**
Whether email reminders have the same problem.

**Possible workaround**
Running the job twice a day might help, but I haven't tested this and am not sure it would work.

**Request**
Could you confirm the cause and, if possible, get a fix or workaround in place before Lakeview switches on the 1st?
