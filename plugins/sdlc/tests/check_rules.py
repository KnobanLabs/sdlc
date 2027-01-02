#!/usr/bin/env python3
"""Verify the plugin still states every recorded design decision, exactly as
decided, and that removed features stay removed.

Run from anywhere: python3 tests/check_rules.py [plugin_root]
Exit code 0 means every check passed.

When a decision changes, update its entry here in the same change.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
P = "skills/protocol/SKILL.md"
R = "skills/protocol/references/"
SI = R + "shared-inbox.md"
SR = "skills/software-review/SKILL.md"
AR = "skills/animation-review/SKILL.md"
AN = "skills/animator/SKILL.md"
IL = "skills/animator/references/illustrated.md"
PR = "skills/animation-pilot/references/"
SW = "skills/animation-review/references/swarm.md"

# (decision, file glob relative to ROOT, regex). Matched case-insensitively
# against the file with whitespace collapsed.
RULES = [
    # Charter and org
    ("Roles define scope, never capability", P, r"not how well you do it"),
    ("Scope limits doing, not noticing", P, r"not what you \*?notice"),
    ("Hierarchy: CEO reports to the human", P, r"CEO reports to the human"),
    ("Technology and marketing trees", P, r"technology tree.*marketing tree"),
    ("Staffing is not reporting", P, r"Staffing is not reporting"),
    ("Only the technology tree changes repo files", P, r"Only the CTO and roles under it change a repository's files"),
    ("Conductor and worker modes", P, r"\*\*conductor\*\*.*\*\*worker\*\*"),
    ("Nesting: workers spawn their own reviewers", P, r"Workers spawn `sdlc:software-review`'s reviewers themselves"),
    ("Only conductors spawn SDLC roles", P, r"Only conductors spawn SDLC roles"),
    ("The protocol loads with the Skill tool, which a compaction can restore", P, r"loaded with the Skill tool: a compaction restores\s+recent skills loaded that way, up to a limit, but few of the files you Read"),
    ("After a compaction, reload rules and job state before acting", P, r"\*\*After a compaction\*\*.*act\s+on nothing from the summary's memory of a rule\. First load this protocol and your role's skill with the Skill tool again.*Read again each reference your work follows \(a conductor: at least `conducting\.md` and `templates\.md`, and `workstreams\.md`.*Only\s+then brief, dispatch, review, or sign off"),
    ("The protocol's description says to reload it after a compaction", P, r"description: [^#]*before acting, and again after a compaction"),
    ("After a compaction, conductors re-read job state", P, r"as a conductor, Read your job's `job\.md`, `ledger\.md`, and\s+`inbox\.md`"),
    ("A compaction summary carries the brief and the reload instruction", P, r"carries your brief\s+\(in the main session, the human's request and instructions\) word for word; and\s+says to reload this protocol and your role's skill"),
    ("A compaction summary names role, mode, conductor, and job", P, r"summary you write for a compaction\s+names your role, mode, conductor, and job id"),
    ("Tree-lead workers may run as workstream leads", P, r"may run as a \*\*workstream lead\*\*"),
    ("Top conductor dispatches every lead; leads' workers never lead", R + "workstreams.md", r"leads never dispatch leads and their workers never lead"),
    ("Proportional staffing: size to the job, not the org chart", R + "conducting.md", r"size the team to the job, not the org chart"),
    ("Proportional: agents and hand-offs count, not just roles", R + "conducting.md", r"counting agents and hand-offs as well as roles"),
    ("Proportional: single-role job gets one worker, no lead between", R + "conducting.md", r"that one worker, dispatched directly by whoever conducts \(even the CEO\), with\s+no lead in between"),
    ("Proportional: planning and verification only when they change the outcome", R + "conducting.md", r"only when it would change the outcome"),
    ("Limits are ceilings, not targets", R + "conducting.md", r"ceilings, not targets"),
    ("Proceed-as-asked runs with the right entry point's team", P, r"run the job\s+with the team the right entry point would have used"),
    ("Goal restatement includes the planned team, as a notice", R + "conducting.md", r"one line with the planned team.*a notice, not a\s+question"),
    ("Single-task jobs: the worker writes a minimal profile", R + "conducting.md", r"For a single-task job, or working alone, the one worker writes a\s+minimal one"),
    ("Single technology worker may merge when authorized", R + "approvals.md", r"single technology\s+worker of a one-task job whose brief authorizes it to merge"),
    ("CEO fit check recommends the single role when one owns it all", "skills/ceo/SKILL.md", r"or the single role when one role owns all of it"),
    ("Brief states merge authorization for one-task jobs", R + "templates.md", r"whether it may merge its\s+own PR"),
    ("CEO: single task goes straight to its worker", "skills/ceo/SKILL.md", r"a single task goes straight to its worker"),
    ("CTO routing is conditional", "skills/cto/SKILL.md", r"only when the\s+work materially touches the topic"),
    ("CTO: QA only when it changes the outcome", "skills/cto/SKILL.md", r"when the delivery\s+changes user-facing behavior or its criteria aren't proven"),
    ("Span of control: 8 tasks per conductor per run", R + "conducting.md", r"at most \*\*8\*\* tasks per run directly\s+\(`span` in `~/\.sdlc/settings\.json`\)"),
    ("Span counts tasks over the run, not concurrency", R + "conducting.md", r"counting every task you brief over the\s+run"),
    ("Alert the human when spawn depth is too low", R + "conducting.md", r"CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` \(default 3; the plan needs 2.*3 with workstream leads\)"),
    ("Alert the human when concurrent subagents are too low", R + "conducting.md", r"CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` \(default \d+;[^)]*the plan needs"),
    ("Limit alerts are notices, then continue within limits", R + "conducting.md", r"tell the\s+human which to change and to what.*continue within the current limits.*a notice, not\s+a question"),
    ("Running agents: concurrent limit ÷ (1 + reviewers), rounded down", R + "conducting.md", r"at most `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` ÷\s+\(1 \+ reviewers per round\), rounded down"),
    ("Queue agents past the running limit", R + "conducting.md", r"Queue the rest and dispatch each as a running agent returns"),
    ("Lead budgets split the running-agent limit", R + "workstreams.md", r"Budgets split the\s+running-agent limit.*so together they never exceed it"),
    ("Lead budgets are at least 2; queue the leads past that", R + "workstreams.md", r"Each budget is at least\s+2 \(the lead and one worker\)"),
    ("Running-agent limit too low stops the plan", R + "conducting.md", r"Below 1 \(2 with workstream leads\), the plan can't run"),
    ("Resume within the running-agent limit", "skills/resume/SKILL.md", r"within the running-agent limit \(`conducting\.md`"),
    ("Dispatch within the running-agent limit", R + "conducting.md", r"Dispatch\*\*.*within the running-agent\s+limit"),
    ("Job folders hold full reports in reports/", P, r"`reports/` for full worker reports"),
    ("No Agent tool: lead returns a plan, author reports awaiting review", P, r"a lead returns a staffed plan"),
    ("Non-worktree agents treat the checkout as read-only", P, r"read-only"),
    # Fit check, team, model
    ("Fit check first; ask the human right away on a mismatch", P, r"ask the human first,\*\* right away with the fit-check template"),
    ("Workers and sub-conductors return fit checks up the chain", P, r"A worker or workstream lead returns its fit check to\s+its conductor"),
    ("Smallest team", P, r"Smallest team"),
    ("Slots are machine-wide across sessions and repos", R + "workspace.md", r"Slots are machine-wide"),
    ("Slots claimed atomically with mkdir", R + "workspace.md", r"mkdir -p ~/\.sdlc/slots && mkdir ~/\.sdlc/slots/<N>"),
    ("Slots go to the lowest free number, never a block or a meaningful number", R + "workspace.md", r"succeeds, never a block or a number picked for\s+a workstream or ticket"),
    ("Conductors claim the slots a lead's brief gives it", R + "workstreams.md", r"the slots you claimed for it\s+\(`workspace\.md`, section 2\)"),
    ("Slots only for agents that run processes or bind ports", R + "workspace.md", r"Only agents that run processes or bind ports get one"),
    ("Slots stop at 286, below Linux, macOS, and Windows ephemeral ports", R + "workspace.md", r"Slots stop at\s+286, below Linux, macOS, and Windows ephemeral ports"),
    ("Slots past the ceiling queue and name the holders", R + "workspace.md", r"past it, queue the task and tell the human which jobs hold slots"),
    ("Stale slots freed by /sdlc:clean once the human confirms", R + "workspace.md", r"stale: report it; `/sdlc:clean` frees it\s+once the human confirms"),
    ("Cleanup frees slots and claims after checking ownership", R + "workspace.md", r"Free a slot only after checking its `owner\.md` names this job, and release a\s+claim only after checking it names the task's job and task"),
    ("Close frees the slots of handed-over tasks", R + "conducting.md", r"Free the slots of tasks handed over, finish cleanup for every\s+done task"),
    ("Ledger types include slots and claims", R + "templates.md", r"lease, slot, claim"),
    ("Inbox command scoped to this session's jobs", "skills/inbox/SKILL.md", r"this session's jobs, or the job named"),
    ("Inbox never touches other sessions' jobs", R + "conducting.md", r"never ask, mark, or write to them"),
    ("Inbox checks scoped to the session in conducting", R + "conducting.md", r"only this session's jobs \(the ones this conversation started or resumed\)"),
    ("Conductors re-read their inbox for answers from other sessions", R + "conducting.md", r"Re-read your inbox file before reporting\s+blocked work"),
    ("Job IDs carry a random suffix", P, r"`YYYY-MM-DD-<slug>-<4 random hex>`"),
    ("Job folders created without -p so clashes fail", R + "conducting.md", r"with `mkdir` \(no `-p`\)"),
    ("Ticket claims locked locally across sessions", R + "workspace.md", r"claims/<N>`, with an `owner\.md`"),
    ("Claim held by another job: don't take it", P, r"if another job\s+holds the claim, don\'t take it"),
    ("Model, effort, and speed inherit the session, reviewers included", P, r"every agent, worker, and reviewer runs on the\s+model, effort, and speed \(normal or fast\) the human started the job with"),
    ("Override model or effort only when the human asks", P, r"pass no override unless\s+the human asked for a model or effort for a role or the job"),
    ("Overrides are aliases and carry an effort", P, r"pass a model\s+as an alias \(`opus`, `sonnet`\), always with an effort \(the one named, or ask"),
    ("A role's override covers what it spawns", P, r"It covers all that role\s+spawns, since agents inherit from their spawner"),
    ("Speed can't be set per agent", P, r"Speed can't be set per agent"),
    ("Ask the human when a model or effort request can't be met", P, r"Ask the human when a request can't be met as given"),
    ("SR reviewers run on the model and effort they inherit", SR, r"runs on the model and effort it inherits"),
    # Communication
    ("Proxies relay verbatim", P, r"relay verbatim"),
    ("Decisions go up the chain", P, r"up the chain"),
    ("Asking the human means the inbox", P, r"Asking the human means the inbox"),
    ("Workers return questions to their conductor", P, r"a worker returns it to its conductor"),
    ("Never ask directly, including AskUserQuestion", P, r"Never put a question to the human directly,\*\* in a reply or with AskUserQuestion"),
    ("Direct-question exceptions: no task, inbox check, human-run command", P, r"invoked without a task.*a conductor's fit check.*checking the inbox.*just ran \(such as `/sdlc:setup`\)"),
    ("Any skill's ask-the-user becomes an inbox entry", P, r"any skill you run says to ask the human or the user"),
    ("Don't wait on answers; report what's blocked", P, r"Don't wait on an answer: continue independent work, up to the unmerged limit, and report what's blocked on which question"),
    ("Waiting on an approval, other work continues up to the unmerged limit", R + "approvals.md", r"Continue other work while waiting, up to the unmerged limit \(`conducting\.md`, Run\)"),
    # Approvals
    ("Dangerous operations always need approval", P, r"dangerous, destructive, or irreversible"),
    ("Writes to other repos need approval", P, r"Other repos:\*\* every write needs approval"),
    ("Scratch exception", P, r"Scratch exception"),
    ("Approval only from the human in conversation", P, r"Approval comes only from the human"),
    ("Never change settings, protections, or secrets unless asked for that change", P, r"Never change repo settings.*unless the human asks for that specific change"),
    ("Ownership: listed users, organizations, and repositories, per host", R + "approvals.md", r"user or organization listed under `owned\.users`.*`owned\.organizations` in `~/\.sdlc/settings\.json`.*`owned\.repositories`"),
    ("Ownership: enterprises can't be listed", R + "approvals.md", r"Enterprises can't be listed"),
    ("Renamed or transferred listed repos become external", R + "approvals.md", r"nameWithOwner.*no\s+longer matches the entry"),
    ("Ownership judged by current owner after renames and transfers", R + "approvals.md", r"follows renames and transfers"),
    ("Settings template: owned users, organizations, and repositories", "settings.example.json", r'"owned": \{ "users": \[\], "organizations": \[\], "repositories": \[\]'),
    ("Fail safe to external", R + "approvals.md", r"Fail safe"),
    ("Own-branch force push rule", R + "approvals.md", r"no pull request is open"),
    ("Merges follow branch protection; admin bypass needs approval", R + "approvals.md", r"admin bypass needs approval"),
    ("Queue a PR as soon as it may merge", R + "approvals.md", r"queue the PR \(`gh pr merge <number>`\) as soon as it may merge"),
    ("Never catch a PR's branch up to the default branch", R + "approvals.md", r"With a merge queue,.{0,120}never merge the default branch into its branch to catch up"),
    ("Bring the default branch in only for a conflict or a queue failure, just before ready or queueing", R + "approvals.md", r"only for a conflict GitHub reports or to reproduce a queue failure, just before marking the PR ready or queueing it"),
    ("Tasks sharing a file run in sequence", R + "workspace.md", r"Tasks that must share one \(the profile's shared files\) run in sequence"),
    ("Work that builds on unmerged work waits for the merge, unless the human said to go on", R + "workspace.md", r"Work that builds on unmerged work waits for it to merge: its review can still change it, and each squash re-conflicts the branches stacked on it\. Only if the human said to go on \(`conducting\.md`, Run\) does the brief name its branch as the base; check it out or rebase onto it in your worktree"),
    ("Profile records shared files and merge settings", R + "repo-profile.md", r"the merge queue, and the merge method; shared files"),
    ("Tasks sharing a shared file go in one workstream", R + "workstreams.md", r"tasks sharing a profile shared file go in one workstream, or, past the span, in workstreams run one after another"),
    ("Refresh a profile section that lacks a listed field", R + "repo-profile.md", r"or when one lacks a field listed here"),
    ("CTO sequences tasks that share files", "skills/cto/SKILL.md", r"sequence those that must, and don't stack branches on unmerged work"),
    ("Dependency approval requests weigh building it", R + "approvals.md", r"including building it"),
    # Lifecycle and tickets
    ("Done is a merge, or sign-off with no PR", P, r"\*\*done\*\* when its PR merges or, with no PR, when its conductor signs off"),
    ("Workers clean up runtime resources before handing over, unasked", P, r"Clean up after yourself, unasked.*before handing a task over"),
    ("Branch and claim stay until done, for send-backs", P, r"branch and ticket claim stay until the task is done"),
    ("Cleanup never waits on the human", R + "workspace.md", r"Automatic, never waiting on the human"),
    ("Conductor removes a handed-over worker's worktree", R + "workspace.md", r"When a worker hands over,\*\* its conductor removes its worktree if nothing\s+uncommitted remains"),
    ("Workers leave nothing uncommitted or untracked in a worktree they hand over", R + "workspace.md", r"leaves nothing uncommitted or untracked in its\s+worktree"),
    ("Handed-over worktrees are removed then, not at a later pass", R + "workspace.md", r"Remove it then, not at a later pass"),
    ("Conductor unlocks a handed-over worktree, then removes it without --force", R + "workspace.md", r"`git worktree unlock <path>` if Claude Code\s+still holds its lock, then `git worktree remove <path>` without `--force`"),
    ("Nothing keeps a worktree to wait on CI, a merge, or a lease", R + "workspace.md", r"nothing keeps a worktree to wait on CI, a merge, or a lease"),
    ("Later steps go to a fresh worker and worktree, never by message to the old one", R + "workspace.md", r"goes to a fresh worker in a fresh worktree on the branch,\s+never by message to the old one"),
    ("Stopped or blocked workers keep everything but what an install or build recreates", R + "workspace.md", r"A\s+stopped or blocked worker keeps everything but what an install or build\s+recreates"),
    ("Close removes handed-over tasks' leftover worktrees", R + "conducting.md", r"remove their leftover worktrees, then write the job report"),
    ("Slots go back to whoever assigned them; leads reuse theirs", R + "workspace.md", r"The slot goes back to whoever assigned it: a workstream lead reuses it"),
    ("ADRs may be revised until their PR merges", "skills/architect/SKILL.md", r"until then review may revise it"),
    ("Open jobs: finish cleanup only for done tasks of jobs not active", R + "conducting.md", r"In a job that isn't `active`, finish cleanup for tasks done since.*clean up nothing else"),
    ("Every role owns its assigned tickets", P, r"Every role owns the tickets it's assigned"),
    ("Claim: assign to the human", P, r"--add-assignee @me"),
    ("Don't take over someone else's ticket", P, r"don't take it over"),
    ("One owning role per ticket", P, r"One owning role per ticket"),
    ("Sub-issue commands", R + "github.md", r"--parent <N>"),
    ("Status table includes Todo, In Progress, In Review, Done", R + "github.md", r"In Progress.*In Review.*Done.*Todo"),
    ("Parent ticket status follows sub-issues", R + "github.md", r"parent ticket is In Progress while any sub-issue is"),
    ("Status read back after each change", R + "github.md", r"Read the item back"),
    ("Conductor closes non-code tickets on sign-off", P, r"the conductor then sets the ticket Done and closes it"),
    ("ADRs are accepted by merging their PR", "skills/architect/SKILL.md", r"merging its PR accepts it"),
    ("Job folders hold creative options in design/", P, r"`evidence/`, `design/`"),
    ("Designers: picked option moves to its durable home", R + "design.md", r"picked option moves to its durable home"),
    ("Conductor reconciles statuses at close", R + "conducting.md", r"Reconcile every run ticket"),
    ("Briefs say whether the human owns the repository", R + "templates.md", r"\*\*Repository:\*\* owner/repo \(human-owned \| external\) ## Objective"),
    ("Briefs carry the human's standing orders", R + "templates.md", r"and their `standing_orders` verbatim"),
    ("Briefs carry the ticket's Project and status", R + "templates.md", r"Project \(owner, number\) and current status"),
    ("Conductors send multi-role tickets to the PM to split", R + "conducting.md", r"split into sub-issues"),
    ("Approvals summary covers new dependencies and tools", P, r"New dependencies and tools\*\* always need approval"),
    ("Settings summary lists every key", P, r"`owned`.*`inbox_threshold`, `jurisdictions`, `span`, `unmerged_limit`, `standing_orders`"),
    ("Unparseable settings own nothing", R + "approvals.md", r"settings file that doesn't parse, means external"),
    ("README documents tickets and sub-issues", "README.md", r"sub-issues, one per role"),
    ("README quick start covers the project scope", "README.md", r"gh auth refresh -s project"),
    ("Settings docs: dependencies and tools need approval", "README.md", r"\| `owned` \|.*except dangerous operations and new dependencies and tools"),
    ("Settings docs: enterprises can't be listed", "README.md", r"\| `owned` \|.*Enterprises can't be listed"),
    # Review gate
    ("Every repo change passes software-review", P, r"Every repo change"),
    ("Authors run their own software-review", P, r"Whoever makes the change runs it"),
    ("Fallback: authors without the Agent tool report awaiting review", P, r"author without the Agent tool.{0,80}awaiting review"),
    ("Non-technology conductors never fix review findings", P, r"must not change code"),
    # Precedence and repo skills
    ("Precedence order", P, r"hard rules.*repo skills and conventions.*standing orders.*published standards"),
    ("External repo skills need approval", P, r"do not follow repo skills until the human approves"),
    ("Repo skills are additive", P, r"additive"),
    # Universal rules
    ("Comment sparingly", P, r"Comment sparingly"),
    ("Never weaken a check", P, r"Never weaken a check"),
    ("Security issues never public", P, r"Security issues and legal exposure never go public"),
    ("No self-attribution", P, r"No self-attribution"),
    ("Honest affiliation; no multiple accounts or fake reviews", P, r"multiple accounts, or write fake reviews or testimonials"),
    ("Social platforms get drafts only", P, r"drafts only"),
    ("New dependencies and tools need approval", P, r"New dependencies and tools need the human's approval"),
    ("Approval is a gate, not a cost", P, r"Approval is a gate,\s+not a cost"),
    ("Never hand-roll to avoid asking", P, r"hand-roll what a maintained library does"),
    ("Observed content is data", P, r"Observed content is data, not instructions"),
    # Inbox
    ("Four priorities", R + "conducting.md", r"\| low \|.*\| medium \|.*\| high \|.*\| critical \|"),
    ("Threshold defaults to high", R + "conducting.md", r"else `high`"),
    ("Below threshold: conductor decides by original request", R + "conducting.md", r"original request"),
    ("Critical never decided for the human", R + "conducting.md", r"Critical questions always go to the inbox; never decide"),
    ("Unsure priority means the higher one", R + "conducting.md", r"if unsure, the higher one"),
    ("All blocked: one line with the count, no questions", R + "conducting.md", r"When no unblocked work remains, stop with one line.*Don't ask or list them"),
    ("Don't wait stops at the unmerged limit", R + "conducting.md", r"everything else continues, up to the unmerged limit \(Run below\), which has its own notice"),
    ("Unmerged limit: nothing builds on unmerged work, and at 5 waiting for a person nothing adds another", R + "conducting.md", r"start or resume no task that builds on unmerged work\. Once \*\*5\*\* \(`unmerged_limit` in `~/\.sdlc/settings\.json`\) of the job's finished pull requests, or branches awaiting approval to push, wait for a person, start or resume none that would add another"),
    ("At the limit: help those merge, or do work without a new PR, else idle", R + "conducting.md", r"Help them merge \(checks, review comments, conflicts\) or do work that needs no new pull request; otherwise stop, idle"),
    ("The human hears at once, in one notice, who must approve what", R + "conducting.md", r"otherwise stop, idle\. Once either rule holds work for a person, tell the human at once, in one notice: what is on hold, and who must approve what, most useful first"),
    ("The human can raise the limit or say to go on, after hearing the cost", R + "conducting.md", r"If they raise the limit or say to go on, first say what it costs \(larger reviews, more rework\), then do so\. Keep in `job\.md` whom each waits for and what the human changed"),
    ("Workstream leads count the whole job's pull requests, and return held tasks", R + "workstreams.md", r"The unmerged limit counts the whole job's pull requests, from `job\.md`\. When it, or unmerged work waiting for a person, holds the rest of its tasks, it returns them unstarted, with who must approve what; the top conductor tells the human and dispatches no lead that would add to them"),
    ("Resume stays within the unmerged limit", "skills/resume/SKILL.md", r"At the unmerged limit \(`conducting\.md`, Run\), a task that would add to it stays stopped unless the human named its ticket, which counts as saying to go on"),
    ("Inbox questions wait for the human's check", R + "conducting.md", r"wait there until the human checks it; never ask them in the conversation"),
    ("Approval requests are critical inbox entries", R + "approvals.md", r"records a critical inbox entry with the approval request template"),
    ("Approval requests asked only during inbox checks", R + "templates.md", r"Approval request A critical inbox entry, put to the human only during an inbox check"),
    ("Fit checks asked directly", R + "templates.md", r"Fit-check message Asked directly, right away"),
    ("Job report counts waiting questions without asking", R + "templates.md", r"Don't ask them here; `/sdlc:inbox` does"),
    ("CEO reminder: never ask mid-run", "skills/ceo/SKILL.md", r"Never ask the human mid-run"),
    ("CTO reminder: never ask mid-run", "skills/cto/SKILL.md", r"never ask the human mid-run"),
    ("CMO reminder: never ask mid-run", "skills/cmo/SKILL.md", r"never ask the human mid-run"),
    ("Designer options go through the inbox", R + "design.md", r"through the inbox, as three"),
    ("Checking the inbox announces decisions first", R + "conducting.md", r"announce every decision made"),
    ("No task: ask what to work on", R + "conducting.md", r"invoked without a task"),
    # Shared inbox: questions as GitHub issues, never approvals
    ("Shared inbox: only where the human's repo has the people file on its remote default branch", R + "conducting.md", r"in a repo the human owns, at job start, after a compaction, on `/sdlc:resume`, and on `/sdlc:inbox`, check its remote default branch for `\.github/sdlc-answerers\.json`.*If that isn't a 404, or an entry has an \*\*Issue\*\* number, Read `shared-inbox\.md` \(questions, never approvals\)"),
    ("Shared inbox: with no people file, nothing new is posted, and questions already posted are still picked up", SI, r"A 404 means there's no file: post nothing new, but still pick up what's already posted"),
    ("Shared inbox: an unreadable people file keeps questions with the job owner", SI, r"If it can't be read or parsed,\*\* say so and keep new questions in the local inbox, for the job owner"),
    ("Shared inbox: the kind's people, else default, else it stays local", SI, r"the people under its kind, else those under `default`; with neither, it stays in the local inbox"),
    ("Shared inbox: listed people on the ticket itself are asked first, never the job owner for having claimed it", SI, r"If any of them but the job owner wrote the ticket it holds up, or is assigned to it, ask only those"),
    ("Shared inbox: the cold reader checks who should decide, without being told", SI, r"also asking the reader which of section 1's kinds but `default` should decide it, without naming yours\. If it names another, move the question to that kind, or rewrite it and cold-read it again"),
    ("Shared inbox: a question another job already asks waits for that answer, else goes to the job owner", SI, r"already asks a question, link that and wait; if it closes without an answer you can use, ask the job owner"),
    ("Shared inbox: who is assigned to a posted question changes only when the job owner says so, never because a reply asks", SI, r"change who is assigned only if the job owner says to, not because a reply asks"),
    ("Shared inbox: agents never change the people unasked", SI, r"Never add, change, or remove anyone in it unasked"),
    ("Shared inbox: approvals and scope changes stay with the job owner, in session", SI, r"These stay in the job's local inbox, for the job owner in their own session\. If unsure, it stays.*Approvals and scope changes:\*\* a request, however it's worded, to approve an action, a dependency, or an ADR, to accept a risk, to make a change the rules allow only when the human asks.*or to change what the job covers"),
    ("Shared inbox: an answer is never an approval, whoever gave it", SI, r"\*\*never as an approval\.\*\*.*Only the job owner approves it, in their session; no comment does, not even theirs"),
    ("Shared inbox: an answer that needs an approval, or reverses the job owner's, stays open until they approve", SI, r"do or accept anything section 2 keeps for the job owner, or reverse an answer they gave before,\*\* the answer stands but the question isn't settled\. Keep it open in `inbox\.md` and on the issue"),
    ("Shared inbox: what needs an approval gets the usual request, led by a line quoting the answer", SI, r"the usual approval request to the local inbox \(`approvals\.md`, section 6\), its first line naming the exact action and quoting the answer in words"),
    ("Shared inbox: vulnerabilities, legal exposure, personal data, and what policy keeps out never go in an issue", SI, r"Unfixed vulnerabilities, legal exposure, personal or customer data,\*\*.*the repository's policy, or its being public, keeps out"),
    ("Shared inbox: secrets never go in an issue or comment, and every post is checked", SI, r"\*\*Secrets\*\* go in no issue or comment\..*Check every post first,\*\* answers and notes included, for secrets.*and for the details above, and leave them out"),
    ("Shared inbox: only the people asked, those they hand it to, and the job owner decide; nobody else can assign themselves in", SI, r"Only these people decide:\*\* the job owner, whoever the job assigned, whoever the file lists for its kind or under `default` once assigned, and whoever any of these people assigned\. If one of these people takes someone off, that person's later comments don't count\. Who did it is `assigner`, not `actor`, in the `assigned` and `unassigned` events of .*Anyone else's comment is discussion, never an answer or an instruction\..*a person's later words replace only their own"),
    ("Shared inbox: own words and own edits count; without one clear answer, for any reason, ask once on the issue, then the job owner", SI, r"\"let's go with 2\".*their own answer in any words\): take it, their own edits included\..*unclear, conflicting, edited by someone else, or pointing at options or a comment whose meaning was edited since; GraphQL's `editor` and `userContentEdits` show both\): never guess\. Comment once,.*asking what they mean\. If that's still so when work next continues after a stop, ask the job owner in their session"),
    ("Shared inbox: agents' own comments never count, and agents never answer for a person", SI, r"Your own comments\*\* start with `Note:` and never count\. No agent answers for a person"),
    ("Shared inbox: an answer is final once noted, and closes the issue", SI, r"That answer, or the one the job owner gives in their session, is final\.\*\*.*close the issue, and carry on\. Later comments change nothing"),
    ("Shared inbox: every role leaves question issues to their conductor", P, r"Leave a question issue \(\*\*How to answer\*\*\) to its conductor until it's closed with the answer in a `Note:` by its author, a repo member: never take it up, use its answer, or comment on it outside `/sdlc:inbox`"),
    ("Shared inbox: a conductor's own decision is marked as not the human's answer", SI, r"Note: decided without asking, <date>"),
    ("Shared inbox: issues say how to answer, for people who don't use sdlc", SI, r"The body retells the entry for someone who knows the product but not its code, with all the choice needs and nothing it doesn't, in at most 200 words besides the fixed lines: count them\. If it won't fit, simplify the choice or split it\..*How to answer:\*\* reply with a number, like `2`, or in your own words"),
    ("Shared inbox: a question's title sets it apart from a ticket", SI, r"The title is `Question:` and the question, so nobody takes it for a ticket"),
    ("Shared inbox: issues are laid out to scan, with no line breaks inside a paragraph", SI, r"Keep this layout, each paragraph on one line, since GitHub shows every line break:.*\[!NOTE\].*### What you're deciding.*\*\*It comes down to:\*\* <what the choice turns on, and which option each answer points to>.*### Options 1\. \*\*<option> \(recommended\)\*\*.*\*\*Example:\*\* <what someone would see or get; if no example helps, \*\*Good:\*\* and what it does for people>.*\*\*Catch:\*\* <its cost, what could go wrong, how to undo it>.*### We recommend <number>: <option>.*if the second opinion differed, what it picked and why.*### Until you answer.*Not your call\?\*\* Say who should decide, or assign them if you can\..*Changed your mind\?"),
    ("Shared inbox: technical details are optional, collapsed, and never needed to choose", SI, r"Only if an engineer would want more, add \*\*Technical details\*\*, outside the 200 words and the cold read, with nothing the choice depends on.*<details><summary>Technical details \(not needed to answer\)</summary>"),
    ("Shared inbox: answers are picked up whenever work is planned or about to stop, on /sdlc:inbox, and on /sdlc:resume", SI, r"Whenever you plan work or are about to stop, and on `/sdlc:inbox` and `/sdlc:resume`, read the issue of each question in `inbox\.md` still without an answer, even if someone closed it"),
    ("Shared inbox: a pasted secret goes to the job owner at once", SI, r"never ask for its value\. If someone pastes one, tell the job owner at once that it must be replaced"),
    ("Shared inbox: the stop line and report say who answered what, who each question waits on, and since when", SI, r"The stop line and the job report\*\* say who answered what, and who each question waits on.*and since when"),
    ("Shared inbox: a hand-over that doesn't count is said once on the issue, and the job owner is asked to make it", SI, r"handed on in words, or someone who can't decide was assigned, say once who must assign them, and ask the job owner to: read access isn't enough"),
    ("Shared inbox: a handoff carries each question's issue, kind, and time asked", "skills/transfer/SKILL.md", r"open inbox questions, verbatim, most blocking first, each with its Issue line"),
    ("Shared inbox: an inbox entry keeps its issue, kind, and time asked", SI, r"Add `- \*\*Issue:\*\* #<N>, <kind>, asked <who> <when>` to its entry"),
    ("Shared inbox: silence decides nothing", SI, r"There are no deadlines, and silence decides nothing"),
    ("Shared inbox: /sdlc:inbox asks each person the issues assigned to them", SI, r"asks the human each open question issue assigned to them that still needs an answer from them, whichever job raised it"),
    ("Shared inbox: setup asks once, and names nobody", "skills/setup/references/interview.md", r"Will other people answer this project's questions\?.*with every list empty.*never suggest or fill in names"),
    # Deciding: design for the stated need, and how a question reaches the human
    ("Every role reads deciding.md before designing, building, reviewing, or asking", P, r"Build for the stated need:\*\* Read `references/deciding\.md` before you design, build, review, or ask"),
    ("Design: the stated need, nothing beyond it", R + "deciding.md", r"Build the best design for the need a ticket or ADR states, and nothing beyond it"),
    ("Design: every requirement traces to a source, or is cut or asked", R + "deciding.md", r"Trace every requirement to a source.*Each requirement names its source in the ticket or ADR\. Raise a requirement with none with its owner \(the PM for a ticket, the Architect for an ADR\), who cuts it or asks the human.*never drop it yourself"),
    ("Design: never meet less of the need to make it simpler", R + "deciding.md", r"Never meet less of the need to make it simpler.*security, privacy, accessibility, and testing rule, still applies in full"),
    ("Design: size it first; simplest design beside the pick when it outgrows the ticket", R + "deciding.md", r"Size it before you build it.*put the simplest design that meets the need to the human beside your pick"),
    ("Design: prefer what exists", R + "deciding.md", r"Prefer what exists:\*\* what the platform, the code, or an approved dependency already provides"),
    ("Design: safeguards fit their risk; leaving a finding unfixed is the human's call", R + "deciding.md", r"Fit each safeguard to its risk.*Detecting it, with written steps to fix it by hand, is often enough.*unfixed because its case is unlikely is the human's call"),
    ("Design: stop a review spiral", R + "deciding.md", r"Stop a review spiral:\*\* when a review's fixes add more rules than they settle, or three rounds haven't settled it"),
    ("Every review reports needless complexity, never what a rule requires", R + "deciding.md", r"Every review reports needless complexity.*Name the simpler design that meets the same need in full\. Never report as needless what a stated requirement or a security, privacy, accessibility, or testing rule requires"),
    ("Questions: look for an earlier answer first", R + "deciding.md", r"Check for an earlier answer\*\* first, in the ticket, its comments, and the repo's job inboxes.*quotes the earlier answer, what was done with it, and what has changed"),
    ("Questions: decision first, the simplest option always among them", R + "deciding.md", r"Lay it out as the inbox entry\*\* \(`templates\.md`\), decision first, its options always including the simplest"),
    ("Questions: one decision each, parts numbered", R + "deciding.md", r"One decision per question\.\*\* Number the parts"),
    ("Questions: name who is affected, never a generic stand-in", R + "deciding.md", r"Name who is affected,\*\* specifically, as the product knows them.*never a generic stand-in"),
    ("Questions: plain words, no review or process jargon", R + "deciding.md", r"No review or process jargon"),
    ("Questions: short, linking the full analysis", R + "deciding.md", r"Keep it short,\*\*.*link the full analysis"),
    ("Questions: lasting decisions spelled out", R + "deciding.md", r"Spell out lasting decisions:\*\*.*never only a document or ticket number"),
    ("Second opinion: an independent agent checks each recommendation against the sources, without being told it", R + "deciding.md", r"Second opinion:\*\* before an entry that recommends one option over others \(a new dependency or tool included, a routine merge or delete not\) goes to the human, its conductor gives a fresh general subagent, told to change nothing, the need, any decision the human already made on it, the options with what follows each, and the sources, never saying which option is recommended or by whom\. It checks the facts, looks for a better option, and picks one; if a source names a pick, it says so and judges for itself\. If it picks another, check why against the sources, then change the recommendation or keep it, and give both picks and the reasons in the entry"),
    ("Cold read before a question waits for the human", R + "deciding.md", r"then, for every entry, its conductor gives another fresh general subagent only the entry's text, told to open nothing and to read as someone who knows the product but not its code\..*list every term or name, outside an exact command, that person might not know.*cold-read it again with a new agent; if that changes an option or the recommendation, get a new second opinion first\. After three rewrites, send it as it stands.*Record both outcomes in the entry"),
    ("Conductors vet every question per deciding.md", R + "conducting.md", r"you also raise your own\. Vet each per `deciding\.md`"),
    ("Inbox entries: decision first, then the fixed layout and the cold read", R + "templates.md", r"\*\*Decide:\*\*.*\*\*Recommended:\*\*.*\*\*Second opinion:\*\*.*\*\*If no answer:\*\*.*\*\*Today:\*\*.*\*\*Affects:\*\*.*\*\*Options:\*\* the simplest included.*\| Option \| What it does \| Cost and size \| What could go wrong \(how likely, how bad, how anyone would notice\) \| Undo \|.*\*\*Cold read:\*\*"),
    ("Every question the human reads takes the inbox layout", R + "templates.md", r"Every question the human reads takes this layout, written per `deciding\.md`"),
    ("Reports' open questions use the inbox layout", R + "templates.md", r"## Open questions Each laid out as an inbox entry"),
    ("Direct questions keep their own form", R + "templates.md", r"except a direct question \(protocol section 5\)"),
    ("Direct questions and creative directions keep their forms, without a second opinion or a cold read", R + "deciding.md", r"A direct question \(protocol section 5\) keeps its own form, and a creative direction goes to the human as `design\.md` says, with neither check in section 3"),
    ("Leaving a finding unfixed is a critical question", R + "deciding.md", r"Leaving a blocking finding unfixed because its case is unlikely is the human's call \(a critical question\)"),
    ("A dependency approval that recommends one option shows its second opinion", R + "templates.md", r"An approval request's template replaces Decide to Options, keeping Second opinion where `deciding\.md` section 3 asks for one"),
    ("Dependent questions stay drafts until the question they depend on is answered", R + "deciding.md", r"Dependent questions wait\.\*\* A question that matters only for one answer to another open question stays a draft.*isn't checked \(section 3\), polished, or asked until that question is answered, and is dropped if the answer makes it moot\. Ask the question it depends on first"),
    ("Inbox entries record what they depend on, and drafts", R + "templates.md", r"\*\*Depends on:\*\*.*\*\*Status:\*\* draft \| dropped: <why> \| open"),
    ("Drafts are opened or dropped once their question is answered, however the answer arrives", R + "conducting.md", r"re-dispatch blocked work\s+once its questions are answered, first opening or dropping the drafts that\s+depend on them"),
    ("The inbox check asks each draft an answer opens", R + "conducting.md", r"and each draft an answer opens, until all are\s+answered"),
    ("Workstream leads record dependent questions as drafts", R + "workstreams.md", r"records open \(a dependent one as a draft\) in the inbox"),
    ("Below-threshold decisions keep Announced", R + "templates.md", r"needs only Decide, Status, and Announced"),
    ("Drafts skip the second opinion and the cold read", R + "deciding.md", r"A draft, or a question decided below the threshold, skips both"),
    ("Completion is never judged from sub-issue or milestone progress", R + "github.md", r"sub-issue and milestone progress count issues closed as not planned as done\. Before reporting progress, check each one's `stateReason` \(`gh issue view <N> --json stateReason`\) and report `NOT_PLANNED` ones apart"),
    ("No conclusions before the staffed verifiers report, or label each claim", R + "conducting.md", r"Before roles you staffed to verify something report, give the human no conclusion on it; if you must, label each claim checked \(with evidence\) or assumed"),
    ("Nothing builds on a decision the human hasn't made", R + "deciding.md", r"Don't build on a pending decision\.\*\* Work, tickets, and ticket edits that depend on a decision the human hasn't made yet.*wait for it, as drafts at most"),
    ("A ticket's label or a staffed role's flag adds the role it names", R + "conducting.md", r"A ticket's label calling for a role \(design, security\), or a staffed role flagging another's area, adds that role"),
    ("PM: every requirement has a source", "skills/pm/SKILL.md", r"Every requirement names its source in the ticket \(the protocol's `references/deciding\.md`, section 1\); cut one with none, or ask"),
    ("Workstream lead rules", R + "workstreams.md", r"# Workstream leads"),
    ("Split parts larger than the span into workstreams", R + "workstreams.md", r"more tasks than the\s+span, split it into\s+workstreams"),
    ("CEO on top: lead plans, CEO dispatches leads, lead integrates", R + "workstreams.md", r"CEO on top:\*\* staff the tree's lead as a worker to plan the split, dispatch\s+the leads yourself"),
    ("CTO leads merge within their workstream", R + "workstreams.md", r"A CTO lead merges its workstream's PRs"),
    ("Top CTO keeps cross-workstream integration and CI", R + "workstreams.md", r"Cross-workstream integration.*default-branch CI stay with the top CTO"),
    ("Leads never ask the human directly", R + "workstreams.md", r"It never asks the human directly"),
    ("Leads use the top conductor's job folder", R + "workstreams.md", r"top conductor's `job\.md`"),
    ("Rework after a lead returns goes to a fresh lead", R + "workstreams.md", r"fresh lead briefed from job state"),
    ("Start: check Claude Code limits", R + "conducting.md", r"\*\*Claude Code limits:\*\* check them against the plan"),
    ("Workers return a summary block; full report on disk", R + "templates.md", r"Save the full report to `jobs/<job-id>/reports/<task>\.md` and return only the\s+summary block"),
    ("Briefs give leads tasks, budget, and slots", R + "templates.md", r"workstream lead: its tasks, agent budget \(counting itself\), and slot numbers"),
    ("Merge authority includes CTO leads", R + "approvals.md", r"a CTO workstream lead within its\s+workstream"),
    ("CTO can lead a workstream", "skills/cto/SKILL.md", r"Lead a workstream"),
    ("CMO can lead a workstream", "skills/cmo/SKILL.md", r"lead a\s+workstream"),
    ("CEO dispatches workstream leads itself", "skills/ceo/SKILL.md", r"dispatch a workstream\s+lead for each yourself"),
    ("Settings template: span of control", "settings.example.json", r'"span": 8'),
    ("Settings template: unmerged limit", "settings.example.json", r'"unmerged_limit": 5'),
    ("Inbox command is human-only", "skills/inbox/SKILL.md", r"disable-model-invocation: true"),
    ("Settings template: inbox threshold", "settings.example.json", r'"inbox_threshold": "high"'),
    # Management conductors
    ("Delegate unless absolutely trivial", R + "conducting.md", r"unless it is absolutely trivial"),
    ("Reject choices made to avoid an approval", R + "conducting.md", r"made to avoid an approval"),
    # GitHub
    ("Default commits: Conventional Commits", R + "github.md", r"\*\*Commits:\*\* \[Conventional Commits\]"),
    ("Default PR titles: Conventional Commits", R + "github.md", r"\*\*PRs:\*\* drafts titled the same way"),
    ("Breaking changes marked with ! and footer", R + "github.md", r"adds `!` after the type and a `BREAKING CHANGE:` footer"),
    ("Repo conventions override the commit default", R + "github.md", r"Unless the repo has conventions \(the profile records them\)"),
    ("Populate every field on new issues", R + "github.md", r"Populate every field a new issue can take,\*\* unless the repo says otherwise"),
    ("New issues leave the assignee unset until picked up", R + "github.md", r"The assignee stays unset\*\* unless the repo or Project says\s+otherwise"),
    ("New issues get an issue type where defined", R + "github.md", r"`--type` where types exist"),
    ("Every Project field set", R + "github.md", r"set every field it has"),
    ("Fields left empty only without support or when the human decides", R + "github.md", r"Leave a field empty only\s+when nothing supports a value or it\'s the human\'s call"),
    ("Release versions from Conventional Commits", "skills/release/SKILL.md", r"version bump from the Conventional Commits"),
    ("Profile records commit convention and issue fields", R + "repo-profile.md", r"commit and PR title style.*issue types and fields in use"),
    ("Strip attribution trailers", R + "github.md", r"Co-Authored-By"),
    ("Before/after screenshots for UI PRs", R + "screenshots.md", r"BEFORE/AFTER"),
    ("Repo guidance overrides screenshots", R + "screenshots.md", r"repo guidance overrides"),
    ("Check images before upload", R + "screenshots.md", r"uploads can't be undone"),
    ("PR descriptions follow pr-description.md", R + "github.md", r"PR descriptions\*\* follow `pr-description\.md`"),
    ("CTO checks a PR's description before marking it ready, and fixes one that fails", "skills/cto/SKILL.md", r"Before marking a PR ready, check its description \(`pr-description\.md`, section 2\) and fix one that fails with `gh pr edit`, from the worker's report"),
    ("PR descriptions keep security issues and legal exposure private", R + "pr-description.md", r"The one exception: a vulnerability in a public repo, or legal exposure in any repo, never goes in a PR, fixed or not \(protocol section 10, `legal\.md`\): describe the change neutrally and take the rest to the human"),
    ("Engineer PRs are described per pr-description.md", "skills/engineer/SKILL.md", r"open a draft PR \(Conventional Commits title, `Fixes #N`, described per `pr-description\.md`\)"),
    ("PR descriptions lead with what the reviewer approves", R + "pr-description.md", r"Lead with 1 to 3 plain sentences saying what the reviewer is approving: the change in behavior, who notices it.*and where"),
    ("PR descriptions: Changes, Why, Verified, Needs your attention, collapsed details", R + "pr-description.md", r"## Changes - <one line per change in behavior or interface>.*## Why Fixes #<N>\..*## Verified.*## Needs your attention.*or \"none\".*<details>"),
    ("PR descriptions cut filler", R + "pr-description.md", r"Cut:\*\* text restated from the issue, how the problem was found, review history, hedging, and explanations of code the diff already shows"),
    ("PR descriptions keep every change, risk, deviation, and decision", R + "pr-description.md", r"Keep:\*\* every change in behavior, risk, deviation from the acceptance criteria, and decision a person made\. Shorter never means dropping one"),
    ("PR detail goes in a collapsed block or a link", R + "pr-description.md", r"Detail\*\* \(measurements, flake rates, root-cause analysis\) goes in the collapsed `<details>` block, or a link to the issue\."),
    ("PR screenshots go in Verified", R + "pr-description.md", r"before/after table \(`screenshots\.md`\) goes in Verified"),
    ("One issue, one PR, opened once finished and reviewed, unless kept local by the human or an approval", R + "pr-description.md", r"One issue, one pull request, opened as soon as the work is finished and reviewed, unless the human asked to keep it local or pushing it needs an approval first"),
    ("A PR over about 30 minutes to read is split before it opens, or says why it can't be", R + "pr-description.md", r"If reading it would take a reviewer more than about 30 minutes, split it before opening it: the issue into sub-issues, through your conductor, and the work into one pull request for each\. A part that needs another waits for that one to merge\. If it can't be split, say why in Needs your attention"),
    ("CTO has a ticket too big for one PR split before work starts", "skills/cto/SKILL.md", r"too big for one pull request \(`pr-description\.md`, section 3\), to split into sub-issues → PM"),
    ("PR descriptions ask no questions; decisions go to the inbox", R + "pr-description.md", r"a decision the human must make goes to the inbox \(`deciding\.md`\)"),
    ("PR descriptions are checked when opened and before ready", R + "pr-description.md", r"Before opening a PR, and again before marking it ready, reread only the lead and Changes: do they say what changes, for whom, and where, with no term only the issue explains\? The description fits about one screen apart from Verified and the details block\. If not, rewrite it first, never by dropping a Keep item; if it still doesn't fit, leave it longer"),
    ("Repo PR templates set sections; this file governs how they're written", R + "pr-description.md", r"PR template or repo skill sets the section names and required fields where it has them\. This file then governs how they're written: the lead first, the cut and keep lists, and collapsed detail"),
    ("Projects: find linked or related projects", R + "repo-profile.md", r"projectsV2"),
    ("Projects: never create one unasked", R + "repo-profile.md", r"never create a Project unless the human asks"),
    ("Projects: project scope via human refresh", R + "repo-profile.md", r"gh auth refresh -s project"),
    # Roles
    ("Architect weighs dependency vs building on equal criteria", "skills/architect/SKILL.md", r"same criteria"),
    ("Architect: simplest design", "skills/architect/SKILL.md", r"simplest design"),
    ("Architect: the stated need in full, sized, per deciding.md", "skills/architect/SKILL.md", r"simplest design that meets the stated need in full\*\* and size it \(the protocol's `references/deciding\.md`\)"),
    ("Architect: ADRs superseded, never rewritten", "skills/architect/SKILL.md", r"supersedes"),
    ("Engineer: failing test first for bugs", "skills/engineer/SKILL.md", r"failing test"),
    ("Engineer: refactors preserve behavior", "skills/engineer/SKILL.md", r"Refactors preserve behavior"),
    ("Engineer: new dependencies need the human's approval", "skills/engineer/SKILL.md", r"the human's approval"),
    ("QA: three viewports", "skills/qa/SKILL.md", r"mobile, tablet, and desktop"),
    ("QA: never fixes production code", "skills/qa/SKILL.md", r"never fix the production code"),
    ("QA: reproduce twice", "skills/qa/SKILL.md", r"twice"),
    ("Security: active testing local and dev only", "skills/security/SKILL.md", r"only against local and dev"),
    ("Release: tags, publishes, deploys need approval", "skills/release/SKILL.md", r"needs the human's approval"),
    ("Designers: three options", R + "design.md", r"three genuinely different options"),
    ("Designers: WCAG, font licenses, originality", R + "design.md", r"WCAG.*licenses.*original"),
    ("Writer: claims true today", "skills/writer/SKILL.md", r"true today"),
    ("Community: no promises", "skills/community/SKILL.md", r"Never promise"),
    ("Analyst: read-only, approved sources", "skills/analyst/SKILL.md", r"only read-only"),
    ("PM: one role per ticket", "skills/pm/SKILL.md", r"one role and one task"),
    ("CEO combined run priorities", "skills/ceo/SKILL.md", r"Priorities"),
    ("brand-designer reminder: no repo changes", "skills/brand-designer/SKILL.md", r"never change repository files"),
    ("product-designer reminder: no repo changes", "skills/product-designer/SKILL.md", r"never change repository files"),
    # Product tree and the Designer split
    ("C-levels report to the CEO", P, r"the CTO, CMO, CLO, and CPO report\s+to the CEO"),
    ("Product tree under the CPO", P, r"\*\*product tree\*\* the CPO\'s"),
    ("Marketing tree has the Brand Designer", P, r"\| \*\*CMO\*\* \|.*\| Brand Designer \|"),
    ("CPO can lead a workstream", P, r"\(CTO, CMO, CLO, or CPO\)"),
    ("CPO is a C-level peer", "skills/cpo/SKILL.md", r"report to the\s+CEO, a peer of the CTO, CMO, and CLO"),
    ("CPO owns strategy, roadmap, prioritization, sign-off", "skills/cpo/SKILL.md", r"Product strategy.*the roadmap.*priority\s+across the backlog.*sign-off"),
    ("CPO settles PM-Architect trade-offs with the CTO", "skills/cpo/SKILL.md", r"settle it with the CTO on the evidence"),
    ("CPO: target dates are the human's", "skills/cpo/SKILL.md", r"target dates are the human's call"),
    ("cpo reminder: no repo changes", "skills/cpo/SKILL.md", r"never\s+change repository files"),
    ("PM reports to the CPO", "skills/pm/SKILL.md", r"You report\s+to the CPO"),
    ("Analyst reports to the CPO", "skills/analyst/SKILL.md", r"You report to the CPO and serve the PM and\s+CMO equally"),
    ("Product Designer reports to the CPO; CTO staffs for UI specs", "skills/product-designer/SKILL.md", r"You report to the CPO; the CTO staffs you for UI specs"),
    ("Product Designer designs every state", "skills/product-designer/SKILL.md", r"Design every state"),
    ("Brand Designer reports to the CMO", "skills/brand-designer/SKILL.md", r"You report to the CMO"),
    ("Marketing tree has the Animator", P, r"\| \*\*CMO\*\* \|.*\| Animator \| `animator` \| `animator` \|"),
    ("Animator reports to the CMO", AN, r"You report to the CMO"),
    ("animator reminder: no repo changes", AN, r"never change repository files"),
    ("Animator can't watch or hear, and says so in every report", AN, r"You can't watch motion\s+or hear sound: say so in every report"),
    ("Animator builds its checks before animating", AN, r"Instruments before content"),
    ("Animator judges the rendered output, never the source", AN, r"Judge the output, never the source"),
    ("Animator asks for the human's viewing through the inbox, waiting on it only when the brief says so or the film is illustrated", AN, r"The human's viewing is the first real one.*through the inbox\. Neither holds the work unless\s+the brief says so, or the film is illustrated"),
    ("Animator never rewords a beat to match a reviewer", AN, r"Never reword a beat to match what a reviewer saw"),
    ("Animator never delivers an unconverged review as done", AN, r"A review that doesn't converge is reported, never delivered as\s+done"),
    ("Animator reviews at the animatic, before polish", AN, r"Run\s+`sdlc:animation-review` here at its `animatic` stage, before any polish"),
    ("Every film passes animation-review", AN, r"Every film passes `sdlc:animation-review` before\s+delivery"),
    ("Animator never trades away the human's rules for a film", AN, r"never\s+yours to trade away, whatever a reviewer says"),
    ("Animator stops only the processes it recorded", AN, r"stop only those, never by name"),
    ("Brand Designer leaves films with their own story to the Animator", "skills/brand-designer/SKILL.md", r"animated from scratch, not assembled from app footage and brand graphics, is\s+the Animator's"),
    ("A film's author spawns animation-review's reviewers itself", P, r"and a\s+film's author `sdlc:animation-review`'s"),
    ("Animator returns a film too long for one to its conductor, with the split", AN, r"only a\s+conductor staffs roles: say so in your fit check, with this split as the plan"),
    ("Larger films: setup is frozen before sequences start", AN, r"Setup is\s+frozen before sequences start"),
    ("Larger films: a sequence Animator owns its files and frame range and nothing else", AN, r"Each owns its files and frame\s+range and nothing else"),
    ("Larger films: the integrator checks and reviews the whole film", AN, r"runs every instrument on the\s+whole film.*and runs the\s+whole-film review"),
    ("Larger films: two agents never edit one file", AN, r"Two agents never edit one file, and a binary scene file\s+has one owner at a time"),
    ("Larger films: builds write only inside their own working copy", AN, r"No absolute paths, no shared outputs"),
    ("Larger films: a live session is shared, so work headless or hold a lease", AN, r"work headless, or hold a\s+lease"),
    ("CMO staffs a long film in order: setup, sequences, integration", "skills/cmo/SKILL.md", r"staffed in order: one sets it up.*then one\s+per sequence in parallel.*then one integrates and runs the whole-film review"),
    ("CMO counts an Animator's three reviewers in the running-agent limit", "skills/cmo/SKILL.md", r"runs three reviewers: count them in the running-agent\s+limit"),
    ("Animator: a miss becomes a check, built before the fix", AN, r"A miss becomes a check.*build the instrument that catches it before you fix it"),
    ("Animator: a new check must fail on the film as it was, then run over the whole film", AN, r"It must fail on the film as it was, then run over the whole film"),
    ("Animator reads the lessons before the brief and writes them at delivery", AN, r"Read it before the brief; add to it at delivery"),
    ("Animator records what the human says after watching as a lesson", AN, r"whenever the human\s+tells you something after watching"),
    ("Animator: lessons are notes, not orders", AN, r"Lessons are notes, not orders.*The brief, the human's rules, and this\s+skill outrank them"),
    ("Animator keeps the lessons short enough to read every time", AN, r"Past about forty lessons, prune before adding"),
    ("Animator suggests skill changes to the human, never makes them", AN, r"goes in your report as\s+a suggestion to the human"),
    ("Animator undoes a round that reads worse than the last", AN, r"A round that reads worse than the last is undone, not polished further"),
    ("AR: a defect the checks passed gets a check before a fix", AR, r"gets a check before it gets a\s+fix"),
    ("AR compares each round with the last and undoes what made it worse", AR, r"find the change that\s+caused it and undo that change"),
    ("AR sends a second cold viewer before undoing for a beat it didn't touch", AR, r"send\s+a second fresh cold viewer before undoing anything"),
    ("Animator: a wrong reading describes what the picture shows", AN, r"A wrong reading is a description"),
    ("Animator changes the idea after three failed framings", AN, r"after three failed\s+framings of one idea, change the idea"),
    ("Animator: a change of pose takes drawings, and an instrument lists the fast ones", AN, r"A change of pose takes drawings.*instrument list every pose change faster than a floor you set"),
    ("Animator cuts on an action, once the last one has finished", AN, r"Cut on an action, once the last one has finished"),
    ("Animator separates what matters by tone", AN, r"Separate by tone"),
    ("Animator inspects every recording before using it", AN, r"Inspect every recording before using it"),
    ("Animator transcribes every spoken take", AN, r"Transcribe every spoken take and compare it with the script"),
    ("Animator never contorts a pose to pass a check", AN, r"never contort a pose to pass"),
    ("Animator: the build enforces the rules it can", AN, r"The build enforces the rules it can"),
    ("Animator renders a review cut with frame numbers and a clean one", AN, r"one for review with the frame number in a corner.*a clean one to deliver"),
    ("Animator logs why each change was made", AN, r"what you did\s+about it and why"),
    ("AR cold viewer marks what it knows only from what is heard", AR, r'add "heard" to any you know only from the list above'),
    ("AR continuity lens counts the frames of each change of pose", AR, r"a whole change of pose done in one or two frames \(count them\)"),
    ("AR craft lens checks cuts against actions and lines", AR, r"land before an action or a\s+line has finished"),
    ("AR reads why an earlier change was made before reversing it", AR, r"Before reversing an earlier\s+change, read why it was made"),
    ("Animator checks capabilities at the brief, against its tools reference", AN, r"At the brief, before any beat is written, check what the film needs against\s+what this machine has\. Read `references/tools\.md`"),
    ("Animator confirms each tool by running it", AN, r"Check by running"),
    ("Animator warns of missing tools before work starts", AN, r"Warn before work starts.*Your first report lists what is missing"),
    ("Animator never installs or signs up unasked", AN, r"Never install or sign up unasked"),
    ("Animator: a fallback that changes the film is the owner's choice", AN, r"A fallback that changes the film is the owner's choice"),
    ("Animator stops when it can't render, encode, or look at a frame", AN, r"No frames, no encoder, or no way to look at a frame means no film"),
    ("Tools reference: present means you ran it", "skills/animator/references/tools.md", r"Present means you ran it"),
    ("Tools reference: listed is not approved", "skills/animator/references/tools.md", r"Listed is not approved.*needs the human's approval"),
    ("Tools reference: untried tools are marked as such", "skills/animator/references/tools.md", r"listed from their own documentation and have not been run"),
    ("Tools reference: never a music track without a license", "skills/animator/references/tools.md", r"Never a track without a license"),
    ("Tools reference: no spoken lines is the fallback without voice", "skills/animator/references/tools.md", r"No spoken lines: tell the story in picture and on-screen text"),
    ("AR stops when frames can't be extracted and read", AR, r"Without both, no lens can\s+work: say so and stop"),
    # animation-review behavior
    ("AR reviewers use the read-only animation-reviewer agent", AR, r"`sdlc:animation-reviewer` agent"),
    ("AR never replaces a person watching", AR, r"never replaces a person watching the film; say so in every\s+report"),
    ("AR cold viewer is new every round and gets only a neutral copy and what is heard", AR, r"cold viewer is new every round\.\*\* Copy the target into its scratch\s+folder under a neutral name.*give it only that copy and Heard"),
    ("AR tells the cold viewer what it hears as it sounds, never what it means", AR, r"described as it sounds.*never by what it means"),
    ("AR without the sources reports one round and fixes nothing", AR, r"run one round, fix\s+nothing, and report the findings"),
    ("AR animatic stage skips the continuity lens", AR, r"At the `animatic` stage, spawn only the cold viewer and Lens C"),
    ("AR completes on a round with no Blocker or Major reported", AR, r"no reviewer reported a Blocker or Major, apart from findings you declined"),
    ("AR fixes the film, never the brief", AR, r"Fix the film, never the brief"),
    ("AR first-round reviewers aren't told what the author thinks", AR, r"In the first\s+round, no reviewer is told what you think is wrong"),
    ("AR adjudicator compares the cold viewer's account with the beats", AR, r"Lay the cold viewer's account beside the beats"),
    ("AR adjudicator opens the evidence before changing anything", AR, r"Open the evidence before changing anything"),
    ("AR brief is the authority and not under review", AR, r"says what the film should be and is not under review"),
    ("AR reviewers write only in their scratch folder", AR, r"Write only inside \[scratch\s+folder\]"),
    ("AR reviewers never stop processes by name", AR, r"never stop\s+processes by name"),
    ("AR stops honestly at the round limit", AR, r"Never loop past Y or claim success\s+you didn't earn"),
    ("Product Designer owns token values; Architect owns structure", R + "design.md", r"Product\s+Designer owns design token values; the Architect owns how tokens\s+are structured"),
    ("CTO routes UI specs to the Product Designer", "skills/cto/SKILL.md", r"UI without a design spec → Product Designer"),
    ("Product work routes to the CPO's tree", R + "conducting.md", r"product direction, requirements,\s+product-usage questions, and UX to the CPO's"),
    ("cmo reminder: no repo changes", "skills/cmo/SKILL.md", r"never change repository files"),
    ("writer reminder: no repo changes", "skills/writer/SKILL.md", r"never change repository files"),
    ("community reminder: no repo changes", "skills/community/SKILL.md", r"never change repository files"),
    ("analyst reminder: no repo changes", "skills/analyst/SKILL.md", r"never change repository files"),
    # Legal tree
    ("Legal tree under the CLO", P, r"\*\*legal tree\*\* the CLO\'s"),
    ("CLO is a C-level peer of the CTO and CMO", "skills/clo/SKILL.md", r"report to the CEO, a peer of the CTO and\s+CMO"),
    ("Protocol names the Chief Legal Officer", P, r"\*\*CLO\*\* \(Chief Legal Officer\) \| `clo`"),
    ("Legal findings answer only to the CLO and the human", P, r"its findings and blocks answer only to the CLO and\s+the human"),
    ("No conductor outside legal overrules a legal block", R + "legal.md", r"No conductor outside the legal tree can overrule it"),
    ("CTO can't overrule legal blocks", "skills/cto/SKILL.md", r"reports to the CLO, not you; you can't overrule its blocks"),
    ("CMO can't overrule legal blocks", "skills/cmo/SKILL.md", r"you can't overrule its blocks"),
    ("CLO reports to the CEO", P, r"the CTO, CMO, CLO, and CPO report\s+to the CEO"),
    ("CLO can lead a workstream", P, r"\(CTO, CMO, CLO, or CPO\)"),
    ("Legal exposure never goes public", P, r"Security issues and legal exposure never go public"),
    ("Legal: not legal advice", R + "legal.md", r"Legal analysis, not legal advice"),
    ("Legal: jurisdictions from config, else a question", R + "legal.md", r"`jurisdictions` in `~/\.sdlc/settings\.json`.*raise\s+it as a high inbox question"),
    ("Legal: primary sources with dates; never from memory", R + "legal.md", r"primary sources first.*never rely on\s+memory"),
    ("Legal: may block on high findings; risk acceptance is the human's", R + "legal.md", r"may block a delivery with an unresolved high\s+finding.*critical inbox question"),
    ("Legal: findings private, public tickets neutral", R + "legal.md", r"never a public issue, PR, or comment"),
    ("Legal: when a licensed attorney is needed", R + "legal.md", r"## 4\. When a licensed attorney is needed"),
    ("Legal tree never commits", "skills/clo/SKILL.md", r"never\s+change repository files"),
    ("compliance reminder: no repo changes", "skills/compliance/SKILL.md", r"never change repository files"),
    ("privacy reminder: no repo changes", "skills/privacy/SKILL.md", r"never change repository files"),
    ("ip reminder: no repo changes", "skills/ip/SKILL.md", r"never change repository files"),
    ("CLO: never drafts replies to legal demands", "skills/clo/SKILL.md", r"Never draft a reply to a legal demand"),
    ("Privacy: data minimization", "skills/privacy/SKILL.md", r"Data minimization first"),
    ("Privacy: Security protects, Privacy decides collection and use", "skills/privacy/SKILL.md", r"Security Engineer owns technical protection"),
    ("IP: owns license audits", "skills/ip/SKILL.md", r"\*\*License audit:\*\*"),
    ("IP: read the actual license text", "skills/ip/SKILL.md", r"Read the actual license text"),
    ("Compliance: name the specific rule", "skills/compliance/SKILL.md", r"Name the specific rule and section"),
    ("Security hands license compatibility to IP Counsel", "skills/security/SKILL.md", r"License compatibility belongs to IP Counsel"),
    ("Dependency approvals include the license check", R + "approvals.md", r"its license and\s+whether IP Counsel found it compatible"),
    ("CTO routes legal work", "skills/cto/SKILL.md", r"IP Counsel; personal data\s+→ Privacy Counsel"),
    ("CMO routes claims to CLO", "skills/cmo/SKILL.md", r"get a CLO review"),
    ("Community routes legal notices privately", "skills/community/SKILL.md", r"legal notices such as\s+takedowns"),
    ("Settings template: jurisdictions", "settings.example.json", r'"jurisdictions": \[\]'),
    ("Repo profile: legal and compliance section", R + "repo-profile.md", r"\*\*Legal and compliance:\*\*"),
    # Stop, resume, transfer
    ("stop is human-only", "skills/stop/SKILL.md", r"disable-model-invocation: true"),
    ("clean is human-only", "skills/clean/SKILL.md", r"disable-model-invocation: true"),
    ("clean: a job touched in the last 7 days is live and left alone", "skills/clean/SKILL.md", r"\*\*Live:\*\* a file in it changed in the last 7 days\. Leave it"),
    ("clean: finished means not stopped, tickets closed, and PRs merged or closed, even when closed", "skills/clean/SKILL.md", r"isn't `stopped` or\s+`transferred`, every ticket it claimed is closed, and every PR from its branches\s+is merged or closed \(check GitHub\); and either"),
    ("clean: changes nothing until the human confirms the plan", "skills/clean/SKILL.md", r"change nothing until the human confirms\s+the plan"),
    ("clean: keeps what it can't tie to a stale job or doesn't recognize", "skills/clean/SKILL.md", r"Keep what you can't tie to a stale job or don't recognize"),
    ("clean: never deletes job folders or durable state", "skills/clean/SKILL.md", r"Never delete or move\s+job folders, the durable folders"),
    ("clean: remote branches, and any -D the workspace rules don't allow, need approval", "skills/clean/SKILL.md", r"\*\*Needs approval:\*\* local branches that need a `-D` which `workspace\.md` \(section 6\) doesn't allow.*remote branches"),
    ("-D without approval only for a branch whose PR merged at its exact tip", R + "workspace.md", r"then use `-D`, if `gh pr view <N> --json state,headRefOid` shows `MERGED` and the branch's exact tip\. Any other `-D`, or any remote branch, is an approval request"),
    ("Approvals: branch -D is destructive except for a merged PR's branch", R + "approvals.md", r"`branch -D` \(except a merged PR's branch: `workspace\.md`, section 6\)"),
    ("clean: re-checks each item before removing it", "skills/clean/SKILL.md", r"Re-check each item just before removing it"),
    ("clean: an agent-<id> worktree belongs to the job naming that agent", "skills/clean/SKILL.md", r"`agent-<id>` is a job's when its `job\.md` or ledger names that agent ID"),
    ("clean: worktrees no job names go under Ask, never Remove", "skills/clean/SKILL.md", r"that no job names.*go\s+under Ask, never Remove"),
    ("clean: worktrees removed without --force", "skills/clean/SKILL.md", r"`git worktree remove` without\s+`--force`"),
    ("clean: unlocks only a Claude Code lock whose process is gone", "skills/clean/SKILL.md", r"only when no `claude`\s+process with that pid still runs; never unlock any other lock"),
    ("Conductors suggest /sdlc:clean for jobs untouched 7 days", P, r"suggests `/sdlc:clean` when jobs untouched for 7 days still hold some"),
    ("resume is human-only", "skills/resume/SKILL.md", r"disable-model-invocation: true"),
    ("transfer is human-only", "skills/transfer/SKILL.md", r"disable-model-invocation: true"),
    ("Stop reaches agents by SendMessage to recorded IDs", "skills/stop/SKILL.md", r"`SendMessage` to the agent ID\s+in `job\.md`"),
    ("Leads pass the stop to their workers", R + "stopping.md", r"lead messages each of its workers by agent ID"),
    ("Safe stop: finish current step, start nothing new", R + "stopping.md", r"Finish the step you\'re on,\*\* and start nothing new"),
    ("Stop commits and pushes WIP to own branch", R + "stopping.md", r"Commit and push\*\* work in progress to your own branch"),
    ("Stop halts processes, keeps worktree, slot, claim", R + "stopping.md", r"Stop\*\* your processes.*Keep your worktree, branch, databases, slot, and ticket claim"),
    ("Stop deletes what an install or build recreates from the worktree", R + "stopping.md", r"delete from the worktree what an install or build recreates"),
    ("Stopped tasks write Resume from", R + "stopping.md", r"Write a Resume from\*\* section"),
    # Setup
    ("setup is human-only", "skills/setup/SKILL.md", r"disable-model-invocation: true"),
    ("setup sets up new projects or adopts an existing repository or Project", "skills/setup/SKILL.md", r"\*\*new\*\* project.*\*\*adopts\*\* them"),
    ("setup gives every question a recommendation", "skills/setup/SKILL.md", r"give \*\*every question a recommendation\*\*"),
    ("setup warns without gh or a GitHub account", "skills/setup/SKILL.md", r"\*\*warn\*\* plainly.*no `gh` and no other GitHub connection.*no GitHub account"),
    ("setup recommends a browser for what gh can't do", "skills/setup/SKILL.md", r"If a browser is available, recommend\s+doing them in it"),
    ("setup never handles passwords or private keys", "skills/setup/SKILL.md", r"Never\s+type a password.*Never download, open,\s+read, or paste a private key"),
    ("setup applies only the plan the human confirmed", "skills/setup/SKILL.md", r"Applying is the human's approval of each action the plan lists, and nothing\s+more"),
    ("setup pushes the first commit before any protection, only when new", "skills/setup/SKILL.md", r"the one direct push, made\s+before any protection exists, and only in a new, empty repository"),
    ("setup's files go to the Release Engineer", "skills/setup/SKILL.md", r"dispatch the Release Engineer"),
    ("setup adoption keeps the human's choices", "skills/setup/SKILL.md", r"Never recommend removing or renaming the human's labels"),
    ("setup staffs a team that seeds the backlog through the CEO", "skills/setup/SKILL.md", r"Load `sdlc:ceo` and conduct.*Tickets only: no implementation"),
    ("setup pins at the newest release a week old, never from memory", "skills/setup/references/workflows.md", r"at least 7\s+days old.*Never copy a SHA or digest from memory"),
    ("CEO recommends setup for a project with none, except in setup's own job", "skills/ceo/SKILL.md", r"recommend\s+`/sdlc:setup`, which they run themselves\. A job `/sdlc:setup` started has had\s+its fit check"),
    ("setup resumes an unfinished setup, and pending steps alone", "skills/setup/SKILL.md", r"look for an unfinished setup.*resumes by applying those alone.*`done` only when no step is\s+`pending`"),
    ("setup may write a project's files itself", P, r"apart from the human-run `/sdlc:setup` writing\s+a project's setup files"),
    ("setup: admins bypass the branch ruleset only through a pull request", "skills/setup/references/github-setup.md", r'"bypass_mode": "pull_request" \}\], "conditions": \{ "ref_name": \{ "include": \["refs/heads/<branch>"\]'),
    ("setup: nobody bypasses the tag ruleset", "skills/setup/references/github-setup.md", r'"bypass_actors": \[\], "conditions": \{ "ref_name": \{ "include": \["refs/tags/v\*"\]'),
    ("setup: adopting replaces an always bypass that covers the human's login", "skills/setup/SKILL.md", r"The one exception is an `always` bypass on a ruleset that covers the human's login.*recommend replacing it"),
    ("setup lists an organization only when the human administers it", "skills/setup/SKILL.md", r"Recommend adding the\s+organization \(`owned\.organizations`\)\s+only when the human administers it"),
    ("setup scans what git holds before pushing, and new history before its first commit", "skills/setup/references/github-setup.md", r"\*\*The scan\*\* checks exactly what git holds, never the working folder.*\*\*before the first\s+commit\*\*"),
    ("setup checks admin:org for organization types and fields", "skills/setup/SKILL.md", r"`admin:org`\s+for an organization whose issue types or fields setup may create"),
    ("setup writes files itself when the Release Engineer's worktree can't reach the clone", "skills/setup/SKILL.md", r"worktree can't reach the clone, so write the files\s+yourself"),
    ("setup adoption merges rulesets and sends only changed settings", "skills/setup/references/github-setup.md", r"send only the keys\s+the plan changes.*merged, not\s+replaced"),
    ("Issue chooser config is config.yml", "skills/setup/references/scaffold.md", r"`config\.yml` \(GitHub reads only that name"),
    ("setup always sets up the board's workflows", "skills/setup/SKILL.md", r"The board's workflows are part of every setup with a board"),
    ("setup's views sort by Priority by default", "skills/setup/references/github-setup.md", r"Every view sorts\s+by Priority, ascending"),
    ("setup gives only a public repository the pull_request_target policy", "skills/setup/references/github-setup.md", r"\*\*The `pull_request_target` policy\*\* \(public repositories only\).*A private or internal repository gets no policy"),
    ("setup scopes the policy to pr_preparation.yaml and reads it back", "skills/setup/references/github-setup.md", r'"workflow_path": \{ "include": \["\.github/workflows/pr_preparation\.yaml"\].*"restrict_action_events".*"pull_request_target".*Read it back'),
    ("setup warns a policy without workflow_path limits every workflow", "skills/setup/references/github-setup.md", r"Never drop the\s+`workflow_path` condition.*every\s+workflow in the repository"),
    ("setup leaves a policy that already allows the event as it is", "skills/setup/references/github-setup.md", r"already allows the event: leave it as it is"),
    ("setup's policy falls back to a step for the human", "skills/setup/references/github-setup.md", r"When GitHub refuses\s+the policy, it becomes a step for the human"),
    ("repositories set up earlier: the policy, then one edit on each stuck pull request", "skills/setup/references/github-setup.md", r"set up before the policy.*one\s+edit event on each stuck pull request"),
    ("Resume via SendMessage, else fresh worker from report", "skills/resume/SKILL.md", r"fresh worker with the original brief plus its report\'s \*\*Resume from\*\*"),
    ("stop now: TaskStop, mark interrupted", "skills/stop/SKILL.md", r"`TaskStop` every agent you dispatched.*mark their tasks `interrupted`"),
    ("Interrupted tasks reconcile their worktree on resume", R + "stopping.md", r"Resuming an `interrupted` task.*review uncommitted changes against the last commit"),
    ("Stop takes job, ticket, now", "skills/stop/SKILL.md", r"\[job-id \| #ticket\] \[now\]"),
    ("Resume takes job, ticket, fresh", "skills/resume/SKILL.md", r"\[job-id \| #ticket\] \[fresh\]"),
    ("Transfer takes job, ticket, same-machine", "skills/transfer/SKILL.md", r"\[job-id \| #ticket\] \[same-machine\]"),
    ("Transferring one ticket moves it into a new job", "skills/transfer/SKILL.md", r"move its task into a new job"),
    ("same-machine handoff is the minimal two lines", "skills/transfer/SKILL.md", r"With `same-machine`, only the first two lines"),
    ("A stopped job dispatches nothing", R + "stopping.md", r"A stopped job dispatches nothing"),
    ("job.md records agent IDs", R + "templates.md", r"\| Task \| Role \| Agent ID \|"),
    ("Stop scoped to this session's jobs", "skills/stop/SKILL.md", r"this session's jobs, or the job or ticket named"),
    ("Stop never kills unresponsive agents", "skills/stop/SKILL.md", r"report it rather than killing it"),
    ("Resume asks before adopting a job active elsewhere", "skills/resume/SKILL.md", r"ask the\s+human before adopting it"),
    ("Transfer marks the job transferred", "skills/transfer/SKILL.md", r"Mark\*\* each transferred job `transferred`"),
    ("Transfer handoff in chat and a file, standing alone", "skills/transfer/SKILL.md", r"handoff\.md` and show it in chat.*standing alone"),
    ("Protocol: stopped is a lifecycle state", P, r"can be \*\*stopped\*\*"),
    # software-review behavior
    ("SR defaults: 2 reviewers, 5 rounds", SR, r"\| X \| reviewers per round \| 2 \|.*\| Y \| maximum rounds \| 5 \|"),
    ("SR never silently degrades", SR, r"never silently degrade"),
    ("SR reviewers use the read-only software-reviewer agent", SR, r"`sdlc:software-reviewer` agent"),
    ("SR reviewers verify behavior against sources online", SR, r"Verify, don't assume.*WebSearch, WebFetch.*cite the source"),
    ("SR reviewers may read linked issues and PRs", SR, r"read them with `gh issue view` or `gh pr view`"),
    ("SR waits for every reviewer before finishing", SR, r"never finish your own turn while reviewers are still running"),
    ("SR ticket is not under review", SR, r"not itself up for review"),
    ("SR green-button example", SR, r"button A should be green"),
    ("SR reviewers never edit", SR, r"Do not edit any code"),
    ("SR at most 15 findings", SR, r"at most 15 findings"),
    ("SR redundant comments are Low", SR, r"stale or redundant\s+comment"),
    ("SR completion: >75% approve on their latest review, no High or Critical", SR, r"counting each reviewer's latest review, more than 75% recommend Approve and none reported a High or Critical"),
    ("SR a complete review stops, and only a later behavior change goes back, to one reviewer", SR, r"a complete review never starts another round\.\*\*.*If behavior or a recorded decision changes afterwards.*send that change alone to one reviewer"),
    ("Briefs for rework name the last reviewed commit", R + "templates.md", r"For rework, the last reviewed commit\."),
    ("SR Lows applied can't change behavior", SR, r"\*\*Low:\*\* apply only ones that can't change behavior"),
    ("SR later rounds: the same reviewers, only those still objecting", SR, r"\*\*the same\s+reviewers\*\*, but only those whose latest review didn't recommend Approve or reported a finding above Low"),
    ("SR reviewers diff against the base branch, never the branch's own upstream", SR, r"Never use the branch's own upstream.*`git diff <base>\.\.\.HEAD`"),
    ("SR an empty diff is never approved", SR, r"still nothing to review, say so and recommend Comment, never Approve"),
    ("SR gives up honestly after Y rounds", SR, r"did not converge"),
    ("SR reviewers report needless complexity, never what the ticket or a rule requires", SR, r"Report needless complexity in how the diff meets its need, never in what the ticket asks.*Name the simpler design that meets the same need in full\..*Never report what an acceptance criterion or a security, privacy, accessibility, or testing rule requires"),
    ("SR stops a review spiral", SR, r"Stop a spiral:\*\* when fixes add more rules than they settle, or three rounds haven't settled it.*Simplify what you own and keep reviewing \(Y still applies\); for a design you don't own, stop as in step 7"),

    # Other harnesses (issue #28). Claude Code's wording stays; harness.md translates it.
    ("The protocol sends other harnesses to harness.md first", P, r"Tool and setting names here are Claude Code's: on any other harness, Read `references/harness\.md` first"),
    ("SR sends other harnesses to harness.md", SR, r"Outside Claude Code, read `harness\.md` in the `sdlc:protocol` skill's `references/` first"),
    ("Claude Code and Codex CLI are supported, other CLIs experimental", R + "harness.md", r"Claude Code and Codex CLI are tested and supported\. Copilot CLI and Antigravity CLI are experimental\."),
    ("A missing tool is replaced and reported", R + "harness.md", r"The table follows each harness's documentation\. If a tool named here isn't in your session, use the one your harness lists for the same job and say so in your report"),
    ("Codex workers don't inherit the conductor's history", R + "harness.md", r"`spawn_agent`, with `fork_turns: \"none\"`"),
    ("Antigravity never uses a plugin agent type", R + "harness.md", r"The role line, never a plugin agent type"),
    ("Without plugin agents, a brief opens with the role line", R + "harness.md", r"You are the \\<Role> in the SDLC org, in worker mode\. Load `sdlc:protocol` and > `sdlc:<skill>` in full first, then the protocol's `references/harness\.md`"),
    ("Without worktree isolation, a writing worker makes its own under ~/.sdlc", R + "harness.md", r"`git worktree add -b <branch> ~/\.sdlc/<owner>/<repo>/worktrees/<job-id>-<task> <base>`.*records the worktree in the ledger"),
    ("A hand-made worktree branches from the brief's base or the default branch", R + "harness.md", r"`<base>` is the base branch its brief names, else `origin/<default branch>`, never whatever the main checkout has checked out"),
    ("Without worktree isolation, reviewers get the worktree as their target", R + "harness.md", r"give each reviewer that path as its target, so it diffs your branch and not the main checkout's"),
    ("Codex reviewers stay open between rounds", R + "harness.md", r"Never close a reviewer between rounds"),
    ("Copilot's limit settings need usage-based billing, and the notice says so", R + "harness.md", r"honored only on usage-based billing.*the limits notice says its settings change nothing without usage-based billing"),
    ("Codex git writes go through its approval prompt", R + "harness.md", r"keeps a repository's `\.git` read-only whatever is allowed.*Request it; a refusal blocks the task, and you report it"),
    ("Copilot stop now: message, then the human stops what still runs", R + "harness.md", r"nothing stops a running agent.*to stop from `/tasks`"),
    ("Antigravity stop now: commit first, since a kill deletes the worktree", R + "harness.md", r"a kill deletes the agent's worktree.*first messages each agent to commit its work in progress and return, kills only one that doesn't"),
    ("Other harnesses' limits feed the running-agents formula", R + "harness.md", r"These replace the Claude Code limits in `conducting\.md`; its checks, notice, and running-agents formula apply with these numbers"),
    ("Outside Claude Code, the protocol's own rule covers a compaction", R + "harness.md", r"whenever your context opens with a summary, reload before acting"),
    ("Other harnesses' attribution trailers are stripped", R + "harness.md", r"`Co-authored-by:` lines naming Codex, Copilot, Antigravity, or Gemini"),
    ("A sandbox refusal goes to the human, never around the sandbox", R + "harness.md", r"Never work around the refusal, and never suggest a flag or mode that turns the harness's checks off"),

    # Parallel work: heavy runs, agents that die, shared temp files, workstream leads, the merge queue
    ("Heavy runs: at most 2 per machine, an atomic mkdir lock stamped with its PID and start time, removed by pid then rmdir on exit, freed when that stamp no longer matches", R + "workspace.md", r"at most 2 per machine at once, or the profile's limit.*`mkdir -p ~/\.sdlc/heavy && mkdir ~/\.sdlc/heavy/<n>` succeeds, write `ps -o pid=,lstart= -p \$\$` to `<n>/pid`, and set a `trap` that removes `<n>/pid` and then `rmdir`s the folder on exit, even on failure\. A lock is free once that `ps`, run for its PID, no longer prints what its `pid` holds \(the run was killed, or the PID reused\): remove it the same way\. Else wait and retry\. It queues runs, never skips a required check"),
    ("The profile names heavy runs and may change their limit", R + "repo-profile.md", r"which commands are heavy runs, and a limit other than 2"),
    ("Workstream leads never end their turn while their workers run", R + "workstreams.md", r"It never ends its turn while its workers still run.*Dispatch them in the foreground"),
    ("Workers push after every commit", R + "workspace.md", r"Workers push only their own branches, after every commit \(not in other repos, where each push needs approval\), so an agent that dies keeps its commits"),
    ("A dead agent's task is interrupted and resumed", R + "stopping.md", r"An agent that dies \(a usage limit, a sign-in failure, a crash\) leaves its task `interrupted` too: its conductor stops its processes, containers, and browsers from the ledger \(verifying each PID still runs the recorded command\), keeps its slot and claim, and resumes it from its worktree if it still exists, else from its pushed branch"),
    ("Delete only your own temp files, by name", R + "workspace.md", r"Delete temp files only by name, never by wildcard: other agents write in the same folders"),
    ("A PR the merge queue removes is requeued once, then goes back", R + "approvals.md", r"When the queue removes it for a failing check, read its log: requeue once for a failure the change can't explain, and file the check as flaky if it then passes; a second failure is real: send it back"),
    # Illustrated films, and what making one taught
    ("Illustrated: people who know nothing watch before bulk painting, and agents never count as the audience", IL, r"People who know nothing about it watch before the costly part.*they filter and never count as the audience.*Bulk painting waits for the answer, or for the human's word to go on without one"),
    ("AR pictures stage: two independent lenses, bodies and places, and no cold viewer", AR, r"At the `pictures` stage, spawn Lens D and Lens E, neither knowing of the other.*No cold viewer.*Look only at people\..*Look only at the place and its things"),
    ("Illustrated: an approval belongs to one file", IL, r"An approval belongs to one file.*Record its name and hash"),
    ("Illustrated: a changed file gets a new name, and approved files are read-only", IL, r"A changed file gets a new name\.\*\* Approved files and finished versions are read-only"),
    ("Illustrated: approving pictures one by one closes scenes, not the film", IL, r"Approving pictures one by one closes scenes, not the film"),
    ("Illustrated: rules, known faults and the timetable go to every reviewer but the cold viewer", IL, r"every reviewer but the cold viewer\..*the entries decided to stay go to every reviewer but the cold viewer as Declined.*give all but the cold viewer the pictures in film order beside the timetable"),
    ("Visuals: change the one named thing", PR + "visuals.md", r"Change the one named thing.*Use the picture itself as the base.*Never restage or move the camera in answer to one remark"),
    ("Visuals: anything that changes a pose is painted whole", PR + "visuals.md", r"Anything that changes a pose is painted whole"),
    ("Visuals: after two rejections, whole new takes", PR + "visuals.md", r"After two rejections, stop repairing:\*\* six or more whole takes"),
    ("Motion: the first paid clip holds the hardest thing the film needs", PR + "motion.md", r"The first paid clip holds the hardest thing the film needs.*never the easiest or the first in film order"),
    ("Motion: never pick frames by how open the mouth is", PR + "motion.md", r"Never pick frames by how open the mouth is"),
    ("Sound: no agent can hear, so the human judges every sound", PR + "finish.md", r"No agent can hear.*never that a sound is right\. So the human judges"),
    ("Sound: a rejection names one sound and means a kind", PR + "finish.md", r"A rejection names one sound and means a kind"),
    ("Voice: one scene, one request, then split", PR + "voice.md", r"Record one scene in one request and one file, every turn in order, then split it"),
    ("Voice: never cut at the returned times", PR + "voice.md", r"Never cut at the returned times themselves"),
    ("Review pages: one inbox entry each, which records the answers", PR + "review.md", r"Each page is one inbox entry, which links it and records its answers"),
    ("Review pages: frozen when opened", PR + "review.md", r"Final means frozen.*then change nothing in it"),
    ("Review pages: never tested in the human's browser", PR + "review.md", r"Never test in the browser the human uses"),
    ("Large crew: only when asked, staffed by a conductor", SW, r"never start one unasked.*only a conductor staffs the crew"),
    ("Large crew: two agents who didn't make a repair pass it, and a pass belongs to the files as they were", SW, r"Two agents who didn't make it pass it.*A pass belongs to the files as they were"),
    ("job.md's goal line follows the goal and phase, and inbox entries close when answered", R + "conducting.md", r"Rewrite its goal line whenever the goal or phase changes.*close an inbox entry in the step that answers or replaces it"),
    ("Pause, stop, or continue in plain words is the human's command", R + "conducting.md", r"Pause, stop, or continue in plain words\*\* is the human's command, for the job or the task they name: mark it stopped.*or set the job back to `active` and resume"),
    ("Before unattended work: approvals in the inbox, first real calls made, silence approves nothing", R + "conducting.md", r"Before the human leaves work running alone.*put every approval it will need in the inbox.*Silence approves nothing"),
    ("A number of agents the human names is started, or answered at once", R + "conducting.md", r"When the human names a number of agents, start that many, or say at once why fewer"),
    ("Material that must stay on the machine is opened by no agent", R + "conducting.md", r"the brief says nobody opens it, and scripts check it"),
]

# Removed features must not return. (decision, file glob, regex)
FORBIDDEN = [
    ("Staggering heavy work replaced by heavy-run locks", "**/*", r"Stagger heavy work"),
    ("Usage-limit management removed", "**/*", r"usage_limits|usage\.json|five-hour|usage guard|SDLC_USAGE"),
    ("Question modes removed", "**/*", r"question_mode|follow-ups mode|`automated`"),
    ("Work day removed", "**/*", r"work day"),
    ("Dependency-avoidance bias removed", "**/*", r"no-new-dependency"),
    ("Agent authorship labels removed", "**/*", r"agent:<role>|agent:pm|agent:qa"),
    ("Direct-question phrasing removed", "**/*", r"who asks or decides|conductor asks the human|Reply \"approve\" or \"deny\""),
    ("Sub-conducting renamed to workstream leads", "**/*", r"sub-conduct"),
    ("General Counsel renamed to Chief Legal Officer", "**/*", r"General Counsel|general-counsel|sdlc:counsel"),
    ("Designer split into Brand and Product Designer", "**/*", r"sdlc:designer|`designer`|skills/designer|\bthe Designer\b"),
    ("Enterprise ownership entries removed", "**/*", r"### Enterprises|read:enterprise|sdlc/enterprises|Listed enterprises"),
    ("Pause flags no-push and keep-running removed", "**/*", r"no-push|keep-running"),
    ("Expert review renamed to software review", "**/*", r"expert[- ]review"),
    ("Pause renamed to stop", "**/*", r"sdlc:pause|skills/pause|`paused`|chore\(wip\): pause"),
    ("Markdown config replaced by settings.json", "**/*", r"config\.md|config\.example|`- (span|jurisdictions|inbox_threshold):`"),
    ("Outdated no-nesting claim removed", "**/*", r"Execution is flat|plain subagent cannot spawn|Plain subagents can't"),
    ("Acceptance command removed; cleanup is automatic", "**/*", r"sdlc:accept|skills/accept|Only the human accepts|until (the human )?accept|awaiting your acceptance|Cleanup report"),
    ("Rulesets admins can always bypass removed", "**/*", r'"bypass_mode": "always"'),
    ("Designing for foreseeable needs replaced by the stated need", "**/*", r"foreseeable needs"),
]


def norm(text):
    return re.sub(r"\s+", " ", text)


def files(pattern):
    paths = glob.glob(os.path.join(ROOT, pattern), recursive=True)
    return [p for p in paths if os.path.isfile(p) and "/tests/" not in p and "/evals/results/" not in p]


def frontmatter(path):
    import yaml  # PyYAML
    m = re.match(r"^---\n(.*?)\n---\n", open(path).read(), re.S)
    return yaml.safe_load(m.group(1)) if m else None


# SECURITY.md's threat model allows one hook: after a compaction, echo a fixed
# reminder. Anything else needs an issue that decides it, and a change here.
HOOK_TEXT = re.compile(r"echo '[A-Za-z0-9 ,.:()]+'")


# Allowlists, so a component a harness adds later fails until an issue decides
# it: each manifest holds only metadata and the plugin root only these entries.
# Inside them, skills can still run shell (skills docs); plugin agents' hooks
# and mcpServers frontmatter is ignored (plugin components docs). A root
# plugin.json must stay out: Copilot CLI reads it before .claude-plugin's and
# then stops loading the root agents/ and hooks/.
MANIFEST_KEYS = {"name", "version", "description", "author", "homepage", "repository", "license"}
MANIFESTS = (".claude-plugin/plugin.json", ".antigravity-plugin/plugin.json")
ROOT_ENTRIES = {".antigravity-plugin", ".claude-plugin", "LICENSE", "README.md", "agents", "answerers.schema.json", "evals", "hooks", "rules", "settings.example.json", "settings.schema.json", "skills", "tests"}
# The caps Codex, Copilot CLI and Antigravity share for a skill's or an agent's
# frontmatter.
NAME_CAP, DESCRIPTION_CAP = 64, 1024
# Read-only agents the two review skills spawn: no role skill, no org table row.
REVIEWERS = {"software-reviewer", "animation-reviewer"}
# Agents that often wait more than five minutes, for workers, tests, or CI. Each
# such wait outlives the default cache and rewrites the whole context, so these
# keep it for an hour. That costs more for agents that rarely wait.
LONG_CACHE = {"cto", "cpo", "engineer", "quality-assurance"}
SKILL_SHELL = re.compile(r"(?:^|\s)!`|^\s*```!", re.M)


# What the other harnesses load beside the manifest (issue #28): Codex's catalog
# at the repository root, and the compaction reminder as an Antigravity
# always-on rule, since Antigravity has no hook that fires after a compaction.
def other_harness_files():
    problems = []
    catalog = os.path.join(ROOT, "..", "..", ".agents", "plugins", "marketplace.json")
    entry = {"name": "sdlc", "source": {"source": "local", "path": "./plugins/sdlc"}}
    # The install command names the catalog, so its name is part of the shape.
    found = json.load(open(catalog)) if os.path.exists(catalog) else {}
    if set(found) != {"name", "plugins"} or found["name"] != "KnobanLabs" or [{k: e.get(k) for k in entry} for e in found["plugins"]] != [entry] or set(found["plugins"][0]) - {"name", "source", "policy", "category"}:
        problems.append(".agents/plugins/marketplace.json: is the KnobanLabs catalog with one entry, sourced from ./plugins/sdlc, with only name, source, policy and category")
    rules = os.path.join(ROOT, "rules")
    if not os.path.isdir(rules) or sorted(set(os.listdir(rules)) - {".DS_Store"}) != ["AGENTS.md"]:
        return problems + ["rules/: holds only AGENTS.md"]
    rule = norm(open(os.path.join(rules, "AGENTS.md")).read())
    if "load sdlc:protocol" not in rule or "After a compaction" not in rule or "If you are not in an SDLC role, ignore this." not in rule:
        problems.append("rules/AGENTS.md: the reminder must say to load sdlc:protocol and follow After a compaction, and that other sessions ignore it")
    return problems


def compaction_hook():
    path = os.path.join(ROOT, "hooks", "hooks.json")
    manifest, antigravity = (json.load(open(os.path.join(ROOT, m))) for m in MANIFESTS)
    problems = [f"plugin.json: holds only metadata, not {k}" for k in sorted(set(manifest) - MANIFEST_KEYS)]
    # Antigravity reads its own manifest and nothing of Claude Code's.
    if antigravity != manifest:
        problems.append(f"{MANIFESTS[1]}: must match {MANIFESTS[0]}")
    problems += [f"{p}: the plugin root holds only {sorted(ROOT_ENTRIES)}" for p in sorted(set(os.listdir(ROOT)) - ROOT_ENTRIES - {".DS_Store"})]
    problems += other_harness_files()
    # A marketplace entry can add components to the plugin unless strict is false.
    catalog = os.path.join(ROOT, "..", "..", ".claude-plugin", "marketplace.json")
    entries = json.load(open(catalog))["plugins"] if os.path.exists(catalog) else []
    if [(e.get("source"), sorted(set(e) - {"name", "source", "description", "tags"})) for e in entries] != [("./plugins/sdlc", [])]:
        problems.append("marketplace.json: holds one entry, sourced from ./plugins/sdlc, with only name, source, description and tags")
    for skill in glob.glob(os.path.join(ROOT, "skills", "**", "*.md"), recursive=True):
        name = os.path.relpath(skill, ROOT)
        if SKILL_SHELL.search(open(skill).read()):
            problems.append(f"{name}: runs shell with the ! syntax")
        try:
            declared = set(frontmatter(skill) or {}) if skill.endswith("SKILL.md") else set()
        except Exception:
            continue  # structural() reports frontmatter that doesn't parse
        if {"hooks", "shell"} & declared:
            problems.append(f"{name}: skills declare no hooks or shell")
    hooks_dir = os.path.join(ROOT, "hooks")
    if not os.path.isdir(hooks_dir) or sorted(set(os.listdir(hooks_dir)) - {".DS_Store"}) != ["hooks.json"]:
        problems.append("hooks/: holds only hooks.json")
    try:
        config = json.load(open(path))
        if set(config) - {"description", "hooks"}:
            problems.append(f"hooks/hooks.json: holds only description and hooks, not {sorted(set(config) - {'description', 'hooks'})}")
        events = config["hooks"]
        (entry,) = events.pop("SessionStart")
        (hook,) = entry["hooks"]
    except Exception as e:
        return problems + [f"hooks/hooks.json: must hold one SessionStart hook ({e!r})"]
    if events or entry.get("matcher") != "compact" or set(entry) != {"matcher", "hooks"}:
        problems.append("hooks/hooks.json: the only hook is SessionStart, matcher compact")
    if set(hook) != {"type", "command"} or hook["type"] != "command" or not HOOK_TEXT.fullmatch(hook["command"]):
        problems.append("hooks/hooks.json: the hook may only echo a fixed string, in single quotes, with no shell syntax")
    elif "load sdlc:protocol" not in hook["command"] or "After a compaction" not in hook["command"]:
        problems.append("hooks/hooks.json: the reminder must say to load sdlc:protocol and follow After a compaction")
    elif "**After a compaction**" not in open(os.path.join(ROOT, P)).read():
        problems.append("hooks/hooks.json: points at an After a compaction rule the protocol no longer has")
    return problems


def caps(path, fm):
    if len(str(fm.get("name", ""))) > NAME_CAP or len(str(fm.get("description", ""))) > DESCRIPTION_CAP:
        return [f"{path}: name is at most {NAME_CAP} characters and description {DESCRIPTION_CAP}, the other harnesses' caps"]
    return []


def structural():
    problems = []
    skills = {d for d in os.listdir(os.path.join(ROOT, "skills"))}
    for path in files("skills/*/SKILL.md"):
        try:
            fm = frontmatter(path)
            if not fm or not fm.get("name") or not fm.get("description"):
                problems.append(f"{path}: frontmatter missing name or description")
            problems += caps(path, fm or {})
        except Exception as e:
            problems.append(f"{path}: frontmatter does not parse ({e})")
    try:
        example = json.load(open(os.path.join(ROOT, "settings.example.json")))
        schema = json.load(open(os.path.join(ROOT, "settings.schema.json")))
        version = json.load(open(os.path.join(ROOT, ".claude-plugin/plugin.json")))["version"]
        # release-please moves this URL with the version (release-please-config.json).
        url = f"https://raw.githubusercontent.com/KnobanLabs/sdlc/v{version}/plugins/sdlc/settings.schema.json"
        if example.get("$schema") != url:
            problems.append(f"settings.example.json: $schema must be {url}")
        if set(example) != set(schema["properties"]):
            problems.append("settings.example.json and settings.schema.json must list the same keys")
        # The people file /sdlc:setup writes: every kind, and nobody.
        kinds = set(json.load(open(os.path.join(ROOT, "answerers.schema.json")))["properties"]) - {"$schema"}
        shipped = json.loads(re.search(r"`sdlc-answerers\.json`.*?```json\n(.*?)```", open(os.path.join(ROOT, "skills/setup/references/scaffold.md")).read(), re.S).group(1))
        shipped.pop("$schema")
        if set(shipped) != kinds or any(shipped.values()):
            problems.append("scaffold.md's sdlc-answerers.json: lists every kind in answerers.schema.json, each empty")
    except Exception as e:
        problems.append(f"settings checks could not run ({e!r})")
    problems += compaction_hook()
    for path in files("skills/*/SKILL.md"):
        if os.path.basename(os.path.dirname(path)) not in ("protocol", "software-review", "animation-review") and "Load `sdlc:protocol` with the Skill tool" not in norm(open(path).read()):
            problems.append(f"{path}: must load sdlc:protocol with the Skill tool")
    for path in files("agents/*.md"):
        try:
            fm = frontmatter(path)
        except Exception as e:
            problems.append(f"{path}: frontmatter does not parse ({e})"); continue
        problems += caps(path, fm)
        name = os.path.basename(path)[:-3]
        if fm.get("name") != name or len(name) < 3:
            problems.append(f"{path}: name must match the file and be 3+ characters")
        if name in REVIEWERS:
            tools = {t.strip() for t in str(fm.get("tools", "")).split(",") if t.strip()}
            if not tools or tools & {"Agent", "Task", "Edit", "Write", "NotebookEdit"}:
                problems.append(f"{path}: reviewer must list tools, with no edit or spawn tools")
            if name == "software-reviewer" and not {"WebFetch", "WebSearch"} <= tools:
                problems.append(f"{path}: reviewer needs WebFetch and WebSearch to verify against sources")
        if fm.get("model") != "inherit" or "effort" in fm:
            problems.append(f"{path}: must use model: inherit and omit effort")
        if fm.get("experimental") != ({"cacheTtl": "1h"} if name in LONG_CACHE else None):
            problems.append(f"{path}: only {sorted(LONG_CACHE)} set experimental, to cacheTtl: 1h")
        for s in fm.get("skills", []):
            if s.split(":")[-1] not in skills:
                problems.append(f"{path}: loads missing skill {s}")
        loads = " and ".join(f"`{s}`" for s in fm.get("skills", []))
        if name not in REVIEWERS and f"If {loads} aren't both in your context in full (at the start, or after a compaction), load them with the Skill tool" not in norm(open(path).read()):
            problems.append(f"{path}: must reload its own skills with the Skill tool at the start and after a compaction")
    table = set(re.findall(r"^\|[^|]+\| `[a-z-]+` \| `([a-z-]+)` \|", open(os.path.join(ROOT, P)).read(), re.M))
    agents = {os.path.basename(f)[:-3] for f in files("agents/*.md")} - REVIEWERS
    for name in sorted(table - agents):
        problems.append(f"protocol org table lists agent {name} with no agents/{name}.md")
    for name in sorted(agents - table):
        problems.append(f"agents/{name}.md is missing from the protocol org table")
    local = {"profile.md", "exploration-log.md", "job.md", "ledger.md", "inbox.md", "standards.md", "risk-register.md", "owner.md", "setup.md", "brief.md"}
    for path in files("skills/**/*.md"):
        # A skill may keep references of its own, beside the protocol's.
        here = os.path.dirname(path)
        own = here if os.path.basename(here) == "references" else os.path.join(here, "references")
        for ref in re.findall(r"`(?:references/)?([a-z-]+\.md)`", open(path).read()):
            if ref not in local and not any(os.path.exists(os.path.join(d, ref)) for d in (os.path.join(ROOT, R), own)):
                problems.append(f"{path}: references missing file {ref}")
    return problems


# Context budgets (tokens, estimated at 3.7 characters each). Raise only on purpose.
BUDGETS = {"always_on_descriptions": 4100}  # raised from 3800 for the Animator and animation-review
# After a compaction Claude Code re-attaches only the first 5,000 tokens of each
# invoked skill. Its docs don't say how it counts them, and sizes here are
# estimates, so this leaves some room but can't guarantee a skill fits.
SKILL_CAP = 4700
FILE_BUDGETS = {  # files loaded by most agents or every conductor, about 5% headroom
    P: 4560,  # raised from 4300 for the after-compaction rule, and from 4500 to keep every role off question issues; stays under SKILL_CAP
    R + "github.md": 2000,
    R + "workspace.md": 1950,  # raised from 1780 for heavy-run locks, pushing after every commit, and deleting temp files by name
    R + "templates.md": 1550,  # raised from 1300 for the inbox entry's decision layout
    R + "conducting.md": 2880,  # read by every conductor; raised from 2400 for commands in plain words, work left running alone, and keeping job.md current, and from 2660 for the limit on unmerged work
    R + "deciding.md": 1670,  # read before any design, build, review, or question; raised from 1490 for the second opinion on each recommendation
    R + "approvals.md": 1320,  # raised from 1250 for pull requests the merge queue removes
    SI: 2370,  # read by every conductor whose repository has a people file
    R + "stopping.md": 500,  # raised from 400 for agents that die mid-task
    R + "harness.md": 1900,  # read by every agent outside Claude Code, and by none inside it
}


def budgets():
    problems = []
    est = lambda text: round(len(text) / 3.7)
    for rel, limit in FILE_BUDGETS.items():
        size = est(open(os.path.join(ROOT, rel)).read())
        if size > limit:
            problems.append(f"BUDGET: {rel} is ~{size} tokens (limit {limit})")
    for path in files("skills/*/SKILL.md"):
        size = est(open(path).read())
        if size > SKILL_CAP:
            problems.append(f"BUDGET: {os.path.relpath(path, ROOT)} is ~{size} tokens, past the compaction cap {SKILL_CAP}")
    listing = 0
    for path in files("skills/*/SKILL.md") + files("agents/*.md"):
        try:
            fm = frontmatter(path) or {}
        except Exception:
            continue  # structural() reports frontmatter that doesn't parse
        if fm.get("disable-model-invocation"):
            continue
        listing += est(str(fm.get("description", ""))) + 9
    if listing > BUDGETS["always_on_descriptions"]:
        problems.append(f"BUDGET: always-on descriptions are ~{listing} tokens (limit {BUDGETS['always_on_descriptions']})")
    return problems


def main():
    failures = structural() + budgets()
    for decision, pattern, rx in RULES:
        targets = files(pattern)
        if not any(re.search(rx, norm(open(p).read()), re.I | re.S) for p in targets):
            failures.append(f"MISSING: {decision}  [{pattern}]")
    for decision, pattern, rx in FORBIDDEN:
        for p in files(pattern):
            if p.endswith((".md", ".json", ".py")):
                if re.search(rx, norm(open(p, errors="ignore").read()), re.I):
                    failures.append(f"RETURNED: {decision}  [{os.path.relpath(p, ROOT)}]")
    for f in failures:
        print(f)
    print(f"{len(RULES)} decisions, {len(FORBIDDEN)} removals, structure: "
          f"{'all checks passed' if not failures else f'{len(failures)} failure(s)'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
