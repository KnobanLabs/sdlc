# Security Policy

## Supported Versions

Only the latest release receives security fixes. Claude Code updates an
installed plugin when its version changes, so a fix reaches users through a new
release.

## Reporting a Vulnerability

**Do not open a GitHub issue for security vulnerabilities.** Report them
privately through GitHub's
[private vulnerability reporting](https://github.com/KnobanLabs/sdlc/security/advisories/new)
(the repository's **Security** tab, **Report a vulnerability**).

Include as much detail as possible:

- A description of the vulnerability and its potential impact
- Steps to reproduce or a proof-of-concept, such as the prompt, repository
  content or issue text that leads an agent astray
- The plugin version (`claude plugin details sdlc`), and the agent CLI you ran
  it in with its version (`claude --version`, or Codex CLI's, Copilot CLI's or
  Antigravity CLI's)
- Any suggested mitigations

You can expect an acknowledgement within 72 hours and a resolution timeline
within 14 days for confirmed issues.

## Patching

A critical advisory in a dependency is patched within 72 hours of reaching the
maintainer. Dependabot alerts report each one, and its security update pull
requests carry the fix where one is published.

## Secrets

Secret scanning and push protection are on for the repository, and the
pre-commit hook and CI scan every change with Trivy (`CONTRIBUTING.md`, _Secret
scan before each commit_). A secret that reaches a commit is treated as leaked:
revoke and replace it first, then remove it from the history.

## Threat Model

The plugin is instructions: Markdown skills and agent definitions that Claude
Code loads into a user's sessions. Its one hook runs after a compaction and
only `echo`es a fixed reminder to reload the protocol, reading no input, files,
environment or network. It ships no MCP servers or executables, and stores
nothing of its own beyond the files its agents write in `~/.sdlc/`. The rule
checks keep it that way. They fail on:

- any other hook, or any other key in the hooks file;
- a manifest key other than its metadata, or a plugin-root file or folder the
  plugin doesn't have today, which covers servers, executables, settings and
  every other component Claude Code can load;
- a skill's `hooks` or `shell` frontmatter, or a `!` shell command in a skill;
- a marketplace entry that holds more than metadata or points anywhere but
  `./plugins/sdlc`.

Claude Code and Codex CLI are tested and supported. Copilot CLI and Antigravity
CLI are experimental. For hosts beyond Claude Code the plugin adds a second
manifest that must match the first, a Codex catalog with the one entry, and
`rules/AGENTS.md`, the same reminder as fixed text that Antigravity keeps in
context. None of them runs anything: the rule checks hold those files to that
shape, and keep out a root `plugin.json`, which would change what Copilot CLI
loads. Codex runs the hook only after the user trusts it. Copilot CLI has no
compaction event for it to match, and discards a hook's plain-text output if it
runs one anyway; Antigravity doesn't read the file. The Codex smoke test
covered skill discovery and worker dispatch. Hook behavior on these three
hosts is based on their documentation and hasn't been tested.

Its agents run inside the user's Claude Code, or one of those other hosts, with
that session's permission settings, and act through the user's own `git` and
`gh` credentials. They read untrusted text as part of their work — repository
files, issues, pull
requests, comments and web pages. In a repository the user owns that holds
`.github/sdlc-answerers.json`, a comment from someone the job asked, someone the
file lists for that kind of question or under `default` who is assigned to it, or
someone any of them or the user handed it to, can settle that question, but never
an approval; whoever can change that file on the default branch chooses who is
asked.

Its approval rules (what waits for the user, what an agent may write and
where) are enforced by those instructions, not by hooks; the plugin README's
_Known gaps_ says so. The host's own permission prompts, sandbox and settings
stay the user's enforced boundary, and the instructions tell an agent to report
a refusal, never to work around it.

### In scope

- Plugin instructions that lead an agent to act beyond its stated approvals:
  writing outside the user's own repositories, running destructive or
  irreversible operations without asking, or posting on the user's behalf
- Plugin instructions that lead an agent to disclose secrets, credentials or
  private data, such as into an issue, a pull request or a commit
- Content in a repository, issue or web page that the plugin's instructions
  make an agent follow as if it were the user's request (prompt injection the
  instructions should guard against)
- This repository's workflows, release process and marketplace catalog, such as
  a way to get unreviewed content into a release or into what `/plugin install`
  fetches

### Out of scope (by design)

- Vulnerabilities in Claude Code or another host itself, or in a model's
  behavior apart from what these instructions ask of it: report those to its
  vendor
- Anything a user's own permission settings on their host allow, such as
  auto-approved commands
- Unpatched copies: a user who hasn't updated to the latest release
