**Title: Reminders arrive late for appointments after 4 pm at clinics on Pacific time**

Patients at the Riverside clinic get no day-before SMS reminder for appointments after 4 pm Pacific. The reminder goes out a day late instead: 0 to 8 hours before the appointment, or sometimes after it has started.

**Impact:** 41 appointments were affected in the last two weeks, and 9 of them (22%) were no-shows, against the clinic's usual rate of around 5%. Riverside is the only clinic on Pacific now, but Lakeview switches on the 1st.

**Likely cause (from the logs, not confirmed in the code):** the reminder job runs at 18:00 UTC to send reminders for the next day, and I think it computes "tomorrow" in UTC. 4 pm Pacific is midnight UTC, so a later appointment falls on the following UTC day and is left for the next day's run. Riverside moved from Eastern, which every other clinic uses, to Pacific two weeks ago.

**Doesn't fit yet:** the next day's run is at 10 am Pacific, which should still be at least 6 hours before these appointments. The UTC date alone therefore doesn't explain the reminders that arrived later than that.

**To reproduce (not tried yet):**

1. Set a clinic to Pacific time.
2. Book one appointment for tomorrow before 4 pm Pacific and one after.
3. Run the reminder job at 18:00 UTC. If the cause is right, only the earlier appointment gets a reminder.

**Checked:** the SMS vendor's dashboard shows all messages as delivered, so a delivery failure is unlikely.

**Not checked:** whether email reminders have the same problem.

Running the job twice a day might work as a stopgap, but I haven't tested it. Can you confirm how the job computes "tomorrow", and whether a fix or a stopgap can be in place before Lakeview switches on the 1st?
