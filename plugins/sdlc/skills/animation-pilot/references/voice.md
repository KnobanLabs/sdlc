# Voice direction

## Cast in context

Prefer ElevenLabs for voices. Check the latest compatible speech model on the chosen endpoint, starting with [Eleven v4](https://elevenlabs.io/v4) (`eleven_v4`). Keep the approved model and settings across takes unless a change is auditioned and accepted. The model and a performer's voice ID are separate choices. Confirm compatibility and access. Disclose substitutions and audition them before replacing an approved voice.

Use only licensed voices. Never clone or imitate a real person. Transcribe every spoken take and compare it to the script. Reserve listening decisions for the human.

Give each role a brief covering language, accent, age impression, register, pace, intimacy, restraint, vocal texture and relationships. Compare the same neutral line and emotionally difficult line across candidates at matched listening levels. Include a repeated phrase with two intentions. Audition pairs in a real exchange, plus narration against dialogue. Provide blind A/B labels with a reveal, individual clips and the exchange in the viewer. Record selections by role, voice ID, model, settings and pronunciation choices.

## Record the emotional arc

- Group adjacent lines into a continuous scene or coherent beat. Generate one uninterrupted audio file per take. A new request can change delivery. Keep lines that depend on one another together within the endpoint's verified limits.
- For clean editorial stems, record one actor's linked lines together, allowing silent beats for replies. For responsive exchanges, use [Text to Dialogue](https://elevenlabs.io/docs/overview/capabilities/text-to-dialogue) with the selected voice ID on every turn. Preserve the complete exchange. A mixed overlapping take cannot be split into clean isolated voices by cutting. Record separate passes when needed.
- Keep clean script text, acting notes and the actual submitted text separately. Give a playable intention, stress word and pause for each turn. Use short supported bracketed cues, punctuation and phrasing. Avoid spoken stage directions. Test names and accents. With v4 use [documented prompting](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices) and [pause guidance](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-can-i-add-pauses). SSML break tags are unsupported. Set exact editorial silence after recording.
- Example for one voice in one request, with line IDs kept outside the spoken input.

> [quietly] Last train. [long pause] [hesitant] Last train… unless you have a ticket.

Ask the human to audition the result. A tag can overplay a beat or be spoken aloud. Keep the recording dry unless an effect is specifically wanted. Avoid baking music, room sound or processing into the only master.

## Example of a three-turn take

For a separate audition, first verify the chosen dialogue endpoint accepts the selected model and both voice IDs. Replace A and B with actual IDs in the ordered turn list. Submit all three turns in one request. Save the returned take as exchange-T02. These illustrative sample ranges refer to a 48 kHz working copy. Measure the real boundaries after recording.

| Line | Voice | Submitted turn | Samples, end exclusive |
|---|---|---|---|
| L01 | A | [surprised] You kept it? | [0,48000) |
| L02 | B | [softly] I kept yours. | [48000,120000) |
| L03 | A | [long pause] Then come with me. | [120000,240000) |

Keep the pause leading into L03 in the timeline. If a breath overlaps a boundary, adjust the cut and preserve its true offset.

## Split without losing the performance

Preserve the original response and the highest useful lossless working copy. Align against the transcript, using returned timestamps if available. Mark breaths, plosives and cross-talk for the human to check by ear. Cut on safe boundaries, keep short handles and meaningful breaths, apply tiny fades only where needed. Do not trim intentional pauses away. Keep each line's original start and end sample, sample rate, source take, handles, scene placement and speaker in the cue sheet. Store mouth cues relative to the placed line.

Reassemble the lines at their original offsets and compare with the uninterrupted take. Measure timing and level changes. Ask the human about accent, emotional progression and noise. For a pickup, include the neighboring lead-in and response in the request, then replace only the needed portion. Update the animatic and downstream lip-sync cues whenever a take changes.
