---
name: vfx-shaders
description: "Map effects look for Atlas Chronicle: fire points, irregular flood wash, territory wash edge, dimming, seam guards. Effect declaration/timing lives in keyframe-curve; wash colour values live in color-pipeline; terrain assets live in 03-raw-asset/environment."
---

# vfx-shaders

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding the effect look: `creator/vfx-rules.md`
  (the single canonical home for effect-look rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving the look: `review-qc/review-checklist.md`
  (gate G-VFX).

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: effect declarations (keyframe-curve), masks, locked wash
  colours (color-pipeline), base frames.
- Out: effect look parameters per beat (fire size/label state,
  flood shape, dim strength) consumed by the executor.
- Not here: when an effect fires (keyframe-curve /
  audio-visual-sync), palette values (color-pipeline), shader
  code libraries as a dependency (concept only, synthesis file).

## Procedure

1. Name the look per declared effect; schematic where unverified.
2. Sequential frames from the real base; Skipper verdicts feel.
3. Gate G-VFX before assembly. No graphic gore, ever
   (constraint).
