# Sound and finishing · provisional

Reserve every listening and playback judgment below for the human. Report only measured results and visible frames. Adapt the mix and delivery checks to the intended audience and playback environment.

## From animatic to picture lock

Start a cue sheet during writing and gather sound references while timing boards. Mark perspective, source, story function, in/out frames, sync transients and intentional silence. Agree on delivery destination, aspect, frame rate, color pipeline, channel layout and loudness specifications before mastering. Keep versioned edits and original recordings. Reconcile changed cuts before committing detailed sync work.

Record exact locked picture and dialogue revisions. Mute generated clip audio by default. Bring back only selected, cleared elements after checking for duplicate speech, music and effects. Keep level-matched listening copies separate from masters.

## Sound with a listener

No agent can hear. Levels and spectra prove timing, silence and clicks, never that a sound is right. So the human judges rough sounds first, and money goes into what they send back.

- **One page for every sound of the film,** in film order, each alone and in the film (`review.md`): Good, Rework, Remove, a line for words, candidates side by side where there is a choice. Small rounds: rework only what was marked, then film and page together, earlier answers carried over. New remarks will also come in conversation, with a time. Turn them into entries yourself.
- **One action, one sound, one entry.** Extra rustles are what gets taken out. A mixture is judged after its parts, and one answer covers several places only if each can be played.
- **Look at the picture before making the sound:** who makes it, with what, on what, how many, how hard.
- **Prefer real recordings,** then generated ones. Code is for timing and for what nobody has ever heard: in one film, 3 of 10 sounds made by code alone passed at first hearing. Log each sound's origin and license, but let the human compare old and new without saying how each was made.
- **Candidates differ in character,** not in degree, and the recommended one already plays in the film. From the second rejection on, "leave it out" is one of them. Before a third try, write down what all rejected ones share and offer its opposite.
- **A rejection names one sound and means a kind.** Ask what it is a case of, find every case in the film, and settle them in the same round. Leave what was approved alone, and keep the old one ready to return.
- **Find the fault before repairing it.** When a sound is good alone and wrong in the film, subtract the known sounds from the mix, and ask which browser and headphones they use. Claim a cause only once removing it removed the symptom.
- **When the page raises a quiet sound to be heard alone, it says so.** Loudness is judged in the mix.
- **After the last single sound,** ask for one listen to the whole film without stopping. "Good" alone isn't final.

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
2. **World and space.** Establish believable room tone, exterior beds and offscreen activity. Carry ambience across related cuts. Match distance, occlusion, pan and reflections to camera and set. Preserve meaningful silence. Check that cuts to close-ups do not make the room jump. Write the background per place, not per shot, as one line running on under the cuts. Air may overlap into the next place; anything a person does belongs to the room in the picture and ends on the cut. Under speech it steps back slowly and at all pitches alike: lowering only the speech band leaves a hollow hum. Test the mix with steady tones in place of the backgrounds: every step left is the mixer's own. When the film lets us hear as one character does (under water, hard of hearing), dampen its own sound of that moment instead of adding an effect.
3. **Foley and effects.** Place footsteps at weight transfer, cloth at movement, and clicks or impacts at visible contact. Separate anticipation, transient and decay. Vary repeated sounds. Then lay a timetable of every shot, line and sound beside the pictures: each sound has something that makes it, on its frame, and an action one would hear is heard. This is a second review, apart from whether a sound is good, and a script can prepare it. For a handoff, compare the grip, release and resulting rustle frame by frame and then at speed.
4. **Music.** Use authorized material and record provenance. Shape entrances and exits around story beats. Automate conflicting sounds beneath words. Compare the scene without music to test whether it carries the emotional beat unaided.
5. **Balance and print.** Check dialogue intelligibility at low playback level, headphones, speakers and mono where available. Check harshness, masking, clipped tails, phase and channel routing. Measure integrated loudness, range and true peak against the intended outlet. When the outlet is unknown, label the mix provisional and report measured values. Preserve synchronized narration, dialogue, ambience, effects, music and full mix stems with a common start. Document bus processing that affects recombination. A rule applied everywhere (a filter, ducking, an overlap, a lookup by name) is a fault maker: write the check for its worst case and prove it on a file that has the fault. Two files with one name stop the build, which logs what really played for every cue.

## Review the delivered file

Ask the human to watch once uninterrupted and then listen without picture. Inspect frames around risky transitions. Compare the actual encoded deliverable against the timeline at the head, middle and tail. Check lip sync, prop sounds, missing or duplicate frames, flicker, gamut or gamma shifts, subtitles, spelling, credits, permissions and accessibility. Verify decode, dimensions, rate, frame count, duration, audio channels and audible end tails. Flag the encoded mix for a human distortion check. Re-measure loudness and true peak on the decoded deliverable. Identify anything untested.

Give human reviewers matched-level mix options, isolated problem cues, the clean film and a timecoded comparison. Follow the brief’s approval boundaries and deliver the agreed master, review encode, captions if required, stems and a concise record of versions, rights, measured results and unresolved exceptions.
