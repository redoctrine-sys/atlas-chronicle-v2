---
name: color-pipeline
description: "Colour for Atlas Chronicle: parchment bases, wash dose +1 territory colouring, polity palette and readable troop colours, regrading by re-rendering the base, sea/river colour. Base production is the map-creator raw-asset pointer; master loudness-style final grade of the assembled file is not here."
---

# color-pipeline

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding colour: `creator/color-rules.md`
  (the single canonical home for colour rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving colour: `review-qc/review-checklist.md`
  (gate G-COLOR).

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: base maps (map-creator pointer / 03-raw-asset/environment),
  polity palette data, locked reference manifest (constraint).
- Out: colour declarations per frame (wash dose, palette entries,
  grade recipe) consumed by the executor; median-colour proof
  against locked targets.
- Not here: DEM/mask production (map-creator pointer), wash
  movement (keyframe-curve/vfx-shaders), still style
  (03-raw-asset/still), subtitle plaque style (typography).

## Procedure

1. Colour from the locked palette/recipe only; new polity colour
   is declared with source before rendering.
2. Grade by re-rendering the base layer, never patching a
   finished frame.
3. Diff medians against locked targets; eye-check wash vs
   parchment separation (no verified pixel threshold exists).
4. Gate G-COLOR before assembly.
