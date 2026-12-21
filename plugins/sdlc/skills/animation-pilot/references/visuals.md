# Script and visual development

## Two linked layers

Write a script someone can perform. Give every scene, beat and spoken line a stable ID. Keep spoken words separate from acting direction and production metadata. Record what the audience should notice, what changes, and what is deliberately left unseen. For historical stories, distinguish documented facts, inferences and inventions. Verify consequential details and retain sources.

Write a corresponding production breakdown. Reuse the world and character records across scenes, then describe local changes. Mark open design choices explicitly so an invented detail does not become canon accidentally.

| Record | Include |
|---|---|
| World | Place, period, weather, culture, technology, work routines, background activity, offscreen geography and sounds. Identify anachronisms to exclude. |
| Set | Dimensions or relative scale, floor plan, doors, windows, sightlines, practical lights, foreground, middle distance, background, surfaces, wear and clutter. Draw the action axis. |
| Cast | Silhouette, age, stature, proportions, face landmarks, handedness, wardrobe layers, fabric behavior, gait, habitual gestures, objective, subtext and relationship. Include silent listeners. |
| Props | Scale against a hand, material, construction, movable parts, text, orientation, working logic, damage, owner, resting place and state before and after use. |
| Beat | Duration estimate, dialogue IDs, stress, pause, gaze target, movement path, physical contact, change in emotion, sound cue and transition. |
| Camera | Shot and angle IDs, framing, height, lens intent, focus, movement, screen sides, visibility of hands and mouths, entry and exit pose and cut motivation. |

Example for a station scene. At dusk, a ticket window divides warm brass from cold rain. The queue is audible behind camera. A traveler on screen left holds a creased ticket in her right hand, printed date facing the attendant. The attendant starts to refuse, reads the date and softens. Cut on the glance. Return to the same side of the counter. His left thumb closes before she releases. The date must remain readable until the glance. The paper rasp bridges the cut.

## Generate in order

For generated storyboards and reference sheets, prefer [GPT Image 2.6 Sunburst](https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst) (`gpt-image-2.6-sunburst`). Check the actual image operation and model access before naming a model in delivery. If unavailable, disclose the limitation and agree on a substitute before changing a requested model. Inspect every source before reuse. Attach the relevant files as references to each subsequent generation. A filename in prose alone cannot condition an image.

1. **Look development.** Explore a small set of alternatives. Choose a style anchor showing shape language, line or brush behavior, edge treatment, contrast, atmospheric depth, palette swatches, skin and fabric, metal, glass and wood under representative light. Record light direction, saturation limits and what must stay invariant across lighting changes.
2. **Separate design sheets.** Condition every sheet on the look anchor and applicable approved predecessors. Establish empty sets from a plan, wide, reverse and important camera positions. Establish characters at matching scale in front, three-quarter, side and back views, plus expressions, mouth shapes, hands, layers and silhouettes. Establish hero props from several sides, in hand for scale, and in relevant working states. Inspect for contradictory panels. Keep individual views usable as clean inputs.
3. **Staging.** Use the approved empty camera plate, relevant character views and prop states together. Place characters into the set, check eye height, scale, reflections, shadows, entrances, handedness and negative space. Establish the master, then derive reverse angles using the layout and master. A reverse angle changes projection. Do not mirror lettering or swap hands.
4. **Sequential boards.** For each scene keep multiple spatial views. For every shot and each distinct camera angle create at least two separate, meaningful images, normally entry, decisive action and exit. Add before/contact/release states, blinks or turning points as needed. For a held shot show the opening and settled performance without inventing movement. For moving cameras include intermediate positions. Keep intended static graphics exact in editorial. A sheet of near duplicates does not prove coverage.
5. **Continuity.** Build each next pose from the last accepted pose plus stable design anchors. For a new angle attach the preceding exit state and matching angle plate. Keep returning to the original anchors to prevent gradual distortion. At input limits, prioritize the active angle, nearest accepted state and essential identity or prop views. Split complex operations if needed. Never let rejected art become a parent by accident.

## A shot record that can be checked

| Field | Example |
|---|---|
| ID and time | S02 / SH04 / return wide B / contact v3, frames [264,276), end exclusive |
| Attached parents and roles | look v2 for paint, original wide booth B v3 for camera, attendant side v4 for face, ticket v2 for date, SH04-B-entry v2 for grip |
| Change | Left thumb closes. Traveler still supports the lower corner. |
| Invariants | Date upright, same crease, both cuffs, window height, direction of light |
| Outgoing state | Next image begins on this grip. Release at frame 276. |

Keep actual paths or asset IDs, ordered inputs, prompt, output version, approval and time range. Before handoff, list every planned scene, shot and angle beside its approved board IDs. Flag missing coverage, duplicated frames, unresolved contradictions and outdated parents. Build the timed animatic with scratch sound, then retime against the approved voices. Inspect the final pose beside the next opening pose. Resolve jumps before spending on motion.
