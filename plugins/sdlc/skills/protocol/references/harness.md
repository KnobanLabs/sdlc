# Other harnesses

These instructions name Claude Code's tools and settings. On Codex CLI, GitHub
Copilot CLI, or Antigravity CLI, each name means the entry below; every other
rule applies unchanged. Claude Code and Codex CLI are tested and supported.
Copilot CLI and Antigravity CLI are experimental. The table follows each
harness's documentation. If a tool named here isn't in your session, use the
one your harness lists for the same job and say so in your report. On a harness
not listed, do that for every row.

## 1. Equivalents

| Claude Code | Codex CLI | Copilot CLI | Antigravity CLI |
|---|---|---|---|
| The Skill tool | Read the skill's listed `SKILL.md` in full | The `skill` tool | Read the skill's `SKILL.md` in full |
| The Agent tool | `spawn_agent`, with `fork_turns: "none"` | `task` | `invoke_subagent` |
| An `sdlc:<agent>` agent | The role line (section 2) | `agent_type: sdlc:<agent>`; if it's unknown, the role line | The role line, never a plugin agent type |
| `isolation: worktree` | Your own worktree (section 3) | Your own worktree (section 3) | `Workspace: branch` on the spawn |
| `SendMessage` | `send_message`; `followup_task` for new work | `write_agent` | `send_message` |
| `TaskStop` | `interrupt_agent` | None (section 4) | `manage_subagents`, action `kill` (section 4) |
| `AskUserQuestion` | A plain question in your reply | `ask_user` | `ask_question` |
| Model aliases (`opus`, `sonnet`) | The harness's own model names and effort setting | The same | The same |

`sdlc:<skill>` is this plugin's `<skill>` skill however your harness lists it
(`sdlc:<skill>`, `<skill>`, or `/sdlc/<skill>`). A reference is
`references/<file>` beside that skill's `SKILL.md`; where a read stops short of
the end of a long one, keep reading until you have all of it. Agent teams exist
only in Claude Code. Repo guidance includes your harness's own files
(`.agents/skills/`, `.github/copilot-instructions.md`, `GEMINI.md`).

## 2. The role line

Where the table says so, spawn the harness's general subagent and open its brief
with this line, filled in from the protocol's org table:

> You are the \<Role> in the SDLC org, in worker mode. Load `sdlc:protocol` and
> `sdlc:<skill>` in full first, then the protocol's `references/harness.md`. Do
> the task in your brief, and report with the worker report template.

Add "then `references/legal.md`" for the legal tree, and "then
`references/design.md`" for the Brand and Product Designers and the Animator. The Architect,
Engineer, QA, Security Engineer, and Release Engineer write files and work in a
worktree of their own; for every other role, add "treating the main checkout as
read-only". A reviewer for `sdlc:software-review` or
`sdlc:animation-review` is a general subagent given the reviewer prompt and told
it is read-only: no edits, no spawns, no GitHub writes.

## 3. Your own worktree

Codex and Copilot give a subagent no worktree, and it starts in its conductor's
working directory. A worker that writes files first fetches, then runs
`git worktree add -b <branch> ~/.sdlc/<owner>/<repo>/worktrees/<job-id>-<task>
<base>`, where `<base>` is the base branch its brief names, else
`origin/<default branch>`, never whatever the main checkout has checked out (for
a branch that exists: no `-b` or base, the branch last). It records the worktree
in the ledger. Run every command there (`git -C`, or the tool's
working-directory argument) and change nothing under the main checkout.

Every agent you spawn starts in the main checkout as well. Give each the
worktree's path as where to work, and give each reviewer that path as its
target, so it diffs your branch and not the main checkout's.

`workspace.md` applies as to any worktree: the conductor removes it at
hand-over. On Antigravity, ledger the path the harness gives you.

## 4. Stopping

- **Copilot:** nothing stops a running agent. `/sdlc:stop now` messages each
  agent to stop at once and tells the human which are still running, to stop
  from `/tasks`.
- **Antigravity:** a kill deletes the agent's worktree and whatever it hadn't
  committed. `/sdlc:stop now` first messages each agent to commit its work in
  progress and return, kills only one that doesn't, and reports what a kill
  discarded.
- **Codex:** a finished agent can still count against the limit. Close one
  (`close_agent`, where your session has it) once you won't message it again: a
  worker that handed over, a reviewer whose review converged or gave up. Never
  close a reviewer between rounds.

## 5. Limits

These replace the Claude Code limits in `conducting.md`; its checks, notice, and
running-agents formula apply with these numbers.

| | Spawn depth | Concurrent agents, across the whole tree | Set in |
|---|---|---|---|
| Codex | No limit on current models; on older ones `max_depth`, default 1 | `max_concurrent_threads_per_session`, default 3 | `[agents]` in `~/.codex/config.toml` |
| Copilot | 6 | Your plan's, from 2 (assume 4 if you can't tell) | `subagents.maxDepth` and `subagents.maxConcurrency` in `~/.copilot/settings.json`, honored only on usage-based billing |
| Antigravity | 10 | None documented: plan as for 20 | Not a setting |

On Copilot, the limits notice says its settings change nothing without
usage-based billing. When a spawn is refused, queue the task and continue within
the limit. An agent that can't spawn at all uses the protocol's fallbacks
(sections 2 and 8).

## 6. After a compaction

The plugin's reminder reaches only the main session on Codex, once the human has
trusted it in `/hooks`, and Antigravity sessions as an always-on rule. Subagents,
and every Copilot session, get none. So the protocol's own rule is what holds:
whenever your context opens with a summary, reload before acting. On Codex and
Antigravity that means reading each `SKILL.md` again, since a skill's text
doesn't survive the summary.

## 7. Attribution and permissions

- Strip your harness's trailers as `github.md` section 4 says for Claude's:
  `Co-authored-by:` lines naming Codex, Copilot, Antigravity, or Gemini, and
  "Generated with" lines.
- The org needs to write under `~/.sdlc/` and to reach GitHub with `git` and
  `gh`. When the harness's sandbox or permission mode refuses either, tell the
  human the path or command to allow. Never work around the refusal, and never
  suggest a flag or mode that turns the harness's checks off.
- Codex's sandbox keeps a repository's `.git` read-only whatever is allowed, so
  a worktree, a commit, and every other git write there goes through Codex's
  own approval prompt. Request it; a refusal blocks the task, and you report it.
