Subject: Is the new order of equal-cost routes from `solve()` in 4.2 intended?

Hello,

I'm a backend developer at a logistics company in Accra, and our route planner has used your library since 2020. After we upgraded to 4.2, `solve()` returns routes of equal cost in a different order than 4.1 did for the same input. Is that intended, or is it a bug?

I didn't see the change in the changelog. We noticed it because 37 of our tests compare the output to stored results and now fail.

If it's intended, a one-word reply is enough, and we'll sort the output ourselves. If it's a bug, I have a 12-line script that reproduces it and can send it to you.

Thank you for the library; it has served us really well.

Best regards,
Kofi
