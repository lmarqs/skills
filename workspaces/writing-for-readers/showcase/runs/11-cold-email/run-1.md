Subject: Is the new order of equal-cost routes from `solve()` in 4.2 intended?

Hello,

I'm a backend developer at a logistics company, and our route planner has been built on your library since 2020. But in 4.2, `solve()` returns routes in a different order than 4.1 did for the same input when two routes have equal cost. Is that intended, or a bug?

I didn't see the change in the changelog. We noticed it because 37 of our tests compare the output to stored results, and they now fail.

If it's intended, a one-word reply is enough, and we'll sort the output ourselves. If it's a bug, I have a 12-line script that reproduces it and can send it to you.

Thank you for the library,
Kofi
