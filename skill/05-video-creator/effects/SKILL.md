---
name: effects
description: "Shot effects and state for Atlas Chronicle: VFX look (flood, wash edge, dimming; fire dihapus semua 2026-12-27) and beat/Rel state sequence. Runs parallel with scene and motion per shot after shot plan."
---

# effects

One function skill, merged 2026-12-25 from vfx-shaders, state-machine
(Skipper: video-creator was too fat; slim by function). Each former
discipline keeps its own rule file — one rule, one home, unchanged
wording; only the folder changed.

## Creator rules
- `creator/state-rules.md`
- `creator/vfx-rules.md`
Superseded and classification records: `creator/support/`.
Cross-lane synthesis [TEST]: `support/`.

## Review/QC
- `review-qc/state-machine-checklist.md`
- `review-qc/vfx-shaders-checklist.md`
Gate scripts: `review-qc/scripts/`. Fixtures: `tests/run_fixtures.py`
(runs every former discipline fixture suite).

## Workflow position
See stage README `../README.md` — workflow order, parallel lanes
and the final pass are explained there and in the root README.
