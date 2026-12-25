---
name: scene
description: "Frame scene for Atlas Chronicle: layout geometry, lighting direction, colour pipeline. Layout+lighting run parallel per shot after shot plan; colour is the final sequential pass over the combined frame."
---

# scene

One function skill, merged 2026-12-25 from layout, lighting, color-pipeline
(Skipper: video-creator was too fat; slim by function). Each former
discipline keeps its own rule file — one rule, one home, unchanged
wording; only the folder changed.

## Creator rules
- `creator/color-rules.md`
- `creator/layout-rules.md`
- `creator/lighting-rules.md`
Superseded and classification records: `creator/references/`.
Cross-lane synthesis [TEST]: `references/`.

## Review/QC
- `review-qc/color-pipeline-checklist.md`
- `review-qc/layout-checklist.md`
- `review-qc/lighting-checklist.md`
Gate scripts: `review-qc/scripts/`. Fixtures: `tests/run_fixtures.py`
(runs every former discipline fixture suite).

## Workflow position
See stage README `../README.md` — workflow order, parallel lanes
and the final pass are explained there and in the root README.
