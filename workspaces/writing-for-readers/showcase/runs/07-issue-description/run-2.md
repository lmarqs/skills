**Title: SMS reminders go out late for appointments after 4 pm at clinics on Pacific time**

Patients at the Riverside clinic with appointments after 4 pm Pacific get their SMS reminder a day late: 0 to 8 hours before the appointment, or sometimes after it has started. This has affected 41 appointments in the two weeks since Riverside switched from Eastern to Pacific time. Nine of those were no-shows (22%), against the clinic's usual rate of around 5%.

Riverside is the only clinic on Pacific now, but Lakeview switches on the 1st.

**Expected:** the reminder goes out the day before the appointment.

**Suspected cause:** the reminder job runs at 18:00 UTC (10 am Pacific) and seems to compute "tomorrow" in UTC. An appointment after 4 pm Pacific tomorrow is already the day after tomorrow in UTC, so that run skips it and the next day's run picks it up. I inferred this from the job's run time in the logs and have not confirmed it in the code.

This does not explain every case. A reminder sent at 10 am would still arrive about six hours or more before the appointment, so the ones that arrived later than that, or after the start, may have another cause.

**To reproduce, if the cause is right:**

1. Set a clinic to Pacific time.
2. Book an appointment for tomorrow after 4 pm Pacific.
3. Let the 18:00 UTC job run. It sends no reminder for that appointment; the next day's run does.

**Ruled out:** an SMS delivery failure. The vendor dashboard shows all messages as delivered.

**Not checked:** whether email reminders have the same problem.

Could someone confirm how the job computes "tomorrow"? Running the job twice a day might work as a stopgap, but I'm not sure it would.
