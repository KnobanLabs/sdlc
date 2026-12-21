# Muse and editorial

## Plan each shot

Prefer Muse Video 2 for generated video when available and authorized. Verify current limits for duration, input count, audio, resolution and aspect ratio. Split at natural cuts, keeping one continuous performance per generation where practical. Use global edit frames and clip-local cue times. Preserve both boundary poses, remaining line fragments, room tone and the resume point.

Select one mode explicitly.

- **Stills plus voice** — Stage only ordered paintings, prompt and needed clean voice file. Omit all video inputs and video references in the prompt. State staging, timing, camera, gaze and contact directly. For strictly images-only requests omit audio too.
- **Motion-guided** — Inspect an approved motion guide at speed first. State precisely which motion, framing and timing to inherit, and which paintings define the appearance. Check whether unwanted features of the guide survive.
- **Controlled comparison** — Hold art, audio, duration, framing and action constant. Compare a guide against no guide. Change only directions required by the input mode. Record other differences before drawing conclusions.

Use as many relevant approved images as the user requests and the tool accepts. Check every input for consistency. Order by role. Put the shot-specific opening, key action and exit first, then identity, prop, set and texture support. If limited, preserve the narrative poses and identity. Reconcile omitted indices in the prompt. Do not place a contradictory angle in a hero slot.

## Prompt sketch

For the silent return in the [trial](trial.md), use one unbroken painted two-shot on the original wide B plate. Image 1 sets the lens, palette and opening grip. Reach Image 2 at 2.0 seconds when the attendant’s left thumb closes while the traveler supports the lower corner. At 2.5 seconds the traveler releases. End on Image 3. Image 4 guides the attendant's identity only. Keep the ticket crease upright. The attendant on the right holds his softened expression. The traveler looks down. Both stay silent. Preserve the window reflections and stable pupils through the blink. Keep brushwork attached to moving surfaces. No extra words, cuts or score.

For a speaking shot, add a cue such as “The attendant on the right mouths the line in Audio 1 beginning at 0.3 seconds. The traveler listens silently.” Replace names and tokens with the actual tool's syntax. Include only supplied media. Describe the reaction, pauses, contact, speaker and offscreen voices. Keep narrator speech off visible mouths. Use precise graphics or composites for critical lettering and precise movements where necessary.

## Run and inspect

Log the request, ordered asset versions, job ID, actual accepted inputs, output path and editorial trim. Verify the returned clip before selecting it. When a request times out, check remote status, local downloads and duplicate files first. An unknown create result may already be billable. Avoid duplicate submissions. Retry a known failure within authorization. If uncertainty remains, disclose it before risking another charge. Preserve alternates.

Give the human a muted cut and one with the selected dialogue. Inspect consecutive rendered frames and cue timings. Check face continuity, eyelids, glasses, fingers, object ownership, eyelines, listener silence, consonant closures, timing drift, unintended zooms and invented events. Check the last second beside the next shot's first second. Assign each action to one shot so the model does not repeat a pickup. For a failure, change one likely cause and rerun the smallest relevant span. If it persists, change approach or staging.

Keep the clean film and numbered review cut. For a comparison, align panels before encoding. Where a Blender baseline exists use the established Blender / active reference / Muse layout. Mark an unused guide as comparison only. Otherwise use boards or the previous take as the labeled baseline. Switch the center painting on its cue, include shot ID, version, timeline frame, shot frame and comparison frame, and use the same soundtrack and timebase. Pre-render synchronized panels for reliable scrubbing. A technically valid export still needs a performance review.
