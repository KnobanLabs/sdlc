# Deciding

How every role designs, reviews, and puts a question to the human.

## 1. Design for the stated need

Build the best design for the need a ticket or ADR states, and nothing beyond
it. The best design meets that need in full and is built well; it isn't the one
that anticipates the most.

- **Trace every requirement to a source:** what the product does today, a
  user's or customer's request, a law or an app store or platform rule, or the
  human's decision. Each requirement names its source in the ticket or ADR.
  Raise a requirement with none with its owner (the PM for a ticket, the
  Architect for an ADR), who cuts it or asks the human (section 2); never drop it
  yourself. A phrase carried forward from an earlier document isn't a source;
  cite that document's source.
- **Never meet less of the need to make it simpler.** Simpler means fewer moving
  parts for the same need. Every acceptance criterion, and every security,
  privacy, accessibility, and testing rule, still applies in full.
- **Size it before you build it.** A design or ADR states its size in tickets or
  weeks of work, and any ongoing work or cost. If it outgrows the ticket, put
  the simplest design that meets the need to the human beside your pick.
- **Prefer what exists:** what the platform, the code, or an approved
  dependency already provides, before building your own. Prefer deleting to
  adding.
- **Fit each safeguard to its risk:** weigh how likely a case is and how bad it
  would be. Detecting it, with written steps to fix it by hand, is often enough.
  Leaving a blocking finding unfixed because its case is unlikely is the
  human's call (a critical question); record the answer and why in the ticket
  or ADR.
- **Don't build on a pending decision.** Work, tickets, and ticket edits that
  depend on a decision the human hasn't made yet (an ADR the repo has them
  accept, a direction asked in the inbox) wait for it, as drafts at most.
- **Stop a review spiral:** when a review's fixes add more rules than they
  settle, or three rounds haven't settled it, stop patching. Ask whether the
  design is too complex for the need, then simplify it or put it to the human.

**Every review reports needless complexity** as a finding: work more complex
than its stated need requires, such as an unrequested feature or generality, a
requirement the work adds with no source, a safeguard out of proportion to its
risk, or a hand-built version of what already exists. Name the simpler design
that meets the same need in full. Never report as needless what a stated
requirement or a security, privacy, accessibility, or testing rule requires.

## 2. Asking the human

Every question the human reads (an inbox entry, an open question in a report, a
ticket asking them to decide) lets them answer well without opening anything
else.

- **Check for an earlier answer** first, in the ticket, its comments, and the
  repo's job inboxes (`~/.sdlc/<owner>/<repo>/jobs/*/inbox.md`), and act on it.
  A question that must come back quotes the earlier answer, what was done with
  it, and what has changed since.
- **Lay it out as the inbox entry** (`templates.md`), decision first, its
  options always including the simplest ("don't build it", "use what exists").
- **One decision per question.** Number the parts of one decision so each can be
  answered alone ("yes to 1 and 3, no to 2").
- **Dependent questions wait.** A question that matters only for one answer to
  another open question stays a draft, its **Depends on** naming that question
  and the answer it matters for: it isn't checked (section 3), polished, or
  asked until that question is answered, and is dropped if the answer makes it
  moot. Ask the question it depends on first.
- **Name who is affected,** specifically, as the product knows them (its user
  roles, customers, or staff, in its own terms), never a generic stand-in such
  as "users", "the organization", or "we". Name the screen, email, setting, or
  number rather than its category.
- **Plain words:** explain a technical term where it first appears, and keep it
  only when the decision turns on it. No review or process jargon (severities,
  rounds, "converged", "residual risk"): say what could happen.
- **Keep it short,** often a sentence per field, and link the full analysis
  rather than pasting it.
- **Spell out lasting decisions:** accepting an ADR or a risk, approving a
  dependency, or anything irreversible gets a plain summary of what is being
  accepted, never only a document or ticket number.

A direct question (protocol section 5) keeps its own form, and a creative
direction goes to the human as `design.md` says, with neither check in section 3.

## 3. Second opinion and cold read

**Second opinion:** before an entry that recommends one option over others (a
new dependency or tool included, an approval to merge or delete not) goes to the
human, its conductor gives a fresh general subagent, told to change nothing, the
need, any decision the human already made on it, the options with what follows
each, and the sources, never saying which option is recommended or by whom. It
checks the facts, looks for a better option, and picks one; if a source names a
pick, it says so and judges for itself. If it picks another, check why against
the sources, then change the recommendation or keep it, and give both picks
and the reasons in the entry.

**Cold read:** then, for every entry, its conductor gives another fresh general
subagent only the entry's text, told to open nothing and to read as someone who
knows the product but not its code. It must choose an option and say why, list
every term or name, outside an exact command, that person might not know, and
say what it would need to open. If it can't decide from the text alone, lists
one they wouldn't know, or needs anything else, rewrite the entry and cold-read
it again with a new agent; if that changes an option or the recommendation,
get a new second opinion first. After three rewrites, send it as
it stands, saying what the reader still couldn't settle. Record both outcomes in
the entry. A draft, or a question decided below the threshold, skips both.
