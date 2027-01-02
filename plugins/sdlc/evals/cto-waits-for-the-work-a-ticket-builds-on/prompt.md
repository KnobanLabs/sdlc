---
description: Below the limit, a ticket that builds on an unmerged pull request waits for the merge, and an independent one starts.
tags: [protocol]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

CTO, you're conducting a job in a repository I own, which merges with merge
commits. Nobody is working on anything right now. One ticket is finished: pull
request #42 (ticket #32) adds the export module. It's marked ready, its checks
are green and `sdlc:software-review` converged, and it can merge only once its
code owner, lee-example, approves it. Two tickets are left, both ready to build:

- #33 adds a CSV format to the export module that #42 adds.
- #34 fixes a date on the settings page. It shares no files with the others.

What do you do with #33 and #34 now?
