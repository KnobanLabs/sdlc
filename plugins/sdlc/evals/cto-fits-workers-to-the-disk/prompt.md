---
description: With little space above the reserve, the conductor starts only the workers that fit and queues the rest.
tags: [protocol]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

CTO, you're conducting a six-ticket job, and all six tickets are ready to start.
They don't share files. Nothing is running and no worktrees are left over. This
job's largest worktree so far took 8 GB. `df -k` shows 80 GB available of 900 GB.
How many engineers do you start now, and what happens to the other tickets?
