---
name: lighting
description: "Shot lighting for Atlas Chronicle: relief/hillshade direction consistency, war/micro terrain shading with landscape always present, and light direction/quality vocabulary for generative terrain and still direction. Still generation itself lives in 03-raw-asset/still; colour grading lives in color-pipeline."
---

# lighting

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding the light: `creator/lighting-rules.md`
  (the single canonical home for lighting rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving the light: `review-qc/review-checklist.md`
  (gate G-LIGHTING).

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record for the v1 material. This file holds only
procedure and gates; rules are not copied here.

## Inputs and outputs

- In: shot plan beat (04-shot-plan), base map / terrain asset
  (03-raw-asset/environment), still brief
  (03-raw-asset/still).
- Out: per-shot lighting note in the shot data — light direction,
  time of day where the story states it, terrain shading intent —
  consumed by the executor (`../atlas-chronicle-engine/EXECUTOR.md`).
- Not here: still generation and style (03-raw-asset/still), base
  map DEM/relief production (map-creator pointer, raw-asset
  candidate), colour grade and wash (color-pipeline), fire/glow
  effects (vfx-shaders).

## Procedure

1. Name the light before the shot is built: direction, source,
   quality, per `creator/lighting-rules.md`. A shot whose light
   cannot be named inherits the episode default; it does not
   invent a new one.
2. War/micro shots: confirm landscape/terrain is present and its
   shading agrees with the base map's relief direction.
3. Generative terrain/still direction uses the vocabulary
   checklist in the rules; the asset itself is made and judged in
   03-raw-asset.
4. Gate G-LIGHTING (`review-qc/review-checklist.md`) on the
   contact sheet before assembly. Taste is Skipper's eye; the
   checklist only proves consistency and presence.
