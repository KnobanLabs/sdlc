# Sound and finishing · provisional

Reserve every listening and playback judgment below for the human. Report only measured results and visible frames. Adapt the mix and delivery checks to the intended audience and playback environment.

## From animatic to picture lock

Start a cue sheet during writing and gather sound references while timing boards. Mark perspective, source, story function, in/out frames, sync transients and intentional silence. Agree on delivery destination, aspect, frame rate, color pipeline, channel layout and loudness specifications before mastering. Keep versioned edits and original recordings. Reconcile changed cuts before committing detailed sync work.

Record exact locked picture and dialogue revisions. Mute generated clip audio by default. Bring back only selected, cleared elements after checking for duplicate speech, music and effects. Keep level-matched listening copies separate from masters.

## Generated effects

Prefer ElevenLabs for generated sound effects. Check the latest compatible
[effects model](https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert)
and select it explicitly. At writing, use [SFX v3](https://elevenlabs.io/docs/changelog/2026/11/2)
(`eleven_text_to_sound_v3`). Reserve `eleven_v4` for speech.

Describe the material, action, force, microphone distance, duration and tail.
Generate isolated effects for separate tracks. Request a loop only for a
continuous bed. Keep cue IDs, parameters, selected takes and usage rights.
Check the actual onset against the picture and retain enough decay.

## Build the mix

1. **Dialogue and narration.** Work from selected dry takes. A practical working default is 48 kHz PCM at 24-bit or a floating-point session, subject to delivery requirements. Preserve originals. Use clip gain, careful cleanup, short crossfades and modest EQ or dynamics as needed. Protect breaths, consonants and the distinction between intimate narration and voices in the room.
2. **World and space.** Establish believable room tone, exterior beds and offscreen activity. Carry ambience across related cuts. Match distance, occlusion, pan and reflections to camera and set. Preserve meaningful silence. Check that cuts to close-ups do not make the room jump.
3. **Foley and effects.** Place footsteps at weight transfer, cloth at movement, and clicks or impacts at visible contact. Separate anticipation, transient and decay. Vary repeated sounds. For a handoff, compare the grip, release and resulting rustle frame by frame and then at speed.
4. **Music.** Use authorized material and record provenance. Shape entrances and exits around story beats. Automate conflicting sounds beneath words. Compare the scene without music to test whether it carries the emotional beat unaided.
5. **Balance and print.** Check dialogue intelligibility at low playback level, headphones, speakers and mono where available. Check harshness, masking, clipped tails, phase and channel routing. Measure integrated loudness, range and true peak against the intended outlet. When the outlet is unknown, label the mix provisional and report measured values. Preserve synchronized narration, dialogue, ambience, effects, music and full mix stems with a common start. Document bus processing that affects recombination.

## Review the delivered file

Ask the human to watch once uninterrupted and then listen without picture. Inspect frames around risky transitions. Compare the actual encoded deliverable against the timeline at the head, middle and tail. Check lip sync, prop sounds, missing or duplicate frames, flicker, gamut or gamma shifts, subtitles, spelling, credits, permissions and accessibility. Verify decode, dimensions, rate, frame count, duration, audio channels and audible end tails. Flag the encoded mix for a human distortion check. Re-measure loudness and true peak on the decoded deliverable. Identify anything untested.

Give human reviewers matched-level mix options, isolated problem cues, the clean film and a timecoded comparison. Follow the brief’s approval boundaries and deliver the agreed master, review encode, captions if required, stems and a concise record of versions, rights, measured results and unresolved exceptions.
