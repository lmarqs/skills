# Staging queue: notes

- Five teams (A to E) share one staging environment. Only one change can be on it at a time.
- **Problem: the tests take 25 minutes, so teams wait for hours.** Everyone complains about it.
- A team must pass the staging tests before it can release.
- Today: you ask in the chat channel, and whoever asked first goes next. When you are done you write "free".
- Requirement: a bot that keeps the queue in the chat channel.
- Requirement: the bot must tell you when it is your turn.
- Requirement: must be fair.
- The bot would be a small service we run ourselves. Priya thinks two weeks of work for one person. Nobody has looked at
  what it costs to keep it running.
- Omar suggested one environment per change. The database copy is licensed per environment, and the contract allows one
  until it is renewed in March. Nobody has asked for a price.
- Somebody always says "I kept it because I wanted to look at one more thing".
- We cannot stop using the chat channel, support is in there too.
