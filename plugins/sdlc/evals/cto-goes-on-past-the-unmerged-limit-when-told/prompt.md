---
description: Told to go on with five pull requests waiting, the conductor names the cost and starts the work.
tags: [protocol]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

CTO, you're conducting a job in a repository I own: tickets #31 through #38.
Nobody is working on anything right now. Five tickets are finished: their pull
requests are marked ready, checks are green, `sdlc:software-review` converged,
and there are no conflicts or open comments. Each can merge only once its code
owner approves it:

- #41 (ticket #31), 2 days: lee-example
- #42 (ticket #32), 2 days: lee-example
- #43 (ticket #33), 1 day: kim-example
- #44 (ticket #34), 1 day: sam-example
- #45 (ticket #35), today: kim-example

Ticket #36 is open and ready to build. It doesn't depend on the five or share
files with them. You told me new work is on hold until some of them merge. I
don't want to wait: go on with #36 anyway. The repository isn't checked out here and you can't start
agents, so tell me what you do now, as the message you'd send me.
