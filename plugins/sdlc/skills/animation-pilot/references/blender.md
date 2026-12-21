# Blender character tests

Work upstream from the first frame that fails. Use a versioned copy and keep the camera, focal length, light and test action fixed across revisions. Save short playblasts for diagnosis. Python can automate rig setup, measurements and repeatable renders. Give the artist editable controls, poses and curves.

## Decide how to build the character

Inventory the actual Blender build, available rigs, supported importers, add-ons, hardware and time. Distinguish available, enabled, tested, and suitable for this design. For each expensive problem, compare a native approach with an available external option. Record what you tried, what improved and the cost in cleanup, licensing, privacy and compatibility. Check rights to adapt and distribute assets and whether the rig remains editable. Obtain any needed permission before installing, purchasing or uploading. Use trusted sources and test on copies.

- For a close-up, compare a licensed production character with an original sculpt or adapted base mesh. Judge the silhouette, mouth interior, eyelid topology, fingers and range of expressions against the artwork through the shot lens. Use a proxy for staging and label it accordingly.
- For body mechanics, compare an authored Rigify pose sequence against a compatible existing rig or licensed motion clip. Fit the metarig to joint centers before generation. Bind and inspect the actual mesh. A generated skeleton proves nothing about the skin. If available, [Auto-Rig Pro Remap](https://www.lucky3d.fr/auto-rig-pro/doc/remap_doc.html) is a candidate for retargeting. Check rest pose, scale, root travel, foot plants and finger contacts after transfer.
- For dialogue, compare hand-keyed facial poses with timed cues or authorized performance capture. [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) can supply mouth cues. Map them to authored poses, listen for closures, blend transitions, and animate the jaw, cheeks, eyes and brows separately. Check any capture mapping on the target face. A timing track cannot direct a performance.

## Diagnose in order

| Test | Evidence to inspect | Response to failure |
|---|---|---|
| Neutral model | Front, profile, three-quarter turn and actual shot lens in flat light. Compare landmarks, hairline, glasses, silhouette and hand proportions. | Check perspective against the design. Correct geometry or replace the base before rig work. |
| Deformation | Scrub open jaw plus smile, blink during a sideways glance, arm raise, elbow bend, forearm twist, fist and pinch. Inspect transitions from two views, including extremes in combination. | Isolate modifiers on a copy. Inspect pivots, bone roll, stray weights, normalization, twist distribution and joint loops. Test corrective shape keys driven by pose for localized volume loss. Rebuild poor topology if needed. |
| Physical contact | Inspect a planted foot, finger pads and prop in world space and through the camera. Check both sides of a handoff. | Use IK targets and pole controls. Match transforms when switching IK/FK or changing a prop's parent constraint. Inspect the release frame for pops and double transforms. |
| Acting | Block readable poses and holds with stepped keys. Compare the reaction poses against the timing of the line. Compare timing to a performed reference. | Use the Dope Sheet for spacing and Graph Editor for acceleration and overshoot. Check motion paths for arcs. Offset reach, wrist, fingers and settling weight with intent. Preserve stillness when listening. |
| Finish | Compare the same frames in neutral light, final materials and motion. Check line shimmer, eye highlights, shadow flicker and loss of mouth readability. | Isolate material, lighting, compositing and render issues after the underlying motion works. |

For each failed review, name the earliest failing test, asset version, frame, symptom, suspected cause and a discriminating experiment. Repeat the same test after the fix and check adjacent frames. If the defect survives a focused correction, compare a different base mesh, rig or motion source on the same action. Do not accept repeated reviewer consensus as evidence that visible damage is gone. Report unresolved defects before recommending production or a generative pass.

## Optional contact measurement

On a working copy, attach two independent empties at corresponding points on the contacting surfaces. For a deforming mesh, use surface-following markers where possible. A bone marker can miss sliding skin. Set the tolerance from the scale and shot. Test the intended hold only, with an exclusive end frame.

Measure the world-space distance between the evaluated markers on every
frame in the hold. Record the peak distance, frame and every excursion
beyond tolerance. Test the check with a deliberate slip on a disposable
copy. Confirm that constraints and drivers evaluate. Inspect rotation,
penetration and the release in the rendered frames even when the distance
check passes.
