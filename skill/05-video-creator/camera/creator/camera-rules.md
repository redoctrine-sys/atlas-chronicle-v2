# Camera rules — Atlas Chronicle

Single canonical home for map-camera rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`references/superseded.md`, one line each.

## Zoom model — newer wins

- [LOCKED Skipper 2026-12-25] The Vox model is used for the world
  map, and its difference is the zoom play. The **region
  (2000 km) and tactical (1000 km) frame categories are deleted**,
  replaced by **continuous zoom levels from one Vox world-map
  base**. This deletion supersedes the five-level frame system
  (2026-12-22/23) for those two categories; war (350 km) and
  micro (20 km) are not deleted and keep their own bases/rules
  (rigging, layout).
- [TEST 2026-12-25] Zoom grammar, awaiting Skipper's eye on a
  sounded clip: zoom factor named per beat (readability proposal,
  not Skipper's numbers — about 1x whole world, 2–3x region,
  5–8x local only when the base is large enough); continuous
  zoom-in lands on the place word; zoom-out for flashes of other
  areas; pan traces a route/region; hold still on the punch;
  pins/labels enter after the zoom stops; the move differs per
  beat and is never a uniform zoom-pan, and never the same map
  framing two beats running.
- [TEST 2026-12-25] Base resolution vs zoom depth: a 1920×1080
  base at 2.45x on 720p output is already an upscale (map
  texture softens, code labels stay sharp); local 5–8x wants a
  base at least 3840 px wide. These figures are agent proposals:
  G-CAMERA WARNs and the upscale is declared, never hidden; it
  does not hold the gate until Skipper locks a number.
- [TEST 2026-12-25] The Vox world base is flat (no contour/relief,
  no rivers) unlike the deleted tactical frame; relief fade-in
  on deep zoom is a test route owned with `../../lighting`, from
  a clean DEM layer, never extracted from an old frame.

## Move discipline

- [TEST 2026-12-24, prologue rules] Zoom runs on the place word,
  the still enters on the event word; one slow camera move per
  transition. "Slow / not dizzying" carries no number until a
  sounded clip is verdicted.
- [LOCKED Skipper 2026-12-24] Principle, in his words: "I do
  not want an empty map without action for too long."
  [TEST pending Skipper] The 3 s warn / 6 s written-reason
  numbers come from a v1 trial row, not a final lock; they warn
  and demand a written reason in the shot plan, and are put to
  Skipper for a verdict rather than gated as locks.
- [TEST 2026-12-24] Content alternates (fire / still / zoom in /
  zoom out); the same map two beats running is rejected at plan
  check. A place-marking fullscreen still is preceded by a zoom
  to its location; the still itself is clean (inset home:
  `../../layout`).
- [LOCKED, date unknown] Zoom in/out is smooth (eased, full frame
  rate); a stepping zoom is a defect. Easing token values live
  in `../../keyframe-curve`.
- [TEST 2026-12-25, beegnyc trial proposal] Returning to the same
  region reuses the same base and camera framing; moving to a
  different region zooms out first instead of cutting close-up
  to close-up. One camera move per sentence.
- [TEST, date unknown] Base drift (very slow zoom/pan during a
  long map beat) and momentum handoff (exit direction = next
  entry direction) are test moves; drift that reads as movement
  is too fast. Punch-in on a keyword conflicts with the one-slow-
  move rule and is small-test only, Skipper verdict before any
  block use. Parallax of furniture/labels is test only; a label
  that drifts off its location FAILs.

## Transitions between framings

- [LOCKED, date unknown] War -> micro is a clean cut. Contact
  shots show contact (home: `../../constraint`); the camera does
  not zoom through a battle to fake it.
- [TEST 2026-12-24] Default join between beats is a hard cut,
  except Rel Fullscreen block transitions (home:
  `../../state-machine`) and the declared continuous zoom.
  Crossfade as a default join is superseded. Zoom-through /
  inverse zoom-through (cut-the-curve donor) are test vocabulary
  only, never the default grammar.
- [TEST 2026-12-25] Push-through level transition exists as data
  + validation in v1 but is not connected to the render path;
  shot plans mark it [NOT IN ENGINE] until connected and
  verdicted.

## Forbidden

- Orbit/tilt 3D camera on the classic flat map.
- Uniform zoom-pan on every beat; camera moving with no VO
  trigger word; zoom landing after the place word has passed
  (measurement home: `../../audio-visual-sync`).
- Oversized cursor as eye-carrier (another channel's house
  style; rejected for Atlas).
- Declaring region/tactical as frame categories in new shot
  data; old data is migrated to a zoom factor or marked legacy
  episode-1/2 data, never silently reinterpreted.
