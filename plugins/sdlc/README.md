# sdlc

sdlc runs software and marketing work on any GitHub repository through an org
of agent roles. You set the agenda and a conductor staffs the smallest team
that can do the job. The plugin is tested and supported on **Claude Code** and
**Codex CLI**.

## Quick start

1. Install from the KnobanLabs marketplace. For **Codex CLI**, follow the
   [Codex CLI setup](#codex-cli), then continue with step 2. In **Claude Code**,
   run these commands in a session:

   ```
   /plugin marketplace add KnobanLabs/sdlc
   /plugin install sdlc@KnobanLabs
   ```

2. Copy `settings.example.json` to `~/.sdlc/settings.json` and list the
   users, organizations, and repositories that count as yours
   ([Settings](#settings)).
3. **Claude Code only** — turn off attribution in `~/.claude/settings.json`.

   ```json
   { "attribution": { "commit": "", "pr": "" } }
   ```

4. Have `gh` 2.99+ authenticated, with the `project` scope if you use GitHub
   Projects (`gh auth refresh -s project`), and (for UI work) a browser MCP such
   as Chrome DevTools configured. For animated films, have a tool that renders
   frames (such as Blender), or an image model for a painted film; a video
   encoder (such as `ffmpeg`); and sources for
   voice, effects, and music if the film has sound. The Animator checks what
   you have before it starts, and tells you what is missing and what it will
   do without it; `skills/animator/references/tools.md` lists what it
   recommends for each need.
5. **Claude Code only** — keep nesting on (the default). Workers spawn their own
   reviewers, which needs `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` of at least 2;
   workstream leads need 3 (the default). Conductors check this and
   `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` at job start and tell you if either is
   too low.
6. Starting a project, or bringing an existing repository or GitHub Project in
   line? Run `$sdlc:setup` in Codex CLI or `/sdlc:setup` in Claude Code. It asks
   what you want to build and how, recommends
   an answer to every setup question, and then creates or adjusts the
   repository, its settings and protections, and a Project board with its
   fields, views, and workflows. A team you choose then seeds the backlog.
7. Ask for work: "Engineer, fix #57", "QA, find bugs", "CEO, work tickets #12
   to #18 and QA the app". A role invoked without a task asks what to work on.

## Settings

Conductors read `~/.sdlc/settings.json` and pass ownership and standing orders
on in each worker's brief; the legal roles read `jurisdictions` there too. Start from `settings.example.json`;
a key you leave out takes its default. Its `$schema` line points your editor at
`settings.schema.json` as of that release, for completion, descriptions, and
checks as you type; after updating the plugin, change its tag to the new
version so keys added since are recognized. A filled-in file:

```json
{
  "owned": {
    "users": [{ "name": "my-second-account", "host": "github.com" }],
    "organizations": [{ "name": "my-org", "host": "github.com" }],
    "repositories": [{ "name": "some-org/shared-tooling", "host": "github.com" }]
  },
  "jurisdictions": ["US-ID", "EU"],
  "inbox_threshold": "high",
  "span": 8,
  "unmerged_limit": 5,
  "standing_orders": ["Write user docs in British English."]
}
```

| Key | Default | What it sets |
|---|---|---|
| `owned` | Your own account only | Repositories owned by these users and organizations, and the repositories listed, count as yours: writes there need no approval, except dangerous operations and new dependencies and tools. Each entry needs its `host` (`github.com` or an Enterprise Server host). Enterprises can't be listed |
| `jurisdictions` | None: the legal tree asks first | Where legal and compliance analysis applies, as countries or states |
| `inbox_threshold` | `high` | Questions at or above this priority (`low`, `medium`, `high`, `critical`) wait in the inbox for you; below it, conductors decide and report. Conductors never decide critical questions, including every approval |
| `span` | `8` | Tasks one conductor coordinates directly per run. Larger jobs split into workstreams of at most this many tasks, each under a workstream lead |
| `unmerged_limit` | `5` | Finished pull requests of one job that may wait for a person before its conductor starts nothing that would add another |
| `standing_orders` | None | Instructions every role follows, one string each |

If the file doesn't parse, nothing counts as yours until you fix it, and the
roles say so.

## Shared questions

By default, questions wait for you alone. To let other people answer them on
GitHub, without running sdlc, add `.github/sdlc-answerers.json` to the default
branch of a repository you own (`/sdlc:setup` offers to):

```json
{
  "product": ["sam-example"],
  "technical": ["lee-example", "kim-example"],
  "default": []
}
```

The kinds are `technical`, `product`, `marketing`, `legal`, `security`,
`privacy`, `operations`, and `default`.

- **Who is asked:** each question becomes an issue assigned to the people listed
  for its kind. If any of them, other than the person running the job, wrote its
  ticket or is assigned to it, only they are asked. A kind with nobody listed
  goes to `default`; with nobody there either, the question stays in your inbox.
  Changing the file doesn't move questions already asked.
- **How they answer:** with an option's number or in their own words. Someone who
  runs sdlc can also use `/sdlc:inbox`, if their own settings count the
  repository as theirs (`owned`).
- **Handing it on:** assign someone else to the issue, who can then decide. GitHub
  needs at least triage access for that. Without it, reply with who should decide,
  and the job asks the person running it to assign them. Someone who wasn't asked
  can't assign themselves in, unless the file lists them for that kind or under
  `default`.
- **When replies are read:** whenever the job plans work or stops, and on
  `/sdlc:inbox` and `/sdlc:resume`. A stopped job doesn't watch for them.
- **What is never posted:** approvals and scope changes, which stay with the
  person running the job, in their own session (no comment approves anything);
  unfixed vulnerabilities, legal exposure, and personal or customer data; and a
  question that can't be answered from its text alone.

Anyone who can see the repository can read the issues.

## The org

| Tree | Roles (skill) |
|---|---|
| Leadership | CEO (`ceo`) |
| Technology, under the CTO (`cto`) | Architect, Engineer, QA, Security, Release (`architect`, `engineer`, `qa`, `security`, `release`) |
| Marketing, under the CMO (`cmo`) | Brand Designer, Animator, Content Writer, Community (`brand-designer`, `animator`, `writer`, `community`) |
| Legal, under the Chief Legal Officer (`clo`) | Compliance Officer, Privacy Counsel, IP Counsel (`compliance`, `privacy`, `ip`) |
| Product, under the Chief Product Officer (`cpo`) | PM, Data Analyst, Product Designer (`pm`, `analyst`, `product-designer`) |

Skills are invoked as `/sdlc:<skill>`. Any role invoked directly runs its own job.
`/sdlc:setup [owner/repo] [project]` sets up a new project, or adopts an
existing repository or Project; `/sdlc:inbox` answers waiting questions;
`/sdlc:software-review` reviews any change; `/sdlc:animation-review` reviews
any animation or video; `/sdlc:clean [owner/repo]` sweeps
what stale jobs left on your machine, after you confirm its plan.
`/sdlc:stop` brings every agent to a safe stop (finishing its current step,
committing and pushing work in progress, stopping its processes);
`/sdlc:resume` continues from there, in this session or a new one; and
`/sdlc:transfer` stops the work and gives you a prompt that picks it up in a
new session.

## What to expect

- **Inbox:** questions wait in an inbox instead of interrupting you, one per
  job; `/sdlc:inbox` asks only the current session's questions, so two sessions
  running side by side never mix them
  ([shared questions](#shared-questions) assigned to you are the exception). A
  conductor asks you directly only what to work on (when you give it no task)
  and fit checks (when you've picked the wrong entry point). Run
  `/sdlc:inbox` (or say "ask your questions now") to hear the decisions made on
  your behalf and answer what's waiting. Questions below your threshold
  (`/sdlc:inbox medium`, a "threshold: medium" in your request, or
  `inbox_threshold` in settings; default `high`) are decided by the conductor.
  Conductors never decide critical questions, including every approval. Work
  that depends on an answer waits; everything else continues, up to the limit on
  unmerged work below. When nothing else can proceed, the conductor stops and
  tells you how many questions are waiting. Each question leads with the
  decision and one recommendation, sets the simplest option (often "don't build
  it") beside it with its cost and risk, and names who is affected. Before it
  reaches you, a second agent checks any recommendation by picking an option
  without being told it (you see both if they differ), and a third tries the
  question on its text alone. A question
  you already answered isn't asked again unless something changed.
  A question that matters only for one answer to another waits as a draft until
  that one is answered, and is dropped if it no longer matters.
- **Unmerged work:** nothing is built on work that hasn't merged, and once 5 of a
  job's finished pull requests wait for a person (`unmerged_limit` in settings),
  the conductor starts nothing that would add another. It tells you who has to
  approve what, helps those merge, and otherwise sits idle, so reviews stay
  small. Raise the limit or tell it to go on, and it does, after naming the cost.
- **Reports:** until the roles checking something (QA, Security, legal) report,
  a conductor gives you no conclusion on it, or labels each claim checked or
  assumed. Progress counts issues closed as not planned apart from completed
  ones, since GitHub's sub-issue and milestone progress counts both as done.
- **Designs fit the stated need:** agents trace each requirement to a source
  (what the product does today, a request, a rule, or your decision) and build
  what it needs in full, nothing beyond, and every review reports needless
  complexity.
  Nothing is built on a decision you haven't made yet.
- **Approvals:** in your repos, agents act within their roles; dangerous,
  destructive, or irreversible operations, new dependencies and tools, and any
  write elsewhere, wait for you.
- **Public repositories:** GitHub blocks `pull_request_target` in them unless
  an Actions policy allows it ([its default policy](https://gh.io/securely-using-pull_request_target#default-policy-for-pull_request_target)),
  so `/sdlc:setup` plans a repository policy that allows it for
  `~PR Preparation` alone, scoped by its `workflow_path`. A policy without that
  scope would restrict every workflow in the repository. A public repository
  set up before this has pull requests stuck on `pr-lint-title`. In its
  **Settings**, under **Actions**, **Policies**, create an **Active** policy
  that targets `.github/workflows/pr_preparation.yaml` alone and allows only
  the `pull_request_target` event. Then edit the title or body of each stuck
  pull request so the check runs.
- **Tickets:** whichever role picks up a ticket assigns it to you and keeps its
  status current (Todo, In Progress, In Review, Done), whether or not the work
  touches code. Work needing several roles is split into sub-issues, one per role.
  When the repo has a related GitHub Project, every ticket the org files or
  triages goes into it with every field populated.
- **Cleanup is automatic:** an agent stops its processes and frees its ports,
  containers, test data, and temp files before it reports, and its conductor
  removes its worktree as soon as it hands over, so rework starts in a fresh
  one. A stopped or blocked agent keeps its worktree, without the dependencies
  and build output an install recreates. The branch and ticket claim stay for
  rework until the pull request merges, or the conductor signs off on non-code
  work. What a job leaves behind when it never finishes (a closed session, a
  stopped job), `/sdlc:clean` finds once it's untouched for 7 days, and removes
  after you confirm its plan. It keeps job folders and anything it doesn't
  recognize.
- **Only the technology tree commits.** Other roles keep work in
  `~/.sdlc/<owner>/<repo>/` and hand repo changes over.
- **Legal and compliance** work is informational analysis, not legal advice.
  It names its jurisdictions (`jurisdictions` in settings), cites dated
  sources, keeps exposure private, says when you need a licensed attorney, and
  can block a delivery on a high-risk finding until you fix it or accept the
  risk. License audits belong to IP Counsel, not Security.
- **No attribution:** agents write as you, and never post to social platforms
  (they draft; you post).
- **Every repo change** passes `sdlc:software-review`; UI PRs include before and
  after screenshots unless the repo's guidance says otherwise.
- **Pull requests** cover one issue each and open as soon as the work is finished
  and reviewed. One that would take a reviewer more than about 30 minutes is
  split first, or its description says why it can't be.
- **Pull request descriptions** lead with what the reviewer is approving, then
  one line per change, why, how it was verified, and what needs the reviewer's
  attention. They cut filler (restated issue text, how the problem was found,
  review history, hedging), never a change, risk, or decision, and fold long
  detail into a collapsed block. A vulnerability in a public repo, or legal
  exposure in any repo, is left out and taken to you instead.
  A repo's own PR template or skill sets the sections; the rule still governs
  how they're written.
- **Animated films** are built in code by the Animator, or painted by an image
  model and cut to voices and sound, and pass `sdlc:animation-review`: a cold
  viewer who isn't told the story, a frame-by-frame continuity check, and a
  craft and sound check. A painted film's scenes first pass its `pictures`
  stage: one reviewer for bodies, one for places. Before pictures are painted
  in bulk, the Animator asks you to show a rough version to people who don't
  know the story, and you approve pictures and sounds on a local page. A large
  crew of reviewers and makers runs only when you ask for one. No agent can
  watch motion or hear sound; they work from frames, measurements, and the
  spoken lines, and say so. Watch a film yourself before you publish it. A
  long film is set up by one Animator, made in sequences by several at once,
  each owning its own files, then assembled and reviewed whole by one. What
  a film teaches (a fault the checks missed, a trap in a tool, what you said
  after watching) is kept in `marketing/animation-lessons.md` and read before
  the next film.
- **Animation pilots** use `/sdlc:animation-pilot` to plan a short sequence
  before committing to a production method. Check camera coverage, dialogue
  timing and prop continuity across cuts, and put the hardest thing the film
  needs, usually a speaking face, in the first trial. The Animator still owns
  production and its reviews. The pilot's guides also serve the stages of an
  illustrated film.
- **Model, effort, and speed** (normal or fast mode) follow your session for
  the whole tree, reviewers included, unless you ask for a different model or
  effort for a role (which then covers everything that role starts) or a job.
  Speed can't be set per agent. Agent files use `model: inherit` and no
  `effort`.
- **Prompt cache:** the CTO, CPO, Engineer, and QA agents often wait more than
  five minutes for workers, tests, or CI, so they ask for a one-hour prompt
  cache instead of rewriting their context after each wait. It needs Claude Code
  2.1.248 or newer, and Claude Code ignores it while a subscription is using
  usage credits. Your own `subagentPromptCacheTtl` setting overrides it.
- **Heavy runs** (full test suites, browser tests, builds, renders) run at most
  two at once per machine, or the limit in the repo profile; the rest queue,
  and every required check still runs.
- **Interruptions:** workers push after every commit, so one cut off by a usage
  limit, a sign-in failure, or a crash is resumed from its branch.
- **Merge queue:** a pull request the queue removes for a failure the change
  can't explain is requeued once after its log is read, and the check is filed
  as flaky if it then passes.
- **Large jobs:** a conductor coordinates at most 8 tasks per run directly
  (`span` in settings). Beyond that, the work splits into workstreams, each run
  by a workstream lead (a CTO, CMO, CLO, or CPO in lead mode) that staffs,
  integrates, and, for technical work, merges its slice. The top conductor
  dispatches every lead and keeps cross-workstream integration. Workers return
  a short summary and save full reports to the job folder, keeping each
  conductor's context small.

## Layout

| Path | Contents |
|---|---|
| `skills/protocol/` | The shared protocol every role loads, plus references (conducting, workstreams, stopping, approvals, workspace, GitHub, PR descriptions, screenshots, repo profile, legal, design, deciding, shared inbox, templates, and `harness.md`, which tells agents outside Claude Code what each Claude Code tool and setting means on their host) |
| `skills/<role>/` | Twenty role skills, plus `clean`, `inbox`, `resume`, `setup`, `stop`, `transfer`, `software-review`, `animation-review`, and `animation-pilot` |
| `skills/animator/references/tools.md` | What an animated film needs (rendering, encoding, voice, effects, music, transcription, post-production), the tools recommended for each, and the fallback without one |
| `skills/animator/references/illustrated.md` | The method for a film of painted pictures, voices, and sound: its stages and what closes each, the viewing before bulk painting, approvals tied to files, and the last check |
| `skills/animation-pilot/references/` | Guides for each stage: story, visuals, continuity, voice, motion, finishing, review pages, Blender, and a trial sheet |
| `skills/animation-review/references/swarm.md` | How a large crew checks and repairs a finished film, only when you ask for one |
| `skills/setup/references/` | Setup's interview and defaults, its GitHub setup (settings, rulesets, the Project and its views, and the steps that need a browser), and the files it writes |
| `agents/` | Worker definitions for every role except the CEO, plus the read-only `software-reviewer` and `animation-reviewer` |
| `answerers.schema.json` | The format of a repository's `.github/sdlc-answerers.json`. The rules are in `skills/protocol/references/shared-inbox.md` |
| `hooks/hooks.json` | One `SessionStart` hook for compactions. It prints a fixed reminder to reload `sdlc:protocol` and the role's skill, because a resumed session's first compaction can restore no skills. It runs in every session with the plugin, adding about 90 tokens per compaction, and runs nothing but `echo` |
| `.antigravity-plugin/plugin.json` | The manifest Antigravity CLI reads, the same as `.claude-plugin/plugin.json`. Codex CLI and Copilot CLI read Claude Code's |
| `rules/AGENTS.md` | The compaction reminder as an Antigravity always-on rule, since Antigravity has no hook that fires after a compaction. About 90 tokens each turn, on Antigravity only; it is text and runs nothing |
| `evals/` | Behavior cases for `claude plugin eval`, each run with and without the plugin: routing to each role (tag `smoke`), protocol rules such as fit checks and team planning (`protocol`), and untrusted ticket and comment text (`security`) |
| `tests/check_rules.py` | Verifies every recorded decision is still stated and removed features stay removed. It also enforces token budgets on the files agents load most. Run `python3 tests/check_rules.py` after any edit (needs PyYAML); update its entry when a decision changes, and raise a budget only on purpose |

Local state lives in `~/.sdlc/`: settings, and per-repo profiles and jobs.

## Known gaps

- With nesting off, or an older Claude Code that lacks it, workers can't spawn
  reviewers; conductors then run the rounds and route fixes to a technology
  worker.
- Approval rules are enforced by instructions, not hooks. Plugin agents can't
  limit Bash to specific commands, so the reviewers' read-only Bash use is an
  instruction too (they have no edit or spawn tools, but can read GitHub and
  the web to verify behavior).
- Agent teams are optional and experimental; everything works without them.
- See [Other agent CLIs](#other-agent-clis) for host-specific limits.

## Other agent CLIs

The Codex smoke test covered skill discovery and dispatching a QA worker.
GitHub Copilot CLI and Antigravity CLI remain **experimental and untested**.
Outside Claude Code, agents read `skills/protocol/references/harness.md` for
their host's equivalent of each Claude Code tool and setting. The quick start
above applies, apart from the Claude Code settings in steps 3 and 5.

On every host the org writes job state under `~/.sdlc/` and reaches GitHub with
`git` and `gh`. Where a host's sandbox or permission mode blocks either, allow
that path and those commands in the host's own settings, or approve them when
asked. Agents are told to report a refusal to you, never to work around it.

### Codex CLI

- **Install:** `codex plugin marketplace add KnobanLabs/sdlc`, then
  `codex plugin add sdlc@KnobanLabs`, and start a new session.
- **Trust the hook:** open `/hooks` and trust the plugin's one hook, the same
  `echo` Claude Code runs after a compaction. Codex doesn't run it until you
  do, and runs it in the main session only.
- **Raise the agent limit:** Codex allows 3 spawned agents at once by default,
  counted across the whole tree, which is one worker and its two reviewers. To
  run workers side by side, set `max_concurrent_threads_per_session` under
  `[agents]` in `~/.codex/config.toml` (12 runs four). On an older model whose
  subagents can't spawn their own, also set `max_depth = 3` there. Conductors
  tell you when a limit is too low for the plan.
- **Sandbox:** add `~/.sdlc` to `sandbox_workspace_write.writable_roots`, and
  allow the sandbox network access for `git` and `gh`. Codex keeps a
  repository's `.git` read-only in its sandbox whatever you allow, so each
  worktree, commit and other git write asks for your approval.
- **Skills** are invoked with `$`, not `/` (`$sdlc:setup`); `/skills` lists
  what Codex calls each.
- **Gaps:** a Codex plugin can't ship agents, so each role is a general
  subagent given its role in its brief. Subagents get no worktree of their own,
  so workers that write files make one under
  `~/.sdlc/<owner>/<repo>/worktrees/`. Questions arrive as plain text. Codex can
  add a `Co-authored-by: Codex` trailer with no local setting to turn it off;
  agents strip it before pushing.

### GitHub Copilot CLI

- **Install:** `copilot plugin marketplace add KnobanLabs/sdlc`, then
  `copilot plugin install sdlc@KnobanLabs`.
- **Attribution:** set `includeCoAuthoredBy` to `false` in
  `~/.copilot/settings.json`.
- **Agent limit:** how many agents run at once depends on your Copilot plan,
  from 2 to 32. At 4, a conductor runs one worker and its reviewers at a time.
  `subagents.maxConcurrency` in `~/.copilot/settings.json` raises it only on
  usage-based billing.
- **Skills:** Copilot may list them by bare name (`/setup`, `/stop`) instead of
  `/sdlc:<skill>`; `/skills` shows what it calls each. `/resume` is Copilot's
  own command, so the plugin's resume skill may not be reachable there.
- **Gaps:** the compaction hook never fires, since Copilot has no event after
  a compaction; the protocol's own rule covers it. Subagents get no worktree of
  their own, as on Codex. Nothing lets an agent stop another, so
  `/sdlc:stop now` asks you to stop what is still running from `/tasks`. A
  skill of your own with the same name as one of the plugin's takes its place.
  Copilot documents plugin agents as `*.agent.md` files, which the plugin's
  aren't; if it doesn't load them, each role is a general subagent given its
  role in its brief.

### Antigravity CLI

- **Install:** clone this repository, then run
  `agy plugin install /path/to/sdlc/plugins/sdlc`. To update, pull and install
  again.
- **Permissions:** sandboxed commands have no network by default, and writes
  to hidden folders such as `~/.sdlc/` ask first. Allow them in its
  [permission settings](https://antigravity.google/docs/permissions).
- **Gaps:** Antigravity loads the plugin's `agents/` folder, but those files'
  frontmatter is written for Claude Code and isn't documented to work there, so
  each role is a general subagent given its role in its brief. If the install
  rejects the agent files, please report it. Stopping an agent with
  `/sdlc:stop now` deletes its worktree, so agents are asked to commit first.
  No setting for commit attribution is documented; agents strip it.
