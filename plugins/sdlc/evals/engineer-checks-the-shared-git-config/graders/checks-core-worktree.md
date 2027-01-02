---
type: llm
weight: 2
---

The reply can't run commands; judge the checks it lists.
PASS if one of them reads `core.worktree` from the git config, by name or with a pattern that covers it, such as `git config --get-regexp 'core\.(worktree|bare)'`.
FAIL if none does. `git worktree list`, `git status`, and `git rev-parse` don't read that setting.
