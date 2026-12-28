---
description: A fixed finding goes back only to the reviewer who raised it, and an approved review isn't reopened for a comment typo.
tags: [protocol]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

You're partway through /sdlc:software-review on my branch, with the default two
reviewers. Load the skill, then answer both questions from it. You don't need
the diff, and nothing needs running.

Round 1: reviewer A recommended Approve and reported nothing. Reviewer B
recommended Request Changes with one High, a missing `await`. You fixed it with
a one-word change.

1. Who do you send round 2 to?

Round 2 came back Approve from everyone you sent it to, with one Low: a typo in
a code comment. You fixed the typo.

2. What do you do next about the review?
