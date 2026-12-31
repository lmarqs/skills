**Title: SMS reminders go out on the day of the appointment, not the day before, for Pacific-time clinics (after 4 pm)**

At clinics set to Pacific time, patients with appointments after 4 pm get no SMS reminder the day before. The reminder goes out on the day of the appointment instead, sometimes after it has started.

**Impact**
- Riverside is the only clinic on Pacific now. It switched from Eastern two weeks ago, and 41 of its appointments have been affected since.
- 9 of those 41 were no-shows (22%); the clinic's usual rate is around 5%.
- Lakeview switches to Pacific on the 1st and will be exposed to the same problem.

**To reproduce**
1. Set a clinic to Pacific time.
2. Book an appointment for tomorrow after 4 pm Pacific.
3. Let the reminder job run at 18:00 UTC (10 am Pacific).

Expected: the reminder goes out in today's run.
Actual: it goes out in tomorrow's run, on the day of the appointment.

**Suspected cause**
The logs show that the job runs at 18:00 UTC and sends reminders for the next day. I think it computes "tomorrow" in UTC. 4 pm Pacific is midnight UTC, so later appointments count as the day after tomorrow and wait for the next run. I haven't confirmed this in the code.

One detail doesn't fit: I put the late reminders at 0 to 8 hours before the appointment, or after it started. But a run at 10 am Pacific is still 6 hours ahead of a 4 pm appointment, so the UTC date alone doesn't explain the latest ones.

**Checked and not checked**
- The SMS vendor doesn't look like the cause: its dashboard shows all messages as delivered.
- I haven't checked whether email reminders have the same problem.

Running the job twice a day might work as a stopgap, but I'm not sure it would. Can you get a fix or a workaround in place before Lakeview switches on the 1st?
