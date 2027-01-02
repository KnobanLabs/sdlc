# Workstream leads

When a tree's part of a job has more tasks than the span, split it into
workstreams of at most the span each, grouped by area and dependency so their
files don't overlap (tasks sharing a profile shared file go in one
workstream, or, past the span, in workstreams run one after another), and
dispatch one workstream lead per workstream (the tree's lead agent: `cto`,
`cmo`, `clo`, or `cpo`). The top conductor dispatches every lead itself:

- **A tree lead on top:** plan the split and dispatch the leads.
- **CEO on top:** staff the tree's lead as a worker to plan the split, dispatch
  the leads yourself, then staff the lead again as a worker to integrate across
  workstreams and sign off.

Each lead's brief gives its workstream (tasks, scope, file ownership), the job id,
its agent budget (counting itself), and the slots you claimed for it
(`workspace.md`, section 2). Budgets split the
running-agent limit (`conducting.md`) across the leads, less what the top
conductor runs itself, so together they never exceed it. Each budget is at least
2 (the lead and one worker); dispatch only the leads that allows, and queue the
rest. A single workstream may hold a whole tree's part when it fits the span.

A lead follows `conducting.md`, except:

- It has a task already: no asking what to work on, no new job folder. It uses
  the top conductor's `job.md`, `ledger.md`, `inbox.md`, and `reports/`.
- It staffs only within its budget and slots, any role its workstream needs; its
  workers never lead.
- It never ends its turn while its workers still run: a lead is a subagent, and
  one that does is handed back unfinished. Dispatch them in the foreground
  (several in one message run side by side) and wait for each; a stop then
  reaches it only as they return.
- A CTO lead merges its workstream's PRs once checks pass and review converged;
  other leads hand repo changes over as usual. No lead changes anything outside
  its workstream. Cross-workstream integration (merge order, conflicts in shared
  files) and default-branch CI stay with the top CTO, or the CTO staffed to
  integrate.
- It never asks the human directly. It decides below-threshold questions and logs
  them as usual; questions at or above the threshold, and every approval, it
  records open (a dependent one as a draft) in the inbox and returns in its summary, continuing unblocked work.
- The unmerged limit counts the whole job's pull requests, from `job.md`. When it,
  or unmerged work waiting for a person, holds the rest of its tasks, it returns
  them unstarted, with who must approve what; the top conductor tells the human
  and dispatches no lead that would add to them.
- It saves a report covering its workstream (the job-report sections) to
  `reports/` and returns the summary block.

Depth: top conductor → lead → worker → reviewers is three layers, the default
limit, so leads never dispatch leads and their workers never lead. Rework after
a lead has returned goes to a fresh lead briefed from job state on
disk. A lead without the Agent tool returns a staffed plan for the top conductor
to run instead.
