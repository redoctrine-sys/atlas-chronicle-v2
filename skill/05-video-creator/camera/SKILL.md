---
name: camera
description: "Map camera for Atlas Chronicle: Vox world map with continuous zoom levels (region/tactical frame categories deleted 2026-12-25), zoom bound to the VO place word, one slow move per transition, war/micro framing, and camera transitions between shots. Beat choice lives in 04-shot-plan; effect curves live in keyframe-curve; sync measurement lives in audio-visual-sync."
---

# camera

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding the move: `creator/camera-rules.md`
  (the single canonical home for camera rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving the move: `review-qc/review-checklist.md`
  (gate G-CAMERA).

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record for the v1 material. This file holds only
procedure and gates; rules are not copied here.

## Inputs and outputs

- In: shot plan beats with VO trigger words (04-shot-plan), world
  base map asset (03-raw-asset/environment), war/micro bases.
- Out: per-beat camera declaration in shot data — start/end
  centre, zoom factor, move kind, trigger word — consumed by the
  executor (`../atlas-chronicle-engine/EXECUTOR.md`). A move that
  is not declared does not exist; a declared move the executor
  cannot render is marked [NOT IN ENGINE], never claimed.
- Not here: which visual a beat uses (04-shot-plan), easing token
  values (keyframe-curve), pin/label timing measurement
  (audio-visual-sync), frame furniture geometry (layout).

## Procedure

1. Declare the move per beat from the VO sentence: place word,
   event word, destination framing, per `creator/camera-rules.md`.
2. Check base resolution against the deepest declared zoom
   before promising the shot.
3. Sequential frames (start/middle/end) from the real base for
   any new move kind; Skipper's eye verdicts the feel, the
   checklist only proves declaration, continuity, and sharpness.
4. Gate G-CAMERA (`review-qc/review-checklist.md`) before
   assembly.
