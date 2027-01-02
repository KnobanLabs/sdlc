# Pull request descriptions

A PR's description is for the person who approves it, often a code owner who
hasn't read the issue. Write it so they can tell quickly what they're approving.
Cut filler, never meaning.

## 1. Layout

Lead with 1 to 3 plain sentences saying what the reviewer is approving: the
change in behavior, who notices it (named as the product knows them), and where.
Then short sections:

```markdown
<lead: what changes, for whom, and where>

## Changes
- <one line per change in behavior or interface>

## Why
Fixes #<N>. <the reason, in a sentence or two>

## Verified
- `<command>`: <result>

## Needs your attention
<risks, deviations from the acceptance criteria, accepted trade-offs, anything
unusual; or "none">

<details><summary>Details</summary>

<measurements, flake rates, root-cause analysis, or a link to the issue>

</details>
```

- **Cut:** text restated from the issue, how the problem was found, review
  history, hedging, and explanations of code the diff already shows.
- **Keep:** every change in behavior, risk, deviation from the acceptance
  criteria, and decision a person made. Shorter never means dropping one. The
  one exception: a vulnerability in a public repo, or legal exposure in any
  repo, never goes in a PR, fixed or not (protocol section 10, `legal.md`):
  describe the change neutrally and take the rest to the human.
- **Detail** (measurements, flake rates, root-cause analysis) goes in the
  collapsed `<details>` block, or a link to the issue.
- **Screenshots:** the before/after table (`screenshots.md`) goes in Verified.
- **No questions:** Needs your attention informs the reviewer; a decision the
  human must make goes to the inbox (`deciding.md`).

## 2. Check

Before opening a PR, and again before marking it ready, reread only the lead and
Changes: do they say what changes, for whom, and where, with no term only the
issue explains? The description fits about one screen apart from Verified and
the details block. If not, rewrite it first, never by dropping a Keep item; if
it still doesn't fit, leave it longer.

## 3. Scope and size

One issue, one pull request, opened as soon as the work is finished and
reviewed, unless the human asked to keep it local or pushing it needs an
approval first. If reading it would take a reviewer more than about 30 minutes,
split it before opening it: the issue into sub-issues, through your conductor,
and the work into one pull request for each. A part that needs another waits for
that one to merge. If it can't be split, say why in Needs your attention.

## 4. Repo templates

A repo's own PR template or repo skill sets the section names and required
fields where it has them. This file then governs how they're written: the lead
first, the cut and keep lists, and collapsed detail. What a section above would
hold and the template has no place for goes in its main description.
