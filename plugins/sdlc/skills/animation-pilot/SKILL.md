---
name: animation-pilot
description: Plan a short animation trial before scaling a film. Use for storyboard coverage, voice continuity and comparing stills with motion guides across cuts.
license: MIT
---

# Animation pilot

Load `sdlc:protocol` with the Skill tool first. This is a planning method for
the Animator. A planning request ends with a plan. For production, follow
`sdlc:animator` from its brief and capability check through delivery. The
guides here also serve the stages of an illustrated film, which the Animator
runs.
Keep spoken copy with the Content Writer when staffed. For reviewing existing
footage use `sdlc:animation-review`.

## Recommended models

- **Driver** — Choose one lead, either GPT-6.3 Astra or Claude Opus 5.6.
  The driver coordinates the work, reconciles findings and tracks the human's decisions.
- **Reviewers** — Use both GPT-6.3 Astra and Claude Opus 5.6. Aim for at
  least two independent subagent instances of each across review rounds.
  See [review assignments](references/review.md) for the division of work.
- **Storyboards and design sheets** — Prefer `gpt-image-2.6-sunburst`.
- **Generated video** — Prefer Muse Video 2.
- **Voices and sound effects** — Prefer the latest compatible ElevenLabs
  models for each task. The current starting points are Eleven v4
  (`eleven_v4`) for speech and SFX v3 (`eleven_text_to_sound_v3`) for effects.

These are recommendations. Follow the protocol's model inheritance and
approval rules. A recommendation alone never authorizes an override.
Confirm access, price and terms at the start, and name a tested fallback. When
a recommended model or reviewer family stops being used, say so.

## Decide what to test

Pick a question that can change the production method. Can a viewer tell
when a character changes their mind? Does the same prop survive a cut?
Choose consecutive shots from the actual story that expose that risk.
Put the hardest thing the film needs in the first trial, usually a face
speaking in close-up: a method approved on easy shots proves nothing about it.
When the brief leaves length open, try 12–20 seconds with a setup, reaction
and return. Honor a specified duration and any human approval boundary.

Read only the guides the question needs, relative to this skill.

1. **Story and design.** Use [story](references/story.md) to establish point
   of view and evidence, then [visuals](references/visuals.md) to tie beats
   to set geography, character design, props and camera direction.
2. **Boards.** Derive the expected angles from the shot plan. Check
   [coverage and continuity](references/continuity.md) using multiple
   distinct poses for each angle. Attach approved earlier images when
   generating new ones. Record exactly which versions were used.
3. **Acting.** Use [voice](references/voice.md) to compare casts, record
   linked turns together and split them without losing the pauses.
   Time the animatic to the selected take.
4. **Motion.** Use the [trial sheet](references/trial.md) to isolate one
   variable. For generated shots see [motion](references/motion.md).
   [Blender](references/blender.md) is optional. Test it for a specific
   need such as reliable contact or camera control.
5. **Handoff.** Use [review](references/review.md) to collect feedback on
   exact versions. Follow [finishing](references/finish.md) for the mix
   and delivery checks. Record a reusable lesson only when the result
   supports it.

## Boundaries

- Check availability, current
  documentation, rights, quota and cost under the Animator's tool rules.
  This method grants no permission for uploads, purchases or installation.
  Keep external takes as versioned sources. Rebuilding the edit must never
  silently submit new jobs.
- Only the human can judge playback and sound. Give them the viewing and
  listening tests through the inbox. Report separately what frames show,
  what instruments measure and what remains unverified. Keep both the
  animatic and final review under `sdlc:animation-review`.
- Recommend expanding, revising or changing the method with evidence from
  the sequence. Approval of stills covers only those stills. Keep open
  questions and the human's actual decision separate from the recommendation.
