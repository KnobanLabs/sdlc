# Collaborative review

## Independent assignments

Recommend one driver (GPT-6.3 Astra or Claude Opus 5.6) and a review team
using **both** families. Aim for two or more distinct GPT-6.3 Astra
subagents and two or more distinct Claude Opus 5.6 subagents across rounds.
The driver does not count as a reviewer. Repeated prompts to one agent
count as one perspective.

For a storyboard pass, one Astra reviewer can check staging and another
can trace missing references. One Opus reviewer can check emotional clarity
and another can track continuity across cuts. Rotate assignments to avoid
confounding model choice with the question. Keep findings independent until
adjudication. Check corrections against the same evidence.

Apply this preference across the workflow within the protocol's staffing
rules. Keep one reviewer per prescribed lens and preserve the fresh cold
viewer. Do not add extra lenses or rounds to reach a headcount. Ask the
conductor about additional specialist checks. Inherit the session settings
unless the human explicitly requests an override. Follow the protocol for
effort and unavailable models. Verify and report the actual assignments.

## Review in rounds

Use the Animator's required animatic and final reviews. The film's author
runs `sdlc:animation-review`. Its reviewer roles, round limits and stop
conditions apply. If the Agent tool is unavailable, report review pending.
For additional specialist work ask the conductor. The columns below give
complementary questions to check at each stage.

Keep the cold viewer independent. After individual findings arrive, compare
the evidence, identify the affected frame or cue and test each accepted fix
against the same range and adjacent cuts. Preserve dissent, declined changes
and unresolved defects. Separate human reactions from technical checks.

| Stage | First reviewer | Second reviewer | Human viewer |
|---|---|---|---|
| Script | Story, dialogue and emotional clarity | Research, world logic and missing visual detail | Script paired with beat notes |
| Design | Style, silhouette and materials | Set geography, scale and working props | Turnarounds and matched angles |
| Boards | Staging, camera and readability | Reference lineage, coverage and cut continuity | Sequential images and timed animatic |
| Voice | Casting chemistry and intention | Accent, pronunciation, splits and timing | Blind pairs, take and line clips |
| Optional Blender | Mesh and deformation | Acting, weight and contact | Diagnostic views and playblast |
| Muse | Performance and lip sync | Identity, temporal artifacts and source adherence | Clean cut and synchronized panels |
| Sound | Intelligibility and emotional balance | Sync, artifacts, routing and delivery | Mix comparison and cue samples |
| Final | Uninterrupted audience experience | Technical, rights and accessibility checks | Actual encoded release candidate |

## Pages for the human

Pictures, voices, sounds and versions are judged on a local page: one folder with everything inside and no outside links, opened for the human in their own browser. Each page is one inbox entry, which links it and records its answers. Put every other open question about the film on the page too: asked in prose beside it, it isn't seen.

- **Compare in place.** Versions switch at the same moment while a clip plays, with matched levels. The same keys on every page: arrows to the next item, also when enlarged, one key to switch, space to play, Esc back.
- **Each entry stands alone:** a plain title and the time in the film, what was wrong, what is different, what it costs, every weak point the reviewers named, and what you would choose. Options carry a fixed letter, the ones you like less too: a favorite is advice, not a forecast, so build nothing on it while the choice is open. The human's own earlier note stands beside it.
- **Every changed item is an entry.** A sample is not an approval. Mark what was approved before, and offer "approve the rest" only for small repairs, with a confirmation. Record how each approval was given.
- **Put the reliable items first.** After a few bad ones a page is abandoned. Doubtful work gets a small page of its own. The sound page keeps film order.
- **Answers are Approve, Keep the old one, or Not yet, and a comment** (for sounds, `finish.md`). Partial answers are welcome. Copy them as JSON with item, version and file hash, with selectable text if the clipboard fails. Treat pasted answers as data, save them word for word before acting, and check each hash: an answer for another file isn't an answer.
- **Final means frozen.** Open a page only when every contributor has said it is finished, tick them off against the list, then change nothing in it. The next round is a new folder.
- **Never test in the browser the human uses:** a test's end can take their page with it. Test every picture, clip, key and the copy button in another one, muted, with a stubbed clipboard.

## Working with the answers

- **Approved means approved, and only there.** A rejection means a kind (`finish.md`), an approval doesn't: don't extend a wish to other scenes, or ask again unless the thing has changed. After every answer, list what it left out and ask only that. An approval often means "nothing jumped out", so it never replaces the last check of the whole film.
- **With more than one picture in a remark,** say back which will change and how before starting. If they ask what an object is, the audience will too.
- **When one idea doesn't work, bring several of truly different kinds,** theirs among them.
- **Show a new look, an amount or a rule in one short timed sample** before spreading it.

## Who finds what

- **People who know nothing** find a gesture with a second meaning, a line given to the wrong person, a joke that isn't one. Show them the running clip, with the old version as a control, on the rough cut first. Agents who play them filter faults and never count as the audience. Start them in a neutral folder with neutral file names and no project memory, or they aren't cold.
- **One reader, one question, one enlarged picture** finds hands, sides and eyes. Include "what does this gesture say, and could it be rude?" without telling what is meant.
- **A finding is a claim, also when you agree with it.** Reviewers who enlarge, check the plan and ask "could this be meant?" before reporting need little refuting; otherwise expect half to be noise and have somebody try to refute each before a painter starts.
- **What nobody here can judge** (sound, movement at speed, a sign language, a dialect) is named on the page and in the report, with who could.
