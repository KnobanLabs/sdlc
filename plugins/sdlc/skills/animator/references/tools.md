# Animation tools

What a film needs, the tools recommended for each need, and what to do without
one. The Animator reads this for the capability check at the brief.

## 1. Rules

- **Present means you ran it.** A version command answered, or the tool is in
  your tool list. Never assume a tool because machines usually have it.
- **Prefer what runs headless.** A tool driven by a command or a script can be
  rebuilt with one command and run several at once. A server that drives an
  open application (an MCP server on a live editor) is for looking at a scene,
  not for building the film.
- **Listed is not approved.** Installing a tool, or signing up to a service,
  needs the human's approval. A paid service spends the human's money on every
  call: check the quota first, and say roughly what the film will use.
- **Terms decide use.** Whether a generated voice, effect, or track may be used
  commercially depends on the service's terms and plan; IP Counsel checks.
  Never clone or imitate a real person's voice.
  Read the terms before anything is made: also where the model or its output may
  not be used, whether inputs train it, and what may be uploaded.
- **Tried** marks a tool a film has been made with under this skill. The rest
  are listed from their own documentation and have not been run: read the
  documentation before relying on a command or a flag.

## 2. Capabilities

**Must have.** Without any one of these there is no film: say so and stop.

| Capability | Recommended | Notes |
|---|---|---|
| Rendering frames | One of the rows below | |
| Encoding and assembling video | `ffmpeg`, with `ffprobe` to verify the file (tried) | No substitute |
| Looking at frames | Your harness's image reading, with contact sheets from `ffmpeg`'s `tile` filter (tried) or ImageMagick's `montage` | Without image reading neither you nor a reviewer can see the film |
| Mixing and measuring sound | `ffmpeg` filters: `atrim`, `adelay`, `amix`, `alimiter`, `volumedetect`, `ebur128` (tried); SoX | Not needed for a silent film |

**Rendering frames, any kind:**

| Kind | Recommended | Without it |
|---|---|---|
| 3D, or 2D drawn in a 3D scene | Blender, run headless from a Python script (tried). Its MCP server only to inspect a live scene | A 2D film in code |
| Pictures painted by an image model, cut to sound (`illustrated.md`) | An image model that takes reference pictures: your harness's own, or one by API (tried: Codex CLI's built-in tool, with two to four references a picture) | A 2D film in code, or pictures the human supplies |
| 2D in code | Remotion (React; it has license terms of its own for companies), Motion Canvas, Manim (diagrams and explainers), or SVG and canvas pages captured frame by frame with a headless browser | A 3D tool, or no film |

**Makes a better film.** Without one, use the fallback and say what it cost.

| Capability | Recommended | Without it |
|---|---|---|
| Voice | ElevenLabs, by its MCP server or API (tried). Locally: Piper; the operating system's own speech (`say` on macOS), which is good enough for an animatic | No spoken lines: tell the story in picture and on-screen text, or the human records the lines |
| Sound effects | ElevenLabs sound effects (tried); library files the human supplies with their licenses; simple tones and noise synthesized with `ffmpeg` or SoX | Music and ambience only, or a silent film |
| Music | ElevenLabs music (tried); a licensed track the human supplies | No music. Never a track without a license |
| Transcription | ElevenLabs speech-to-text (tried); Whisper, by its command or `whisper.cpp`, locally | Spoken lines are reported as unverified |
| Post-production: compositing, titles, color, grain, fades, burned-in text | The renderer's own compositor (Blender's: tried); `ffmpeg` filters such as `overlay` and `fade` (tried); ImageMagick for stills | Do it in the renderer, or leave it out |
| Comparing and measuring frames | `ffmpeg` difference and statistics filters (tried); Python with an image library | Compare stills by eye, and say the comparison wasn't measured |
| Generated video | A model that takes reference pictures and, for speech, a finished recording (tried: Muse Video 2, on silent shots; speech was never good enough) | The timed stills are the film |
| Drawing assets | SVG written by hand; Inkscape's command line to rasterize it | Shapes built in the renderer |

## 3. Known gaps in common builds

- Some `ffmpeg` builds have no `drawtext` filter. Check with `ffmpeg -filters`
  before planning burned-in text; otherwise draw the text as images and add
  them with `overlay`.
- A system Python may have no image library. Check before writing a tool that
  needs one.
- An MCP server may read files only from a folder it names. Check where it
  reads and writes before passing it paths.

## 4. Keeping this list

When a film is made with a tool not marked tried, or a recommended tool fails,
say so in your report as a suggestion for this file. Tool traps go in the
lessons file, not here.
