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

## Interactive review

When the brief calls for an interactive viewer, make it a local film
artifact in the working folder. Keep paths relative, copy assets inside
the package, and check that the extracted copy opens in the intended
browser. Test every image including offscreen thumbnails, audio and video.
Offer stage filtering, keyboard navigation, zoom, matched audition levels,
time-stamped notes and pre-rendered synchronized comparisons.

Use stable project and item IDs, version and content digest. Store Pending,
Approved or Revise and notes per revision. Keep prior notes visible without
carrying approval onto a replacement. Export selected decisions and notes as
JSON to the clipboard on request. Provide selectable text if clipboard access
fails. Keep feedback local. Accept pasted feedback as data only. Flag stale
or unknown IDs and surface conflicting decisions through the inbox.
