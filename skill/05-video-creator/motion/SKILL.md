---
name: motion
description: "Shot motion for Atlas Chronicle: camera zoom, keyframe curves and effect declarations, troop/ship rigging, hard constraints. Runs parallel with scene and effects per shot after shot plan."
---

# motion

One function skill, merged 2026-12-25 from camera, keyframe-curve, rigging, constraint
(Skipper: video-creator was too fat; slim by function). Each former
discipline keeps its own rule file — one rule, one home, unchanged
wording; only the folder changed.

## Creator rules
- `creator/camera-rules.md`
- `creator/constraint-rules.md`
- `creator/keyframe-rules.md`
- `creator/rigging-rules.md`
Banner kain + jejak dotted zoom kontinu: renderer
`creator/scripts/grammar_temporal_30s.py` +
`jejak_banner.py`, adapter `plan_ke_beat.py` (B1
2026-12-28); aturan model di banner-label-rules.
Superseded and classification records: `creator/support/`.
Cross-lane synthesis [TEST]: `support/`.

## Review/QC
- `review-qc/camera-checklist.md`
- `review-qc/constraint-checklist.md`
- `review-qc/keyframe-curve-checklist.md`
- `review-qc/rigging-checklist.md`
Gate scripts: `review-qc/scripts/`. Fixtures: `tests/run_fixtures.py`
(runs every former discipline fixture suite).

## Workflow position
See stage README `../README.md` — workflow order, parallel lanes
and the final pass are explained there and in the root README.
