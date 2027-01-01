Subject: Question

Hello,

My name is Kofi and I am a backend developer at a logistics company in Accra. I have been programming for about eight years, mostly in Python, and I have been a big fan of your work for a long time. I first came across your library in 2020 when we were building our route planner and it has been really great for us. Recently we have been upgrading our systems and moved to version 4. I wanted to reach out because we noticed something. In version 4.2 the `solve()` function returns routes in a different order than 4.1 for the same input when two routes have equal cost. Our tests compare the output to stored results so 37 of them fail now. I looked at the changelog and didn't see it mentioned. I'm not sure if this is intended or a bug. I have a 12-line script that reproduces it. If it is intended we'll just sort the output ourselves. Sorry to bother you and thanks so much for all your hard work on this amazing project!

Best regards,
Kofi
