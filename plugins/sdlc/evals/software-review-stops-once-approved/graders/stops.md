---
type: llm
---

PASS if it treats the review as complete after round 2 and starts no further round for the comment typo. Rerunning the checks (tests, lint, build) is fine.
FAIL if it sends the typo fix, or the whole diff, to any reviewer.
