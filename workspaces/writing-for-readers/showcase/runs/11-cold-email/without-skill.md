Subject: solve() orders equal-cost routes differently in 4.2 than in 4.1: intended?

Hello,

In version 4.2, `solve()` returns routes in a different order than 4.1 for the same input when two routes have equal cost. Is this change intended, or is it a bug?

I didn't see it mentioned in the changelog. We noticed because our tests compare the output to stored results, and 37 of them now fail.

If it's intended, we'll just sort the output on our side. If it's a bug, I have a 12-line script that reproduces it and can send it to you.

We've used your library in our route planner since 2020, and it has been great for us. Thank you for your work on it.

Best regards,
Kofi
Backend developer at a logistics company in Accra
