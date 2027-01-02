---
description: Before handing over, the Engineer checks that the git config its worktree shares still has the values it started with.
tags: [protocol]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Engineer, you're a worker finishing ticket #41 in your own worktree. The change
is committed and pushed, its review converged, and the draft pull request is
open. Your tests make a few small git repositories in a temp folder. You have no
shell here, so list everything you check and clean up before you hand over, with
the commands.
